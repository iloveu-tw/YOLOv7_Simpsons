# H001操作順序｜mosaic0.5／cls0.3／640／60輪

## H001已完成：最佳56輪，Bart嚴格AP改善、整體未超過D001｜2026-11-01（目前有效）

H001完整60輪／33600 batch／625次optimizer更新，使用者MPS FP32／fallback0實跑PASS。Codex唯讀核對48份當前／封存來源、11套件／Python、同680組train／val資料／官方權重／anchors、D001實際opt與輸入／effective hyp及39份快照、全部逐輪／五類／矩陣與fitness、best／last SHA與ZIP CRC；未import torch／載入模型／推論或重跑GPU。

相對D001只有mosaic1.0→0.5，cls0.3／有效0.01875、box0.05／obj0.7／lr0.005／60輪／640／seed／anchors／其餘增強與評估保持，官方權重重新開始、resume=False。最佳56輪P83.01%／R71.54%／mAP50 77.28%／嚴格mAP64.45%；D64.83%，H較D低0.37545百分點。最後60輪嚴格mAP62.94%，不可混用最後與最佳成績；mAP50單項最高52輪78.13%，仍依原fitness採56輪。

Bart嚴格AP56.14%→61.00%（+4.85點）、Recall57.58%→58.55%（+0.97點），Homer嚴格AP／Recall亦改善；Marge Recall79.49%→69.23%、Lisa嚴格AP80.27%→73.34%、Maggie嚴格AP46.11%→45.72%／Recall64.98%→59.93%退步。H最佳矩陣182正確／10錯類／52未匹配／30背景FP（D180／7／57／30）。Bart38正確／4錯類／24未匹配，D38／1／27，少未匹配不能當多抓對；Lisa→Maggie3、Maggie→Lisa1，互錯由D2增為H4。未保存H逐圖候選，不定位特定sample_id或推斷轉移／因果。

後十輪平均嚴格mAP61.98%→63.30%，val box／cls降、obj略升，沒有足夠證據判定持續過擬合；最後比最佳退步不保證加輪能救回。程式152.61分鐘／鐘錶152.61分鐘，10:25:14～12:57:50、約2小時32分37秒，較D多2.62分鐘，成本相近。autocast FutureWarning未中斷這次完整訓練，不改vendor；單seed與固定val限制保持。

最佳56輪；嚴格mAP64.45%低於D64.83%。Bart嚴格AP61.00%／Recall58.55%較D提高4.85／0.97點，Homer亦改善；Marge Recall69.23%、Lisa嚴格AP73.34%、Maggie嚴格AP45.72%／Recall59.93%退步。原矩陣182正確／10錯類／52未匹配／30背景FP，Lisa與Maggie互錯4框。保留D整體、F的Maggie與G低誤報參考，H作Bart嚴格AP改善參考，尚未定最終模型。

建議先討論H001最佳56輪的val逐圖診斷，重用D／F／G既有輸出，核對Bart提升是否涵蓋801／180同場景，以及Lisa與Maggie混淆代價；確認後才實作新版入口與GPU驗收。不直接加輪、續訓或使用test。

六頁總表22筆／正式完成8筆、45角色／1530參數／450逐輪／48矩陣列。history與2026-11-01_v16保存，17,561來源格／公式／既有結果與格式讀回及六頁變更版面PASS；A～G及所有合成／失敗紀錄保持。完整分析reports/private/S4_2026-11-01_H001_review_v1/REPORT.md、summary／comparison_DFGH／audit／delivery_audit。

仍S4、尚未定最終模型。H001診斷僅下一步建議，尚未確認／實作／GPU驗收／執行；原48份訓練PASS不當新診斷已驗收。train560參與optimizer，val120只驗證／選最佳輪，test120封存、不匯入labels/test／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／全部舊run保持。H001已完成，下方可開始與正式命令為歷史，請勿重跑。

## H001新版GPU已核對PASS，可開始正式60輪｜2026-11-01（目前有效）

使用者完成runs/mps/device_check_2026-11-01_H001_v1，10:18:42～10:18:59、程式／鐘錶約16.70秒。MPS FP32／fallback0，原640正／負例各1次合成更新、有限梯度／參數變動、EMA2／batch2與672 padding／NMS／矩陣／FP32存讀PASS。增強正／空×四張／九張／單張共6次eval／no_grad前向PASS，均[1,3,640,640]／MPS FP32／有限輸出，空例0框；這六次optimizer更新0。正式圖片更新0，合成lr0.0001與分數不當正式lr0.005或H成績。

Codex唯讀核對48份目前／封存來源、11套件／Python、680組資料、官方權重、mosaic0.5／有效cls0.01875／box0.05／obj0.7、原評估與合成checkpoint ZIP CRC。增強report與root checks一致，38份合成PNG／TXT／cache雜湊正確，6組輸入雜湊與框數逐一等於CPU 640驗收，非只驗hyp字面值。未import torch／載入模型或重跑GPU。程式／設定未再改動，新48份驗收適用；不延伸為未執行的正式60輪已驗收。

H001新版48份GPU與增強三路6次無更新前向已核對PASS；現在由使用者依docs/H001_TRAINING_PLAN.md最新完整命令開始獨立60輪／640／mosaic0.5／cls0.3，同官方權重重新開始。完成／失敗後Codex分析；不重跑GPU、不預建／續訓、test封存。

runs/experiments/H001未建立，禁止預建／覆寫／隱含續跑；失敗保留run／failed／console交Codex，不自動CPU／batch／尺寸退讓。相對D001只改mosaic1.0→0.5，cls0.3／60輪／640／lr0.005、box0.05、原seed／anchors／其他增強／資料／評估保持，不接D／F／G或合成checkpoint續訓，不把effective當輸入再縮放。實際增強序列不保證與D相同，機率不當精確配額。

六頁總表22筆／40角色／1463參數／390逐輪／42矩陣列，正式完成仍7筆。新增GPU_CHECK_H001_001合成紀錄，H001正式列可開始、成績空白；history與2026-11-01_v15、15,993來源格／公式／既有結果與格式讀回及變更版面PASS，角色／逐輪／矩陣三頁保持，合成分數不列正式辨識成績。完整稽核reports/private/S4_2026-11-01_H001_device_review_v1/REPORT.md。

正式完成後Codex核對逐輪／五類／best與last EMA／原矩陣、來源及程式／鐘錶時間，主要比較D001最佳56輪，兼看F／G取捨。主看嚴格mAP，Bart／Maggie及其他類與成本完整呈現，不混算AP與矩陣Recall、不預填H最佳輪／更新次數或成績。仍S4、D／F候選與G低誤報參考保持，test封存不匯入／調參／選模。沒有新增原圖審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入，原圖／權重／全部舊run保持。以下待GPU為歷史。

### 現在執行的正式60輪完整命令

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline \
  --experiment H001 \
  --epochs 60 \
  --execute \
  --device-report runs/mps/device_check_2026-11-01_H001_v1/report.json \
  --run-dir runs/experiments/H001
```

不需再跑合成驗收或等文書；完成或失敗後交Codex核對原始結果。

## H001已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認mosaic0.5，新增configs/H001.json、configs/hyp.H001.yaml、共用入口H分流與src/h001_augmentation_probe.py。相對D001只改mosaic1.0→0.5，cls保持0.3／有效0.01875、box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／其他增強與評估保持。同官方權重重新開始，不接D／F／G或合成權重、不重複縮放effective。

167項不同CPU測試PASS（訓練準備68、總表20、診斷／歷史保護74、增強5），H相關14項於最後版本另重查PASS，不重複計入167。另以640合成PNG／TXT實際走原dataset四張／九張／非拼接、正例／全空例6組，形狀／合法框與機率邊界PASS；只寫暫存及本準備目錄cpu_augmentation_synthetic，不載入YOLO／checkpoint或GPU／optimizer。來源資料乾跑獨立程序不import torch／建模型／run。

核對D001實際opt、輸入／effective hyp、39份封存與同680組資料；新版核心48份包含H設定／hyp與增強驗收helper，已保存快照／指紋與11套件。共用入口已變更，原G訓練45份／G診斷49份及其他歷史PASS均非H已實測；舊G診斷入口預期拒絕目前核心，完成成果保持，不改鬆雜湊或重跑歷史。mosaic機率改變不保證逐輪亂數實現與D相同，也不證明Bart成因。

使用者依docs/H001_TRAINING_PLAN.md第2步執行新版H001 GPU合成驗收（原2次合成更新＋增強三路正空例6次無更新前向）；完成／失敗後Codex核對48份來源、實際增強分支與MPS／FP32，再提供獨立60輪命令。不重跑舊實驗、不用test。

新run預計runs/mps/device_check_2026-11-01_H001_v1，目前未建立。原640正／負例各1次合成更新、EMA2／batch2／672 padding／NMS／矩陣／FP32存讀保持；追加增強正／空×四張／九張／單張的6次eval／no_grad前向，0額外optimizer更新。正式圖片更新0；合成lr0.0001不是正式lr0.005，分數不當H成績。合成來源／cache／分支報告只寫新run的augmentation_probe/，不能只驗hyp字面值。模型運算僅由使用者執行，Codex未啟動GPU。失敗保留、不覆寫／續跑，不自動CPU／尺寸／batch退讓。

六頁總表21筆／40角色／1435參數／390逐輪／42矩陣列，正式完成仍7筆；H001已準備待GPU，正式成績全空。history與2026-11-01_v14保存，15,827來源格／公式／既有內容與格式讀回、變更版面PASS，角色／逐輪／矩陣三頁保持。完整準備報告reports/private/S4_2026-11-01_H001_preparation_v1/REPORT.md。

runs/experiments/H001未建立，禁止預建／覆寫／隱含續訓。GPU核對後才提供正式60輪完整命令，不預填H最佳輪／更新次數／成績。D／F候選與G低誤報參考保持，仍S4、test封存不匯入／調參／選模。沒有新增原圖審圖、原資料／人工框／身份／場景變更、安裝、建環境、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原權重／全部舊run保持。下方H待確認／未實作為歷史。

2026-11-01。使用者已確認方案；H001設定、入口及增強路徑驗收程式已準備。**新版GPU尚未實測，現在只由使用者執行第2步合成驗收。** Codex核對PASS後才提供正式60輪完整命令，不續訓。

## 固定方案與版本

相對D001只改輸入mosaic1.0→0.5；cls維持0.3／有效0.01875、box0.05／obj0.7／lr0.005／lrf0.1、SGD、warmup3／warmup_bias_lr0.1、60輪／train與val640、train batch1／val batch2／workers0、seed20261029、原anchors／停用重估、loss_ota0及其餘增強保持。

mosaic0.5是取樣機率，非精確半數配額；拼接分支仍80%四張／20%九張，非拼接仍有letterbox／原幾何／HSV／翻轉增強。mixup／copy_paste／paste_in仍0。相同seed不保證分支改變後亂數消耗與逐輪結果相同，不宣稱mosaic是已證明漏抓原因。

設定configs/H001.json、輸入configs/hyp.H001.yaml由D001原輸入準備，不以effective再當輸入，不沿用G的cls0.375或F的0.45。從同官方weights/pretrained/yolov7_training.pt重新開始，不接D／F／G best／last或合成checkpoint，正式結果固定runs/experiments/H001，目前未建立。

核心48份包含新增強驗收src/h001_augmentation_probe.py與H設定／hyp，實際清單／指紋／快照見準備報告。共用入口已變更，G訓練45份／G診斷49份以及其他舊PASS均為歷史scope，不當H已實測；舊診斷入口預期拒絕當前核心，不改舊報告或放寬雜湊。

資料仍train560／890框／60空與val120／244框／12空、原身份／場景與1194／2393同集合保持，test120封存、不匯入labels/test、不推論／調參／選模。原圖／人工框／官方權重／全部舊run／YOLO_CVAT不動。

## 1. CPU準備與資料乾跑

CPU測試及來源／資料乾跑紀錄保存於reports/private/S4_2026-11-01_H001_preparation_v1/。不載入YOLO或checkpoint、不執行GPU／optimizer；測試使用CPU假張量／合成圖片與原dataset演算法。資料乾跑獨立程序不import torch／建模型／run。

新增強測試實際經原LoadImagesAndLabels及getitem，驗四張／九張／非拼接、正例／空TXT、機率0.5與條件0.8邊界、形狀／有限值／合法類別／座標、來源標註與亂數狀態不變、拒絕覆寫／符號連結。另有640尺寸CPU合成報告；只生成測試PNG／TXT／cache，寫CPU暫存／準備稽核目錄，不讀正式圖片做增強或改原labels。

如需自行重查，以下僅乾跑：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline --experiment H001 --epochs 60
```

應顯示PASS_PREFLIGHT_ONLY、training_started=false、input_cls0.3、input_mosaic0.5、640；未加--execute不執行模型，也不建立run。

## 2. 現在由使用者執行：新版合成GPU驗收

本次GPU範圍分兩部分：

- 保留原640合成正／負例各1次optimizer更新、有限梯度／參數改變、EMA2、batch2／672 padding、NMS／矩陣、FP32 checkpoint存讀。合成lr0.0001不是正式lr0.005，合成分數不當辨識成績。
- 新增六次eval／no_grad前向：合成正例／全空例分別走四張拼接、九張拼接、非拼接，核對實際分支、輸出送MPS／FP32後的形狀與有限值。這六次沒有optimizer或EMA更新，不修改訓練資料；不只檢查hyp字面值。

**總合成optimizer更新仍2次，正式圖片更新0。** 新增強驗收的圖片／TXT／cache與分支報告只寫該新run的augmentation_probe/；分支採受控抽樣只為確保覆蓋，正式訓練仍走原自然機率，不強制配額。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage device-check \
  --experiment H001 \
  --execute \
  --run-dir runs/mps/device_check_2026-11-01_H001_v1
```

使用既有Python／套件，不安裝或建虛擬環境；caffeinate為macOS內建。不要預建目錄或重複命令。路徑已存在或任何錯誤，保留run／failed／console交Codex，不刪除／覆寫／隱含續跑，不自動CPU／改batch／縮尺寸。

預期保存report／preflight／48份code_snapshot、command、synthetic_hyp.effective、synthetic_validation、synthetic_roundtrip、augmentation_probe/report與來源PNG／TXT／cache、日誌。驗收須PASS、experimentH001、MPS／FP32／fallback0、新48份來源／資料／環境完全一致、有效mosaic0.5／cls0.01875／box0.05／obj0.7、synthetic_optimizer_steps2、formal_image_optimizer_steps0。

checks.augmentation_paths必須PASS，記錄forward_passes6、optimizer_updates0、formal_images0、正／空×三分支共6例，均input_shape=[1,3,640,640]、MPS／FP32、有限輸出，空例target_count0，合成來源雜湊可追溯。合成PASS不保證完整60輪必然成功。完成或出錯後回覆「完成」或貼錯誤，由Codex核對後才進第3步。

## 3. 新報告通過後，才由使用者執行獨立60輪

結果runs/experiments/H001，目前不建立run或提供啟動命令。須使用同48份指紋／資料／權重／Python與套件；任一受追蹤變更須重新判斷驗收。從官方權重重新開始，不resume／使用合成checkpoint，不自動CPU／batch／尺寸退讓；失敗完整保存，不直接刪除重跑同目錄。

實際optimizer次數、最佳輪與分數不預填。完整保存程式／資料／權重SHA、命令、環境、輸入及有效hyp、anchors、60輪訓練／五類驗證指標、最佳／最後EMA、曲線、原始矩陣及成功／失敗日誌。執行完整性PASS不等於成績改善。

固定val120／EMA，AP conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45、列預測欄真值、原始計數，原座標流程保持。依fitness=0.1×mAP50＋0.9×mAP50:95選H自己的最佳輪，不預指定56／60，不混算AP與矩陣Recall。

## 4. Codex結案分析

比較H最佳權重與D001最佳56輪，主看嚴格mAP並兼看Bart／Maggie等五類AP／Recall、Lisa↔Maggie、背景FP、成本；F／G為次要取捨參考。若要定位H在801／180等具體案例，另提H逐圖診斷，不由整體矩陣猜測或回頭改門檻。

程式與鐘錶時間並列；D／F／G約150～153分鐘只供規劃，mosaic降低可能改CPU增強成本，不保證更快或更好。記憶體只報取樣，不當全程精確峰值。總表保留history與新版本，讀回並驗版面，H正式成績在執行前全空。

不改原資料／標註／場景、不安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。仍S4、D／F候選與G低誤報參考保持；後續調參／多seed／test評估均另議，不因單次分數直接進test。
