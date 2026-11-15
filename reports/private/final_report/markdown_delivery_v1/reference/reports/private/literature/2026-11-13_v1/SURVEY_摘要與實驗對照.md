# YOLOv7、Focal Loss、SE：期末報告Survey摘要與實驗對照

2026-11-13，第一版。三篇均為CVF官方開放會議PDF；來源、版本、大小、頁數與完整SHA-256見同目錄sources.json、SHA256SUMS.txt。本文為繁體中文轉述，不是論文全文翻譯，也不是最終簡報。論文原有設計與本專案結果分開記述。未執行模型或改動訓練。

## 一、三篇文獻分別研究什麼

| 文獻 | 主要問題 | 白話原理 | 本專案對應 |
|---|---|---|---|
| YOLOv7，CVPR 2023 | 如何兼顧即時偵測準確度與效率 | 配合網路設計與訓練方法，讓模型有效學習 | 原始模型、遷移學習與EMA評估的背景 |
| Focal Loss，ICCV 2017 | 密集候選中大量容易背景樣本主導損失 | 降低容易題的影響，提高難題的相對重要性 | AA001／AJ001／AK001的fl_gamma比較 |
| SE，CVPR 2018 | 如何利用特徵通道之間的關係 | 先摘要每個通道，再依輸入調節其訊號 | AQ001／AR001的單P3 SE架構比較 |

## 二、YOLOv7：原理與我們使用的範圍

### 論文摘要

論文結合架構與訓練設計，包含E-ELAN、串接式網路縮放、規劃式重新參數化，以及主／輔助頭的標籤分配。部分方法旨在改善訓練而不增加推論成本；EMA亦是其訓練流程的一部分。論文以COCO訓練、驗證選參與測試進行比較，並有多個不同規模模型。

閱讀位置：PDF第3頁§3.1–3.2、第4–6頁§4.1–4.3、第6頁§5.1。官方來源：[CVPR出版頁](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_YOLOv7_Trainable_Bag-of-Freebies_Sets_New_State-of-the-Art_for_Real-Time_Object_Detectors_CVPR_2023_paper.html)。

### 本專案實作與報告界線

我們沿用標準YOLOv7設定與官方預訓練權重，在五角色train v5上進行遷移學習，以EMA與val選模；MPS採FP32、loss_ota=0。這不是從零重現原論文全部訓練方法。E-ELAN、輔助頭等應列為論文家族設計，不能未核對模型變體就宣稱本機全部啟用，更不能當成本組新發明。

論文的COCO分數、V100速度與本機Simpsons結果沒有相同資料／硬體條件，不能直接排名。SE會增加推論時的運算，不宜把新增SE也稱為不增加推論成本的bag-of-freebies。

簡報用途：一頁交代為何選YOLOv7與使用範圍，接著用圖指出本組實際修改的位置。

## 三、Focal Loss：為什麼測、測到了什麼

### 論文摘要與簡單例子

原文針對密集偵測的前景／背景不平衡。其α平衡版本為FL(p_t) = -α_t × (1-p_t)^γ × log(p_t)。p_t是模型給正確答案的機率；γ控制容易樣本被降權的程度，α處理正負樣本權重。原研究以RetinaNet驗證。它不是自動替Maggie增加樣本，也不是直接修正漏標。

只看調節因子，γ=2時，容易題p_t=0.9得到0.01；較難題p_t=0.3得到0.49。意思是容易題對損失的影響降得更多，並非保證所有難例都能辨識。

閱讀位置：PDF第3頁§3.1–3.2、式(4)(5)，第4頁§3.3、第4–5頁RetinaNet。官方來源：[ICCV出版頁](https://openaccess.thecvf.com/content_iccv_2017/html/Lin_Focal_Loss_for_ICCV_2017_paper.html)。

### 本機實作的重要差異

vendor/yolov7/utils/loss.py的標準ComputeLoss在fl_gamma>0時，同時對BCEcls與BCEobj套FocalLoss，預設α=0.25；γ=0則不進入這個包裝。因此唯一主動輸入雖是gamma，但開關前後也帶入α平衡，不能說結果只反映單獨γ因子的作用。這是YOLOv7既有損失設定調整，不是新建偵測網路。

| 實驗 | gamma | 最佳EMA | mAP50:95 |
|---|---:|---:|---:|
| AA001 | 0 | 58 | 68.33% |
| AJ001 | 1 | 60 | 43.75% |
| AK001 | 2 | 58 | 40.26% |

上述均seed20261029、train v5、當時舊版val120／244框，固定60輪預算。來源：reports/private/S4_2026-11-11_AJAK_review_v1/REPORT.md。此處是歷史同版對照，不能與新版val v4分數混排。

可說：這兩個Focal設定在本方案下未改善結果，因此保留gamma0。不能說Focal Loss普遍無效、論文錯誤，或已證明分數下降的唯一原因。加權loss大小也不能直接與未加權loss相比判斷能力。

簡報用途：一頁放動機、調節因子示例與三組結果，展示有依據地保留不採用的結果。

## 四、SE：實際修改與取捨

### 論文摘要

SE先用全域平均池化將每個通道摘要成數值，再經降維、ReLU、升維與sigmoid產生通道權重，乘回原特徵。reduction ratio r控制中間維度。原文除分類外，也在Faster R-CNN／COCO驗證SE骨幹，但這不保證單一SE在YOLOv7上一定有效。

SE是通道注意力，不直接產生「人物在哪裡」的空間遮罩；某個通道也不等於特定角色。sigmoid權重介於0與1，重新調節相對訊號，不能理解成必然把重要值乘到大於原值。

閱讀位置：PDF第3頁§3.1–3.2、式(2)–(4)，第7–8頁§6.3–6.4。官方來源：[CVPR出版頁](https://openaccess.thecvf.com/content_cvpr_2018/html/Hu_Squeeze-and-Excitation_Networks_CVPR_2018_paper.html)。

### 本組已完成的架構修改

只在RepConv102輸出到P3偵測輸入間加入單SE：256→16→256、r=16、無bias；原P4／P5與anchors保持。兩線性層參數共256×16+16×256=8192。這是本組實際架構修改，不是只改hyp數字；也不是重現原文完整SENet。

| 實驗 | 架構 | 最佳EMA | mAP50:95 |
|---|---|---:|---:|
| AQ001 | 原架構 | 47 | 65.89% |
| AR001 | 單P3 SE | 60 | 65.50% |

上述均seed20261029、train v5、val v4／246框、60輪，依既定fitness選各組最佳EMA。來源：reports/private/S4_2026-11-13_AQAR_review_v1/REPORT.md。SE整體下降0.39百分點；Maggie AP50:95提高5.09點，但Bart下降6.63點、整體Recall下降。因此本輪不採用SE取代原架構；單seed不能概括所有SE無效。

第二seed原架構／SE配對入口已交付，但本摘要不推定訓練進度或預填結果。完成後補上配對差異與平均；未量測的推論延遲不填數字，也不把注意力機制當成Maggie改善的已證實原因。

簡報用途：SE原理一頁、接入位置與新增參數一頁、對照結果與角色代價一頁。

## 五、明天報告如何使用

1. 用「資料品質→可重現的單項調參→SE架構研究→成功與失敗案例」串成主線。
2. 先做上述Survey與架構頁，SE第二seed結果頁保留待補，不等待所有訓練結束才開始報告。
3. 主簡報選重點，完整超參數與五角色分數引用既有兩Excel；目前沒有新增訓練分析，不重寫總表。
4. 任何推論圖片均註明集合、模型、權重與門檻；test的人工覆核、歷史模型評估與訓練分開記述，不以test調參。
5. 圖若改繪自論文，要標示原文作者、年份與圖號；不得把論文圖或原作者方法當成本組原創。

## 六、可使用的參考文獻寫法

[1] Chien-Yao Wang, Alexey Bochkovskiy, and Hong-Yuan Mark Liao. “YOLOv7: Trainable bag-of-freebies sets new state-of-the-art for real-time object detectors.” CVPR, 2023.

[2] Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and Piotr Dollár. “Focal Loss for Dense Object Detection.” ICCV, 2017.

[3] Jie Hu, Li Shen, and Gang Sun. “Squeeze-and-Excitation Networks.” CVPR, 2018.

本次SE引用三作者會議版，不與2019年含Samuel Albanie／Enhua Wu的期刊擴充版本混用。原vendor內YOLOv7 PDF是17頁，這次CVF會議版12頁，分開保存並記錄SHA。
