# 圖表與圖片解說

## 圖像性質

- main_*與supp_*為從已核對PDF裁切的原圖／表，沒有修改模組、連線或數值；裁切圖若未含原圖說，以下文字補足來源與閱讀方法。
- derived_speed_ap.png為「依原論文重繪／選列」，不是官方原圖；數據見[重繪資料](../sources/derived_chart_data.json)。
- 逐頁檔的Mermaid流程為「教學示意」，只描述功能，不當成完整官方架構。
- 圖的原始文字多為英文；本文件與逐頁內容提供繁體中文解釋。
- 不從其他實作專案取用圖、影像或結果。

裁切座標、PDF頁碼及像素大小見[figure_manifest.json](../sources/figure_manifest.json)。本機圖檔連結全部相對本目錄。

## 使用與指圖指南

### main_fig01.png

**性質／使用頁：** Fig.1；S02。

![Fig.1](main_fig01.png)

**圖表解說：** 越左推論時間越短，越上AP越高；橫軸標示V100 batch 1。每個點代表不同配置。不能跨曲線任意拼接速度與AP。

**來源與條件：** Wang et al., CVPR 2023，PDF第1頁／印刷第7464頁，§1第2段；背景圖Fig.1。

### main_fig02.png

**性質／使用頁：** Fig.2；S06。

![Fig.2](main_fig02.png)

**圖表解說：** (a)VoVNet、(b)CSPVoVNet、(c)ELAN、(d)E-ELAN；箭頭為前向特徵，梯度沿依賴反向。c是通道，g是群組。分開解釋串接及相加；不是全模型架構。

**來源與條件：** Wang et al., CVPR 2023，PDF第3頁／印刷第7466頁，§3.1第1–2段及Fig.2。

### main_fig03.png

**性質／使用頁：** Fig.3；S07。

![Fig.3](main_fig03.png)

**圖表解說：** (a)原始、(b)加深、(c)複合縮放。加深串接區塊改變後續輸入寬度，轉換層需對應調整。

**來源與條件：** Wang et al., CVPR 2023，PDF第3–4頁／印刷第7466–7467頁，§3.2第1–2段及Fig.3；第1段跨頁。

### main_fig04.png

**性質／使用頁：** Fig.4；S08。

![Fig.4](main_fig04.png)

**圖表解說：** 比較普通與Rep結構、外部殘差及RepConv內部identity。打勾／叉是作者對設計的判斷，不是我們逐配置實測。

**來源與條件：** Wang et al., CVPR 2023，PDF第4頁／印刷第7467頁，§4.1第1–2段及Fig.4。

### main_fig05.png

**性質／使用頁：** Fig.5；S09。

![Fig.5](main_fig05.png)

**圖表解說：** (a)無aux、(b)有aux、(c)各自分配、(d)lead引導、(e)coarse-to-fine。GT是真值；assigner為分配器；loss為損失；箭頭區分預測到分配與目標到loss。

**來源與條件：** Wang et al., CVPR 2023，PDF第4–5頁／印刷第7467–7468頁，§4.2第1段及Fig.5(a–b)；該段跨頁。 Wang et al., CVPR 2023，PDF第5頁／印刷第7468頁，§4.2第2–5段及Fig.5(c–e)。

### main_fig06.png

**性質／使用頁：** Fig.6；B02。

![Fig.6](main_fig06.png)

**圖表解說：** 藍圈標三個卷積位置哪些改為RepConv；(a–e)對應Table 4，不能只比較圖中藍圈數量。

**來源與條件：** Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

### main_fig07.png

**性質／使用頁：** Fig.7；B02。

![Fig.7](main_fig07.png)

**圖表解說：** Dark、CSPDark與反轉後RDark／RCSPDark比較；核次序1×1→3×3與3×3→1×1不同。c／c2代表圖中通道配置。

**來源與條件：** Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

### main_table01.png

**性質／使用頁：** Table 1；B05。

![Table 1](main_table01.png)

**圖表解說：** 全表保留模型、Size與AP系列；improvement百分比需核分母。tiny不同尺寸分開看。

**來源與條件：** Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.2第1段；Table 1，全部模型列，#Param.、FLOPs、Size與AP系列欄；相同訓練設定、COCO val2017，尺寸依列。

### main_table02.png

**性質／使用頁：** Table 2；B05。

![Table 2](main_table02.png)

**圖表解說：** 保留no-TRT及無額外偵測訓練資料條件；test／val同一欄以斜線分開，缺值不補。

**來源與條件：** Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。

### main_table03.png

**性質／使用頁：** Table 3；S07／B05。

![Table 3](main_table03.png)

**圖表解說：** 先確認base是v7-X light；width-only、depth-only與compound資源不同。

**來源與條件：** Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.4.1第1段及Table 3；base、width only、depth only、compound列，#Param.、FLOPs、Size、AP val、AP val 50、AP val 75欄；640、COCO val2017。

### main_table04.png

**性質／使用頁：** Table 4；B02。

![Table 4](main_table04.png)

**圖表解說：** 各列對應Fig.6，AP52.26為base。不同AP指標的最佳列不一定相同。

**來源與條件：** Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

### main_table05.png

**性質／使用頁：** Table 5；B02。

![Table 5](main_table05.png)

**圖表解說：** W6與CSP兩個base分區；不跨區直接算單一模組效果。

**來源與條件：** Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

### main_table06.png

**性質／使用頁：** Table 6；S13。

![Table 6](main_table06.png)

**圖表解說：** E6、1280；最後兩列AP／AP50相同，AP75有0.1差。

**來源與條件：** Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第1段及Table 6；base(v7-E6)、independent、lead guided、coarse-to-fine lead guided列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### main_table07.png

**性質／使用頁：** Table 7；B03。

![Table 7](main_table07.png)

**圖表解說：** E6、1280；constraint有無的總AP同55.9，AP75才不同。

**來源與條件：** Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第2段及Table 7；base(v7-E6)、aux without constraint、aux with constraint列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### main_table08.png

**性質／使用頁：** Table 8；S13。

![Table 8](main_table08.png)

**圖表解說：** E6E、1280；partial aux與一般aux對比，勿接到Table 6不同base。

**來源與條件：** Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第3段及Table 8；base(v7-E6E)、aux、partial aux列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

### supp_figA01.png

**性質／使用頁：** Fig.A1；B01。

![Fig.A1](supp_figA01.png)

**圖表解說：** P5家族原配置；Conv核與通道、串接與上下採樣依原圖保留，Stage不是總層數。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

### supp_figA02.png

**性質／使用頁：** Fig.A2；B01。

![Fig.A2](supp_figA02.png)

**圖表解說：** P6家族原配置；各欄通道及深度不同，不能用一欄代表全部。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

### supp_figA03.png

**性質／使用頁：** Fig.A3；S06／B01。

![Fig.A3](supp_figA03.png)

**圖表解說：** 左概念E-ELAN，右等效架構；不把未出現字面shuffle運算判為一定未用E-ELAN策略。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

### supp_figA04.png

**性質／使用頁：** Fig.A4；B03。

![Fig.A4](supp_figA04.png)

**圖表解說：** 一般aux與partial aux接點；紅圈強調合併前的分支，箭頭與跨尺度線需保留。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

### supp_figA05.png

**性質／使用頁：** Fig.A5；B03。

![Fig.A5](supp_figA05.png)

**圖表解說：** GT、lead、assigner、fine／coarse與兩種loss。粉色及黃色是候選範圍，不是物件類別。3-NN／5-NN不是固定三／五個最終正樣本。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第4段及Fig.A5。

### supp_figA06.png

**性質／使用頁：** Fig.A6；B04。

![Fig.A6](supp_figA06.png)

**圖表解說：** 展示BN可融入卷積的原始概念式。較完整的gamma／beta／epsilon教學推導另見公式檔，不冒稱原圖逐符號已列。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.1.2第1–2段及§A.1.3第1段、Fig.A6–A7。

### supp_tableA01.png

**性質／使用頁：** Table A1；研讀補充。

![Table A1](supp_tableA01.png)

**圖表解說：** 整合主文輔助策略；注意E6與E6E分區。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.2之Table A1–A2；Table A1全部輔助頭策略列、AP val／AP val 50／AP val 75欄；Table A2 v7-E6／v7-D6／v7-E6E列、#Param.／FLOPs／AP val系列欄；COCO驗證集，尺寸未於表內另列。

### supp_tableA02.png

**性質／使用頁：** Table A2；研讀補充。

![Table A2](supp_tableA02.png)

**圖表解說：** E6／D6／E6E的資源不匹配，因此不是嚴格等FLOPs單因素實驗。

**來源與條件：** Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.2之Table A1–A2；Table A1全部輔助頭策略列、AP val／AP val 50／AP val 75欄；Table A2 v7-E6／v7-D6／v7-E6E列、#Param.／FLOPs／AP val系列欄；COCO驗證集，尺寸未於表內另列。

### derived_speed_ap.png

**性質／使用頁：** 依Table 2重繪；S12。

![依Table 2重繪](derived_speed_ap.png)

**圖表解說：** 只選六個YOLOv7變體；FPS越右越快，與Fig.1毫秒軸方向相反。縱軸AP val，從49起。藍640、紫1280；每點數字與模型相連，不跨列拼接。

**來源與條件：** Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。


## 重繪與截圖界線

原圖以完整運作關係為優先，不自行刪去關鍵分支來美化。只裁切頁面周圍空白或正文，圖內連線與表內列欄保持。原表通常過密，正式講述使用逐頁檔的摘選表格，原表放備用提供查證。摘選表需保留Size、資料切分及相關測速條件。

重繪散點圖不是逐層架構圖，也不是因果圖；不連成單一因果改善曲線。讀圖需指出AP軸截斷，以及與Fig.1的速度軸方向不同。
