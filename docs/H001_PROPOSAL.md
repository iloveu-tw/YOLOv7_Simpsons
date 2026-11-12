# H001提案｜D001基準，只降低mosaic機率：1.0→0.5

## H001已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認mosaic0.5，新增configs/H001.json、configs/hyp.H001.yaml、共用入口H分流與src/h001_augmentation_probe.py。相對D001只改mosaic1.0→0.5，cls保持0.3／有效0.01875、box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／其他增強與評估保持。同官方權重重新開始，不接D／F／G或合成權重、不重複縮放effective。

167項不同CPU測試PASS（訓練準備68、總表20、診斷／歷史保護74、增強5），H相關14項於最後版本另重查PASS，不重複計入167。另以640合成PNG／TXT實際走原dataset四張／九張／非拼接、正例／全空例6組，形狀／合法框與機率邊界PASS；只寫暫存及本準備目錄cpu_augmentation_synthetic，不載入YOLO／checkpoint或GPU／optimizer。來源資料乾跑獨立程序不import torch／建模型／run。

核對D001實際opt、輸入／effective hyp、39份封存與同680組資料；新版核心48份包含H設定／hyp與增強驗收helper，已保存快照／指紋與11套件。共用入口已變更，原G訓練45份／G診斷49份及其他歷史PASS均非H已實測；舊G診斷入口預期拒絕目前核心，完成成果保持，不改鬆雜湊或重跑歷史。mosaic機率改變不保證逐輪亂數實現與D相同，也不證明Bart成因。

使用者依docs/H001_TRAINING_PLAN.md第2步執行新版H001 GPU合成驗收（原2次合成更新＋增強三路正空例6次無更新前向）；完成／失敗後Codex核對48份來源、實際增強分支與MPS／FP32，再提供獨立60輪命令。不重跑舊實驗、不用test。

新run預計runs/mps/device_check_2026-11-01_H001_v1，目前未建立。原640正／負例各1次合成更新、EMA2／batch2／672 padding／NMS／矩陣／FP32存讀保持；追加增強正／空×四張／九張／單張的6次eval／no_grad前向，0額外optimizer更新。正式圖片更新0；合成lr0.0001不是正式lr0.005，分數不當H成績。合成來源／cache／分支報告只寫新run的augmentation_probe/，不能只驗hyp字面值。模型運算僅由使用者執行，Codex未啟動GPU。失敗保留、不覆寫／續跑，不自動CPU／尺寸／batch退讓。

六頁總表21筆／40角色／1435參數／390逐輪／42矩陣列，正式完成仍7筆；H001已準備待GPU，正式成績全空。history與2026-11-01_v14保存，15,827來源格／公式／既有內容與格式讀回、變更版面PASS，角色／逐輪／矩陣三頁保持。完整準備報告reports/private/S4_2026-11-01_H001_preparation_v1/REPORT.md。

runs/experiments/H001未建立，禁止預建／覆寫／隱含續訓。GPU核對後才提供正式60輪完整命令，不預填H最佳輪／更新次數／成績。D／F候選與G低誤報參考保持，仍S4、test封存不匯入／調參／選模。沒有新增原圖審圖、原資料／人工框／身份／場景變更、安裝、建環境、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原權重／全部舊run保持。下方H待確認／未實作為歷史。

2026-11-01。**具體方案待使用者確認。** 本輪僅提案、來源核對與交接，不新增H001執行設定／入口／run，不提供GPU或訓練命令。G001訓練及D／F／G逐圖診斷均已完成，不重跑。

## 目的與假設

建議以D001為主要對照，唯一主動變更為輸入mosaic=1.0→0.5。白話說，減少多張影像拼接的使用機會，增加單張影像進入訓練增強流程的機會，觀察能否改善Bart候選與Recall，同時保留其他角色及整體成績。

目前cls0.3／0.375／0.45的嚴格mAP約64.7～64.8%，各類有取捨。G001的801／180同場景22個Bart真值仍全未匹配，其中17個沒有IoU>0.45的同類post-NMS候選、5個有重疊但信心不足。這支持換一個假設探索，**沒有證明mosaic造成問題、框太小或降低mosaic一定有效**；也不能由post-NMS候選推論原始網路完全沒有預測。

選0.5是一次明確、適中的機率對照，保留拼接的多樣性並讓另一條路徑有足夠機會；不是已知最佳值，不直接跳到完全停用。若結果未改善，再依證據討論其他設定或多seed，不自動連續細切數字。

## 已核對的實際程式行為

本專案vendor/yolov7/utils/datasets.py以self.mosaic and random.random()<hyp['mosaic']決定是否拼接；self.mosaic只在augment=True且rect=False時開啟。D001實際訓練rect=False、mosaic1.0、mixup0，訓練與驗證協定保持分開。

- 拼接分支內仍維持原80%四張拼接／20%九張拼接抽樣，不改這個比例。H001在上述條件下理論抽樣機率約四張40%、九張10%、非拼接50%；不是每輪精確配額，也不保證每種來源圖片次數相同。
- 非拼接分支仍會letterbox，並沿原random_perspective／HSV／翻轉等增強，**不是原圖完全不變或取消所有增強**。兩分支的裁切、幾何與框過濾差異屬mosaic機率變更的既有流程效果，不額外修改其程式或閾值。
- mixup、copy_paste、paste_in均維持0；scale0.5、translate0.2、fliplr0.5等原值保持。val不增強，評估方式不改。
- 保持seed20261029，但分支改變會改變亂數消耗與實際增強序列，不保證其他取樣實現、逐輪結果或前幾輪與D相同。這是兩個完整60輪方案比較，不是逐batch嚴格相同的重播。
- train仍固定560張／890框／60空TXT；拼接一次可能取多張同train來源，不代表新增資料或把val／test加入訓練，也不把取樣拼接張數當原資料集張數。

## 唯一主動變更與固定條件

|項目|D001|H001建議|
|---|---:|---:|
|輸入mosaic|1.0|**0.5**|
|輸入／有效cls|0.3／0.01875|相同|
|輸入／有效box|0.05|相同|
|輸入／有效obj|0.7|相同|
|lr0／lrf／optimizer|0.005／0.1／SGD|相同|
|warmup_epochs／warmup_bias_lr|3／0.1|相同|
|epochs／train與val尺寸|60／640|相同|
|train batch／val batch／workers|1／2／0|相同|
|seed|20261029|相同|
|anchors／autoanchor|原anchors／停用重估|相同|
|loss_ota／label_smoothing|0／0|相同|
|mixup／copy_paste／paste_in|0／0／0|相同|
|其他增強與loss權重|D001原值|全部相同|
|資料|train560／890框／60空；val120／244框／12空|相同|
|裝置／精度／fallback|MPS／FP32／0|相同|
|起始權重|官方yolov7_training.pt|同權重重新開始|

mosaic不經cls／obj的模型縮放公式，輸入與實際保存值都應為0.5。確認後由D001的**輸入hyp**準備configs/hyp.H001.yaml，只改mosaic，不用hyp.effective.yaml當輸入。不能以G001 cls0.375或F001 cls0.45起跑再同時改mosaic；H與D才是單一主動變更比較。E001 box0.075也不沿用。

從同官方權重重新開始，不接D／F／G best／last或合成checkpoint，不resume。正式結果擬獨立runs/experiments/H001，目前不建立；原圖、人工框、身份、場景及1194／2393同集合保持。

## 固定評估與判讀

同val120／EMA／640，AP候選conf0.001、NMS IoU0.6、v5_metric=False；矩陣conf0.25／匹配IoU0.45、列預測／欄真值，保留原始計數及原multi_label／座標還原／取整方式。AP P／R採各run共同F1操作點，與矩陣門檻不同，不混算Recall，也不改配對優先序。

依既定fitness=0.1×mAP50＋0.9×mAP50:95選H自己的最佳輪，不預指定D56／F46／G60。主要對照D001最佳56輪：嚴格mAP64.83%、Bart AP50:95 56.14%／Recall57.58%、Maggie AP50:95 46.11%／Recall64.98%，原矩陣180正確／7錯類／57未匹配／30背景FP。

期望Bart候選／Recall改善，但仍主看整體嚴格mAP，兼看全部五類AP／Recall、Lisa↔Maggie錯類、背景FP與成本。F001最佳46輪Maggie嚴格AP53.00%及G001背景FP17只是次要取捨參考，不挑單項宣布H勝出。若要定位H在801／180的個案改善，需另經確認準備H逐圖診斷，不能只由整體矩陣猜測。

單seed／固定val的差距不代表統計顯著或泛化保證；訓練執行PASS也不等於成績改善。完整呈現改善／持平／退步，不預填最佳輪、optimizer次數、成績或新增「差一點就算贏」門檻。即使H變好，也不直接進test或將test結果拿回調參。

## 確認後的最小實作與新增驗收重點

1. 使用者確認**以D001為基準、只改mosaic0.5、cls維持0.3／60輪／640**後，Codex才新增configs/H001.json、configs/hyp.H001.yaml、訓練入口H001分流及必要測試。現在入口只接受A～G，不能直接改舊命令編號執行。
2. 先核對D001實際opt／輸入與effective hyp／39份快照／anchors、同680組資料與官方權重／環境，再做不載入模型的來源與資料乾跑。CPU驗唯一輸入差異mosaic、實際值0.5、其他有效hyp保持、固定路徑／禁止覆寫／續跑、來源變更與歷史PASS拒絕。
3. **補上資料增強分支驗收。** 現有device-check使用合成張量驗模型／loss，雖載入hyp，卻沒有走訓練dataset的mosaic分支，不能據此稱mosaic行為已驗收。新增CPU合成圖片／標註測試，受控覆蓋四張拼接、九張拼接、非拼接、正／空例及機率邊界，驗回傳形狀、有限座標、類別範圍與合法空框；不建立真實模型，不動原資料。
4. 新版使用者GPU合成驗收除原640正／負例更新、EMA、batch2／672 padding、NMS／矩陣及FP32存讀外，須核對由上述合成資料載入路徑產生的輸出可正確送到MPS／FP32，並保留實際分支／形狀與有限值證據。不能只驗hyp字面值或偽造分支PASS。具體合成更新／前向次數依實作scope明列，不預填結果；正式圖片optimizer更新0。
5. 合成圖片／TXT／cache僅寫CPU測試暫存或新版GPU驗收的獨立run，不寫原dataset／labels。vendor不修改，兩分支沿原演算法。實際追蹤清單含新增執行相依，實作後再報檔數／指紋；G訓練45份及G診斷49份PASS都不能當H已實測。原快照與報告保留，不放寬雜湊。
6. Codex完成CPU測試／乾跑後才提供使用者新版GPU驗收指令；使用者執行，Codex核對PASS後才提供正式獨立60輪完整命令。任何失敗保留run／failed／console，不自動CPU、改batch／尺寸、續跑或刪除重來。
7. 正式完成／失敗後Codex只讀核對逐輪、五類、原矩陣、best／last EMA、輸入與實際hyp／anchors／命令／版本與雜湊，分析整體與弱類取捨，再更新六頁總表、history及新版本，完成讀回／版面驗收。

這些驗收是為新增強流程提供證據，不代表mosaic是已證明的錯誤成因，也不授權Codex自行啟動GPU／推論／optimizer或訓練。

## 成本、保存與本輪界線

D／F／G同640／60輪鐘錶約150～153分鐘，可先規劃約2.5小時級等待窗口；H較少拼接可能改變CPU讀圖／增強成本，但不保證更快、更省記憶體或成績提高。程式與鐘錶時間並列，合成／CPU準備另計，取樣記憶體不當全程精確峰值。

每次保存程式／資料／起始與best／last權重SHA、命令、Python／套件、輸入與有效hyp、anchors、逐輪／五類指標、曲線、原始矩陣、合成分支驗收與完整成功／失敗日誌。使用既有Python3.13.7，不安裝、建虛擬環境、Docker／CVAT或Git提交上傳；原權重／舊run／YOLO_CVAT保持。

本輪僅提案及交接，不建立H執行設定／run，不新增總表列或預填成績。六頁v13維持20筆／正式完成7筆，D／F候選與G低誤報參考保持。仍S4，test120封存，不匯入labels/test、不推論／調參／選模；沒有新增審圖或原資料／標註／身份／場景切分變更。
