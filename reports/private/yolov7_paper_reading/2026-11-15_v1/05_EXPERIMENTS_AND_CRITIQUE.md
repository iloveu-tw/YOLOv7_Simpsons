# 第三、四、五章：實驗證據與批判

所有數值都是原作者報告或依其表格重算，沒有本次實測。AP差用「百分點」，比例另標分母。

## 資料與協定

【原論文】從頭訓練；train2017訓練，val2017驗證及選超參數，test2017作與其他方法比較。Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.1第1–2段。

【補充資料】超參數分tiny、v7／X、W6／E6／D6／E6E三組；simOTA候選top-k在640設定為10，1280設定為20。這個top-k不是最終每個真值固定恰有k個正樣本。Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.1.2第1–2段及§A.1.3第1段、Fig.A6–A7。

【分析推論】同一資料集名稱不代表每筆比較有完全相同預訓練、訓練預算、軟體環境或部署條件。主文Table 1標同設定；Table 2是更廣比較，不能把Table 1說明擴張成全表均由作者統一重跑。

## Table 1：基線比較與百分比問題

| 模型，640 | 參數M | FLOPs G | AP val | AP50 | AP75 | APS | APM | APL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLOR-CSP | 52.9 | 120.4 | 50.8 | 69.5 | 55.3 | 33.7 | 56.0 | 65.4 |
| YOLOv7 | 36.9 | 104.7 | 51.2 | 69.7 | 55.5 | 35.2 | 56.0 | 66.7 |

來源：Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.2第1段；Table 1，全部模型列，#Param.、FLOPs、Size與AP系列欄；相同訓練設定、COCO val2017，尺寸依列。 此處只摘選這兩列；其他原列見下圖。

![Table 1原表](figures/main_table01.png)

【分析推論／重算】AP增加0.4點；按舊基線作分母，參數減少(52.9−36.9)/52.9＝30.25%，FLOPs減少(120.4−104.7)/120.4＝13.04%。原表improvement列寫−43%／−15%，其量級對應以新模型作分母的差距：16/36.9＝43.36%，15.7/104.7＝15.00%。報告不直接把原表百分比口述成「相對舊模型減少43%」。這是對表內顯示數值的分母核算，不推定作者的計算意圖。

【限制】改善非每個指標、每個變體都一致：YOLOR-D6的APS42.4，E6E為40.8，即降低1.6點；更高整體AP不保證小物件AP更高。tiny在Table 1有320與416條件，不能與Table 2的tiny-SiLU 640混為同列。來源同Table 1全部對應列、Size及AP系列欄。

## Table 2：主文的速度與準確率

| 模型 | Size | 參數M | FLOPs G | FPS V100 | AP test | AP val | AP50 test | AP75 test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLOv7 | 640 | 36.9 | 104.7 | 118 | 51.4 | 51.2 | 69.7 | 55.9 |
| YOLOv7-X | 640 | 71.3 | 189.9 | 98 | 53.1 | 52.9 | 71.2 | 57.8 |
| YOLOv7-W6 | 1280 | 70.4 | 360.0 | 80 | 54.9 | 54.6 | 72.6 | 60.1 |
| YOLOv7-E6 | 1280 | 97.2 | 515.2 | 54 | 56.0 | 55.9 | 73.5 | 61.2 |
| YOLOv7-D6 | 1280 | 154.7 | 806.8 | 43 | 56.6 | 56.3 | 74.0 | 61.8 |
| YOLOv7-E6E | 1280 | 151.7 | 843.2 | 35 | 56.8 | 56.8 | 74.4 | 62.1 |

來源：Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。 此處摘選六個家族列，非整張比較表。

【分析推論】E6E是這六列AP最高者，不是家族中最快者；v7-E6E和v7輸入尺寸不同，不能把AP差完全歸因於單一新模組。表中另有更慢但AP更高的模型，例如Dual-Swin-B(HTC)，因此不是「YOLOv7所有指標超過所有模型」。

### 主文與補充FPS分開

| 模型 | 主文Table 2 FPS V100 | 補充Table A3 FPS V100 |
|---|---:|---:|
| YOLOv7 | 118 | 161 |
| X | 98 | 114 |
| W6 | 80 | 84 |
| E6 | 54 | 56 |
| D6 | 43 | 44 |
| E6E | 35 | 36 |

來源：Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。 Wang et al., CVPR 2023補充資料，PDF第3頁／無印刷頁碼，Table A3；YOLOv7家族及比較模型列，FPS V100／FPS A100、Size、AP test / AP val等欄；batch=1、no-TRT、無額外物件偵測訓練資料，硬體分區、尺寸依列。

主文Fig.1橫軸明示V100 batch 1 inference time；補充Table A3也明示batch=1。即使如此，主文與補充數字仍不同，本版沒有足夠證據把差異歸因於特定精度、軟體版本或融合狀態。不得自行以其中一組覆蓋另一組，也不能把V100與A100分區FPS當成同硬體排名。

## Table 3：複合縮放

| 策略 | 參數M | FLOPs G | AP val | AP50 | AP75 |
|---|---:|---:|---:|---:|---:|
| base(v7-X light) | 47.0 | 125.5 | 51.7 | 70.1 | 56.0 |
| width only 1.25w | 73.4 | 195.5 | 52.4 | 70.9 | 57.1 |
| depth only 2.0d | 69.3 | 187.6 | 52.7 | 70.8 | 57.3 |
| compound(v7-X) | 71.3 | 189.9 | 52.9 | 71.1 | 57.5 |

來源：Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.4.1第1段及Table 3；base、width only、depth only、compound列，#Param.、FLOPs、Size、AP val、AP val 50、AP val 75欄；640、COCO val2017。

【分析推論】compound較width-only更少參數／計算且AP更高；較depth-only AP高0.2點但資源略增。不能只說「所有資源都最少」。它與base差1.2點，但base資源少很多；證據重點是取捨，不是零成本增加模型規模。

## Table 4：串接式重參數化

| 配置 | base | Fig.6(a) | (b) | (c) | (d) | (e) |
|---|---:|---:|---:|---:|---:|---:|
| AP val | 52.26 | 52.18 | 52.30 | 52.33 | 52.17 | 52.23 |
| 與base差，點 | 0 | −0.08 | +0.04 | +0.07 | −0.09 | −0.03 |

來源：Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。 Table 4的Model與AP val欄；位置見Fig.6，表內未列輸入尺寸。

【分析推論】有替換後下降的設定，支持「替換位置重要」；不能把最大0.07點當成所有情境下可靠的增益。未列多seed變異。

## Table 5：殘差式重參數化

| 基線家族／配置 | AP val |
|---|---:|
| YOLOR-W6 base | 54.82 |
| RepCSP | 54.67 |
| RCSP | 54.36 |
| RepRCSP | 54.85 |
| YOLOR-CSP base | 50.81 |
| RepRCSP | 50.91 |

來源：Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。 Table 5的Model與AP val欄；結構見Fig.7，表內未列輸入尺寸。

【分析推論】反轉卷積次序與重參數化組合的配置優於表列替換，但不能把效果完全拆成單一identity開關，也不能以0.03點證明統計顯著。

## Table 6：標籤分配策略

| E6設定，1280 | AP val | AP50 | AP75 |
|---|---:|---:|---:|
| base | 55.6 | 73.2 | 60.7 |
| independent | 55.8 | 73.4 | 60.9 |
| lead guided | 55.9 | 73.5 | 61.0 |
| coarse-to-fine lead guided | 55.9 | 73.5 | 61.1 |

來源：Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第1段及Table 6；base(v7-E6)、independent、lead guided、coarse-to-fine lead guided列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

【分析推論】增加輔助訓練與主頭引導的數值方向有支持；最後兩列總AP與AP50相同，AP75差0.1點。原文使用significantly字樣，不等於表中提供統計檢定。

## Table 7：粗目標上限限制

| E6設定，1280 | AP val | AP50 | AP75 |
|---|---:|---:|---:|
| base | 55.6 | 73.2 | 60.7 |
| aux without constraint | 55.9 | 73.5 | 61.0 |
| aux with constraint | 55.9 | 73.5 | 61.1 |

來源：Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第2段及Table 7；base(v7-E6)、aux without constraint、aux with constraint列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

【分析推論】顯示精度下總AP沒有變化，改善表現在AP75；不能宣稱總AP又增加0.1。

## Table 8：局部輔助頭

| E6E設定，1280 | AP val | AP50 | AP75 |
|---|---:|---:|---:|
| base | 56.3 | 74.0 | 61.5 |
| aux | 56.5 | 74.0 | 61.6 |
| partial aux | 56.8 | 74.4 | 62.1 |

來源：Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第3段及Table 8；base(v7-E6E)、aux、partial aux列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

【分析推論】partial較一般aux總AP增加0.3點、較base增加0.5點。不同於Table 6的E6；不能跨表把55.6→56.8全當同一輔助頭技巧的效果。

## 補充Table A1–A2

【原論文／補充】A1整合有無constraint及partial條件，與主文分開的Tables 6–8一起看。A2列E6、D6、E6E，資源與結構均不同。Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.2之Table A1–A2；Table A1全部輔助頭策略列、AP val／AP val 50／AP val 75欄；Table A2 v7-E6／v7-D6／v7-E6E列、#Param.／FLOPs／AP val系列欄；COCO驗證集，尺寸未於表內另列。

【分析推論】補充資料補強配置脈絡，不提供完整因子實驗來分離所有方法交互作用；不能把A2當等FLOPs的E-ELAN單因素測試。

## 公平比較檢查

| 條件 | 可確認 | 本版不填補的缺口 |
|---|---|---|
| 資料切分 | 主文§5.1的train／val／test角色 | 每個外部模型是否同流程重跑 |
| 輸入尺寸 | Tables 1–3、6–8依列提供 | Tables 4–5未直接列尺寸 |
| 硬體 | 主文Table 2 V100；補充A3另有A100區 | 型號細節、驅動及功耗 |
| batch | Fig.1軸及補充A3明示1 | 不能把所有其他表默認相同測速流程 |
| TRT | Table 2與A3標no-TRT | 不代表所有推論優化均關閉 |
| 數值精度 | 這些表未完整逐列列明 | 不自行宣稱全FP32或全FP16 |
| 測時邊界 | Fig.1稱inference time | 是否包含資料傳輸、前處理及NMS，未完整確認 |
| 統計變異 | 表內點估計 | seed數、信賴區間、統計顯著性 |
| 訓練成本 | 作者容許訓練增加成本 | 每項技巧的完整GPU時數、記憶體及能耗 |

定位：Wang et al., CVPR 2023，PDF第1頁／印刷第7464頁，§1第2段；背景圖Fig.1。 Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.1第1–2段。 Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§5.2第1段；Table 1，全部模型列，#Param.、FLOPs、Size與AP系列欄；相同訓練設定、COCO val2017，尺寸依列。 Wang et al., CVPR 2023，PDF第7頁／印刷第7470頁，§5.3第1段；Table 2，全部模型列，#Param.、FLOPs、Size、FPS V100、AP test / AP val、AP test 50、AP test 75欄；no-TRT、無額外物件偵測訓練資料，尺寸依列。 Wang et al., CVPR 2023補充資料，PDF第3頁／無印刷頁碼，Table A3；YOLOv7家族及比較模型列，FPS V100／FPS A100、Size、AP test / AP val等欄；batch=1、no-TRT、無額外物件偵測訓練資料，硬體分區、尺寸依列。

## 可說與不可說

【分析推論】可說：作者提出訓練／部署分離的設計、關注重參數化與多頭分配的相容性，並以模型家族比較及消融支持其選擇。

不可說：所有變體相同、所有技巧免費、所有指標全面領先、對任何資料都有效、已證明統計顯著、我們已重現，或AP等於整體分類正確率。

【待驗證／未來問題】跨資料集泛化、遮擋與小物件的失敗模式、多seed穩定性、等資源因子消融、訓練成本，以及同部署流程下重測。這些是問題清單，不是作者已驗證的失敗案例。
