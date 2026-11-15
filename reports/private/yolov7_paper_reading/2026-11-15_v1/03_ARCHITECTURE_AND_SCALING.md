# 第二章A：架構、梯度路徑與縮放

## 方法閱讀方式

每項方法依「為什麼需要→白話直覺→圖解流程→技術細節→證據與結論」閱讀。概括圖不等於完整官方網路；完整變體背景另看補充Fig.A1–A2。

## ELAN與E-ELAN

**問題。**【原論文】單純無限堆疊計算區塊可能破壞原本穩定的梯度結構並降低參數利用率。ELAN是前作；本文提出Extended ELAN（擴展高效層聚合網路）。Wang et al., CVPR 2023，PDF第3頁／印刷第7466頁，§3.1第1–2段及Fig.2。

**直覺。**【教學解說】前向的特徵合併方式，也決定反向時誤差能沿哪些連線回傳。不是只要線更多或模型更深就更容易學。不要把梯度路徑理解為偵測框在圖片上移動的路線。

![Fig.2：架構比較](figures/main_fig02.png)

來源：Wang et al., CVPR 2023，PDF第3頁／印刷第7466頁，§3.1第1–2段及Fig.2。

**讀圖。** (a) VoVNet、(b) CSPVoVNet、(c) ELAN、(d) E-ELAN。藍色橫條是卷積／聚合運算；箭頭是特徵傳遞；c是通道尺度，g是分組參數，非類別數。圖示的串接保留來自不同層的特徵；反向梯度沿相同計算依賴反向傳遞。

**怎麼做。**【原論文】E-ELAN維持transition layer（轉換層），修改computational block（計算區塊）。Expand（擴展）透過群組卷積擴展通道及cardinality（並行特徵轉換的基數）；shuffle（重排）依g組重組特徵並串接；merge cardinality（合併基數）再相加g組特徵。不能把最後的相加與前面的通道串接視為同一個運算。Wang et al., CVPR 2023，PDF第3頁／印刷第7466頁，§3.1第1–2段及Fig.2。

**等效架構。**【原論文／補充】作者因邊緣裝置不支援群組卷積及shuffle而改用Fig.A3的等效實作；Fig.A4展示一般與局部輔助頭接法。這是正文概念與實作圖必須一起閱讀的原因。Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

![Fig.A3：等效E-ELAN](figures/supp_figA03.png)

來源：Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

**適用配置。**【原論文】§5.1描述由E6加入E-ELAN形成E6E。不要把Fig.2(d)直接標成標準YOLOv7的完整架構。Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.1第1–2段。

**證據與限度。**【原論文】補充Table A2的D6為56.3 AP、E6E為56.8 AP，但參數154.7M→151.7M，FLOPs806.8G→843.2G。Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.2之Table A1–A2；Table A1全部輔助頭策略列、AP val／AP val 50／AP val 75欄；Table A2 v7-E6／v7-D6／v7-E6E列、#Param.／FLOPs／AP val系列欄；COCO驗證集，尺寸未於表內另列。

【分析推論】這支持這些完整配置間的效果比較；參數與計算沒有完全匹配，不能說只改一個「shuffle開關」就造成0.5點，也不能從AP直接證明梯度多樣性的機制。

## 串接式模型的複合縮放

**問題與直覺。**【教學解說】如果每個被串接的特徵有c個通道，m個特徵串接就有mc個通道。加深若增加被保留的特徵，後面的輸入也變寬，深度與寬度不再獨立。這是示意，不是所有區塊都恰好等寬。

![Fig.3：縮放牽動通道](figures/main_fig03.png)

來源：Wang et al., CVPR 2023，PDF第3–4頁／印刷第7466–7467頁，§3.2第1–2段及Fig.3；第1段跨頁。

**做法。**【原論文】加深計算區塊後，計算輸出通道變化，對轉換層進行對應寬度縮放。圖(a)原模型，(b)只加深牽動後續輸入，(c)協同調整。Wang et al., CVPR 2023，PDF第3–4頁／印刷第7466–7467頁，§3.2第1–2段及Fig.3；第1段跨頁。

**證據。**【原論文】Table 3以v7-X light為base；compound為計算區塊深度1.5倍、轉換層寬度1.25倍；depth-only列則是2.0d，不能誤讀成1.5d。compound為52.9 AP，高於width-only的52.4與depth-only的52.7。Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.4.1第1段及Table 3；base、width only、depth only、compound列，#Param.、FLOPs、Size、AP val、AP val 50、AP val 75欄；640、COCO val2017。

【分析推論】支持該組設計下的效能／資源取捨；不是任意架構的最佳縮放定理，也沒有完整搜尋空間或多seed變異證據。

## 模型家族對照

| 模型／來源 | 本版可確認內容 | 不可推定 |
|---|---|---|
| tiny、YOLOv7、W6；主文§5.1 | 分別面向邊緣、一般、雲端GPU；tiny用leaky ReLU，其餘用SiLU | 三者包含完全相同模組 |
| X；主文§5.1 | 由YOLOv7做neck堆疊及複合縮放 | 只是把所有層等比例放大 |
| E6／D6；主文§5.1 | 由W6縮放 | 所有規模的最優訓練設定相同 |
| E6E；主文§5.1及補充Fig.A3–4 | E-ELAN與局部輔助頭的討論對象 | 群組卷積／shuffle一定以字面運算部署 |
| 官方yolov7.yaml；C04 | 末端IDetect、P3／P4／P5三尺度、三個RepConv | 標準版也有與P6相同的輔助頭 |
| 官方w6與e6e.yaml；C05–C06 | IAuxDetect，P3／P4／P5／P6四尺度 | 每個偵測尺度就是一個aux head |

原文來源：Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.1第1–2段。 補充來源：Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。 官方配置來源：[C04–C06](01_SOURCE_AND_CLAIMS.md)。
