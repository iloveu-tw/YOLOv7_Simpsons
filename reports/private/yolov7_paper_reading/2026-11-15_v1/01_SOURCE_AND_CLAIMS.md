# 來源、版本與主張定位

## 版本固定

| 代號 | 來源 | 頁碼 | SHA-256 |
|---|---|---|---|
| MAIN | [CVF會議主文](sources/YOLOv7_CVPR2023.pdf) | 12頁；PDF1–12＝印刷7464–7475 | ba3fd0635a412b726b2bdab6ec9c88254f9d40248eb4f6a4a8d1f46420ffa46d |
| SUPP | [CVF會議補充資料](sources/YOLOv7_CVPR2023_supplemental.pdf) | 5頁；沒有印刷頁碼 | e76957f48a291e38c13d486bc7a0638409f1ade2e72d2dfca4f056ceeffe1317 |

書目：Chien-Yao Wang、Alexey Bochkovskiy、Hong-Yuan Mark Liao，YOLOv7: Trainable Bag-of-Freebies Sets New State-of-the-Art for Real-Time Object Detectors，CVPR 2023，7464–7475。

官方來源：[CVF書目頁](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_YOLOv7_Trainable_Bag-of-Freebies_Sets_New_State-of-the-Art_for_Real-Time_Object_Detectors_CVPR_2023_paper.html)；[CVF補充資料](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Wang_YOLOv7_Trainable_Bag-of-Freebies_CVPR_2023_supplemental.pdf)。

## 定位慣例

段號是本報告的定位方式，原文沒有印段號。各小節正文先左欄後右欄，跨頁連續；標題、圖說、表格不計段。§5.4.1等次級小節各自計段。表格直接標表號、資料列、欄名及條件，不虛構段號。跨頁段落標完整頁碼。補充資料獨立計PDF頁碼，註明無印刷頁碼。

證據標記：【原論文】作者明寫；【官方實作】固定commit程式；【教學解說】比喻、簡化圖與推導；【分析推論】我們的判讀；【待查證】證據不足。

## 原文主張索引

### E01

Wang et al., CVPR 2023，PDF第1頁／印刷第7464頁，§1第2段；背景圖Fig.1。

### E02

Wang et al., CVPR 2023，PDF第2頁／印刷第7465頁，§1第3–4段。

### E03

Wang et al., CVPR 2023，PDF第3頁／印刷第7466頁，§3.1第1–2段及Fig.2。

### E04

Wang et al., CVPR 2023，PDF第3–4頁／印刷第7466–7467頁，§3.2第1–2段及Fig.3；第1段跨頁。

### E05

Wang et al., CVPR 2023，PDF第4頁／印刷第7467頁，§4.1第1–2段及Fig.4。

### E06

Wang et al., CVPR 2023，PDF第4–5頁／印刷第7467–7468頁，§4.2第1段及Fig.5(a–b)；該段跨頁。

### E07

Wang et al., CVPR 2023，PDF第5頁／印刷第7468頁，§4.2第2–5段及Fig.5(c–e)。

### E08

Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§4.3第1段。

### E09

Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.1第1–2段。

### E10

Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.2第1段；Table 1，全部模型列，#Param.、FLOPs、Size與AP系列欄；相同訓練設定、COCO val2017，尺寸依列。

### E11

Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。

### E12

Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.4.1第1段及Table 3；base、width only、depth only、compound列，#Param.、FLOPs、Size、AP val、AP val 50、AP val 75欄；640、COCO val2017。

### E13

Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

### E14

Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第1段及Table 6；base(v7-E6)、independent、lead guided、coarse-to-fine lead guided列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### E15

Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第2段及Table 7；base(v7-E6)、aux without constraint、aux with constraint列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### E16

Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第3段及Table 8；base(v7-E6E)、aux、partial aux列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### S01

Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

### S02

Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第4段及Fig.A5。

### S03

Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.1.2第1–2段及§A.1.3第1段、Fig.A6–A7。

### S04

Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.2之Table A1–A2；Table A1全部輔助頭策略列、AP val／AP val 50／AP val 75欄；Table A2 v7-E6／v7-D6／v7-E6E列、#Param.／FLOPs／AP val系列欄；COCO驗證集，尺寸未於表內另列。

### S05

Wang et al., CVPR 2023補充資料，PDF第3頁／無印刷頁碼，Table A3；YOLOv7家族及比較模型列，FPS V100／FPS A100、Size、AP test / AP val等欄；batch=1、no-TRT、無額外物件偵測訓練資料，硬體分區、尺寸依列。


## 官方程式固定版本

YOLOv7官方倉庫WongKinYiu/yolov7，commit `a207844b1ce82d204ab36d87d496728d3d2348e7`，commit日期2023-11-03；2026-11-15透過GitHub連線取得。這是供解說的固定公開版本，不宣稱就是論文訓練時的快照。

| 代號 | 檔案範圍 | 用途 |
|---|---|---|
| C01 | [models/common.py L463–584](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/models/common.py#L463-L584) | RepConv、identity條件、BN融合 |
| C02 | [utils/loss.py L1176–1290](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/utils/loss.py#L1176-L1290) | 兩組分配使用lead預測、輔助loss係數及解碼 |
| C03 | [utils/loss.py L1593–1695](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/utils/loss.py#L1593-L1695) | 5-positive／3-positive候選選取 |
| C04 | [cfg/training/yolov7.yaml](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/cfg/training/yolov7.yaml) | 三尺度IDetect、末端RepConv |
| C05 | [cfg/training/yolov7-w6.yaml](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/cfg/training/yolov7-w6.yaml) | 四尺度IAuxDetect |
| C06 | [cfg/training/yolov7-e6e.yaml](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/cfg/training/yolov7-e6e.yaml) | 等效E-ELAN及partial aux配置 |

COCO評估原始程式：cocodataset/cocoapi，commit `8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9`，[cocoeval.py L400–545](https://github.com/cocodataset/cocoapi/blob/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9/PythonAPI/pycocotools/cocoeval.py#L400-L545)。供AP彙總、IoU／recall／area預設定義補充，不當成YOLOv7正文公式。

離線片段見[official_source_excerpts.json](sources/official_source_excerpts.json)；sha是遠端完整檔案的Git blob SHA，不是片段SHA-256。片段沒有執行。

## 必須保留的缺口

- 主文Table 2與補充Table A3的FPS不同，分開列報。
- 補充§A.1.2沒有提供完整時間固定的環境清單，仍指向更新後YOLOR程式。
- 不能推定每項方法在所有變體均啟用。
- 不用arXiv或目前README的數值取代CVF主文數字。
- 本文SOTA（當時最佳）限制在其時代與比較範圍，不推成現今排名。
