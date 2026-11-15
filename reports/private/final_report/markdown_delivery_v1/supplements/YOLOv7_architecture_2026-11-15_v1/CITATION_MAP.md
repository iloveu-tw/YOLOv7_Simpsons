# YOLOv7原論文引用位置表｜2026-11-15

引用基準為本機CVF CVPR2023會議版12頁，印刷頁7464–7475；PDF頁1對應7464。arXiv另有版本，不沿用本表頁碼。段落序號是本分析依每小節正文、先左欄後右欄跨頁連續計數；圖說、表格不算正文段落。這是定位慣例，並非論文本身有印出的段號。

[開啟原論文PDF](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf)。SHA-256：`ba3fd0635a412b726b2bdab6ec9c88254f9d40248eb4f6a4a8d1f46420ffa46d`。

| ID | 主張／定位用途 | PDF頁／印刷頁 | 章節與段落位置 | 轉述範圍 | 圖表／公式 |
|---|---|---|---|---|---|
| P01 | 論文整體研究定位 | [PDF 1／印刷7464](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=1) | Abstract，唯一正文段落；另參§1跨頁說明 | 不是單一新層：架構、縮放與可訓練技巧共同設計 | Fig.1 |
| P02 | ELAN與E-ELAN的關係 | [PDF 3／印刷7466](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=3) | §3.1正文第1段（左欄）及第2段（左欄末跨右欄上半） | 維持梯度路徑設計，E-ELAN另加入expand／shuffle／merge cardinality | Fig.2(c)(d)及圖說 |
| P03 | 串接式模型縮放 | [PDF 3／印刷7466](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=3) | §3.2第1段由PDF3右欄跨PDF4左欄；第2段在PDF4左欄中段 | 深度會影響串接後的輸入通道，需協調計算塊深度與轉換層寬度 | Fig.3，PDF4／印刷7467 |
| P04 | 規劃式重參數化 | [PDF 4／印刷7467](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=4) | §4.1第1段在左欄；第2段由左欄末跨右欄Fig.4圖說之後 | RepConv位置與identity分支須配合周圍梯度路徑，不能到處機械替換 | Fig.4及圖說 |
| P05 | 主頭與輔助頭 | [PDF 4／印刷7467](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=4) | §4.2第1段由PDF4右欄末跨PDF5左欄上方 | 深度監督與lead／auxiliary head用途；不是三尺度就代表三個輔助頭 | Fig.5(a)(b)，PDF5／印刷7468 |
| P06 | lead引導分配 | [PDF 5／印刷7468](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=5) | §4.2第3段由左欄下半跨右欄首兩行；第4段位於右欄上半 | 主頭預測與GT共同產生標籤，引導主頭與輔助頭 | Fig.5(d) |
| P07 | coarse-to-fine分配 | [PDF 5／印刷7468](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=5) | §4.2第5段，右欄粗體方法名起至欄末 | 輔助頭較粗目標、主頭較細目標與額外正樣本限制 | Fig.5(e) |
| P08 | Conv-BN融合 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | §4.3唯一正文段落，第(1)項，左欄 | 推論時把BN統計量與仿射參數併入卷積 | 無獨立公式號 |
| P09 | 隱式加乘知識 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | §4.3唯一正文段落，第(2)項，左欄 | 來自YOLOR的加法／乘法隱式向量可以與卷積合併 | 無獨立公式號 |
| P10 | EMA的來源與用途 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | §4.3唯一正文段落，第(3)項，左欄末 | EMA列為既有技巧，用作最後推論模型 | 無獨立圖號 |
| P11 | COCO實驗協定 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | §5.1正文第1段，左欄下方 | 原論文從零訓練，train2017／val2017／test2017用途分開 | 不是本專案遷移學習設定 |
| P12 | 家族變體與E-ELAN適用範圍 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | §5.1正文第2段，右欄上半；其中E6轉E6E句群 | E-ELAN用於E6得到E6E，不能直接與標準yolov7.yaml等同 | 同段亦說明tiny與其他模型活化差異 |
| P13 | 標準YOLOv7基準數值 | [PDF 6／印刷7469](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=6) | Table1上半，YOLOv7資料列及欄名 | 36.9M、104.7G、640、COCO val AP51.2% | Table1資料列，不是正文段落 |
| P14 | 各變體速度／AP比較 | [PDF 7／印刷7470](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=7) | Table2，YOLOv7與YOLOv7-E6E各自資料列、表頭條件 | 標準與E6E分開報告；不把E6E56.8%AP當標準模型成績 | Table2資料列；no-TRT、V100、COCO |
| P15 | 縮放消融證據 | [PDF 7／印刷7470](../../reference/reports/private/literature/2026-11-13_v1/YOLOv7_CVPR2023.pdf#page=7) | §5.4.1唯一正文段落，左欄；Table3在右欄上方 | compound scaling是架構深寬協調，不等於單純把輸入640改960 | Table3 |

本表只定位原文。640輸入的80／40／20特徵圖、層號、通道數、37,218,132參數等是本機程式及靜態推導證據，不能偽裝成上述論文段落寫出的數字。本文沒有大量逐字引用，主要使用繁體中文轉述與獨立程式核對。
