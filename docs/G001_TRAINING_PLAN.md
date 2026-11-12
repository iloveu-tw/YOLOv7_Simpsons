# G001操作順序｜輸入cls0.375／640／60輪

## G001已完成：最佳60輪，嚴格mAP持平、背景誤報減少｜2026-11-01（目前有效）

G001完整60輪／33600 batch／625次optimizer更新，使用者MPS FP32／fallback0實跑PASS。Codex唯讀核對45份當前／封存來源、11套件／Python、同680組train／val資料／官方權重／anchors、原opt與輸入／effective hyp、全部逐輪／五類／原矩陣與fitness、最佳／最後EMA SHA與ZIP CRC，未import torch／載入模型／重跑GPU。

相對D001只改cls0.3→0.375，有效0.0234375，box0.05／obj0.7／lr0.005／60輪／640／seed／anchors／增強／評估保持，從同官方權重重新開始，沒有續訓。最佳暨最後第60輪P90.80%／R71.71%／mAP50 79.14%／嚴格mAP64.75%；D64.83%、F64.74%幾乎持平（G−D −0.07720點、G−F +0.00741點），單seed不能據此宣布穩定勝負。

G的Maggie嚴格AP45.74%／Recall60%，未保住F53.00%的AP改善；Bart Recall54.55%仍低於D57.58%；Lisa嚴格AP82.74%／Recall82.35%改善，其他類取捨完整列報。最佳矩陣244真值為183正確／7錯類／54未匹配／17背景FP（D180／7／57／30，F184／5／55／28）。G低誤報是同val固定門檻優點，Bart37正確／4錯類／25未匹配、Maggie12／1／7仍有問題；Lisa→Maggie1、Maggie→Lisa1。尚無G逐圖候選，不推斷案例ID或同一框轉移。

後十輪平均嚴格mAP62.29%→63.63%，val box／obj略降、cls略升，無F那種同向後期退步，但最佳在最後不保證加輪有效，不直接續訓。cls／total加權尺度不同不跨組比loss大小，AP與固定矩陣不混算Recall。程式152.68分鐘／鐘錶152.68分鐘，06:08:55～08:41:35；記憶體只報取樣最高，不當精確峰值。

最佳暨最後60輪；嚴格mAP64.75%與D64.83%／F64.74%近乎持平。P90.80%／R71.71%，背景FP17低於D30／F28；Maggie嚴格AP45.74%未保住F53.00%，Recall60%，Bart Recall54.55%仍低於D57.58%。保留D整體／F弱類候選，G作固定門檻低誤報參考，未定最終模型。

先討論G001最佳60輪val逐圖診斷，重用D／F既有輸出，釐清背景FP下降與Bart／Maggie取捨；確認後才實作新版入口及驗收。不直接加輪、續訓或用test。

六頁總表20筆／正式完成7筆、40角色／1376參數／390逐輪／42矩陣列。history與2026-11-01_v13保存，15,506來源格／公式／格式與版面驗收PASS，A～F成果保持；G最佳即最後60輪，best／last獨立保存，不假定檔案SHA必相同。完整分析reports/private/S4_2026-11-01_G001_review_v1/REPORT.md與summary／comparison_DFG／audit／delivery_audit。

仍S4、未定最終模型；G001診斷尚未提案確認／實作／GPU驗收／執行，訓練45份PASS不當新診斷已實測。test封存，不匯入labels/test、不調參或選模。沒有新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／全部run保持。G訓練已完成，下方可開始／待執行命令只供歷史，請勿重跑。

## G001新版GPU已核對PASS，可開始正式60輪｜2026-11-01（目前有效）

使用者完成runs/mps/device_check_2026-11-01_G001_v1，06:04:47～06:05:03、程式／鐘錶約16.36秒。MPS FP32／fallback0、640正／負例有限梯度／參數改變各1次合成更新、EMA2、batch2／672 padding、NMS／矩陣／FP32 checkpoint存讀PASS，正式圖片更新0。合成lr0.0001與分數不當正式lr0.005或G001成績。

Codex唯讀核對45份目前程式／封存快照、11套件／Python、680組資料、官方權重、有效cls0.0234375／box0.05／obj0.7與原評估，合成checkpoint ZIP CRC通過。未import torch／模型或重跑GPU。程式／設定未再變更，新驗收仍適用；歷史F訓練／診斷成果保持，不把該歷史指紋當新版驗收。

G001新版45份GPU已核對PASS；現在由使用者依docs/G001_TRAINING_PLAN.md最新完整命令開始獨立60輪／640／輸入cls0.375，同官方權重重新開始。完成／失敗後Codex分析；不重跑GPU、不預建／續訓、test封存。

runs/experiments/G001尚未建立，禁止預建／覆寫／隱含續跑；失敗保存run／failed／console交Codex，不自動CPU／batch／尺寸退讓。相對D001只有cls0.3→0.375，60輪／640／lr0.005、box0.05、原seed／anchors／增強／資料／評估保持，不接D／F或合成checkpoint續訓，不把effective作輸入重複縮放。

六頁總表20筆／35角色／1309參數／330逐輪／36矩陣列，正式完成仍6筆。新增GPU_CHECK_G001_001合成紀錄，G001正式列可開始、成績空白；history與2026-11-01_v12、13,938來源格讀回／公式與變更版面PASS。按穩定ID保留所有舊結果與格式，角色／逐輪／矩陣三頁保持，合成分數不列正式辨識成績。完整稽核reports/private/S4_2026-11-01_G001_device_review_v1/REPORT.md。

正式完成後Codex分析最佳／最後EMA、五類／逐輪／原矩陣、來源與兩種時間，主要比較D001最佳56輪及F001最佳46輪。cls／total加權尺度不同不跨組直接比loss大小，AP與固定矩陣門檻不同不混算Recall；不預填G最佳輪／optimizer次數或成績。保留D／F候選，仍S4、test封存。沒有新增審圖、資料／標註／場景切分變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／權重／舊run保持。以下待GPU為歷史。

### 現在執行的正式60輪完整命令

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline \
  --experiment G001 \
  --epochs 60 \
  --execute \
  --device-report runs/mps/device_check_2026-11-01_G001_v1/report.json \
  --run-dir runs/experiments/G001
```

不需再跑合成驗收或等文書；caffeinate內建。完成或失敗後回覆，Codex核對原始結果。

## G001已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認輸入cls0.375，新增configs/G001.json、configs/hyp.G001.yaml與共用入口G001分流。相對D001只改cls0.3→0.375，預期effective cls0.0234375；box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／增強／評估保持。同官方權重重新開始，不接D／F或合成權重續訓，不重複縮放effective。cls／total加權尺度不同，不跨組比大小當改善。

129項CPU測試PASS（訓練準備59、總表18、診斷／歷史保護52），未載入YOLO／checkpoint或執行GPU。資料乾跑不import torch／建模型／run，核對D001實際opt、輸入／effective hyp與39份封存、同680組資料；新版核心45份已保存指紋／快照與11套件。共用入口已改，F001訓練43份／診斷47份及D／E歷史PASS均非新版已實測；F001完成與原成績保持，舊診斷入口預期拒絕當前核心，不改鬆雜湊或重跑歷史。

使用者依docs/G001_TRAINING_PLAN.md第2步執行新版G001合成GPU驗收；完成／失敗後Codex核對45份來源／有效cls0.0234375／EMA與存讀，通過後才提供獨立60輪指令。不重跑舊實驗、不用test。

預計runs/mps/device_check_2026-11-01_G001_v1：640合成正／負例各1次optimizer更新、batch2／672 padding、EMA2／NMS／矩陣／FP32 checkpoint存讀。合成lr0.0001與分數不是正式lr0.005或G成績，正式圖片更新0。Codex未執行GPU／模型推論／optimizer；該run及runs/experiments/G001均未建立，禁止預建／覆寫／隱含續跑，失敗保留，不自動CPU／batch／尺寸退讓。

六頁總表19筆／35角色／1281參數／330逐輪／36矩陣列，正式完成仍6筆；G001已準備待GPU，成績全部留空。history與2026-11-01_v11保存，13,772來源格／公式與所有既有內容／格式讀回、變更版面驗收PASS，角色／逐輪／矩陣三頁保持。完整準備報告reports/private/S4_2026-11-01_G001_preparation_v1/REPORT.md。

D001整體候選與F001高Precision／Maggie候選保持，仍S4、未定最終模型，test封存不匯入／調參／選模。沒有新增審圖、資料／人工框／身份／場景切分變更、安裝、建環境、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／舊run保持。以下G待確認／未實作為歷史。

2026-11-01。使用者已確認具體提案，G001設定及入口已準備。**新版GPU尚未實測；現在只由使用者執行第2步合成驗收。** Codex核對通過後才提供正式60輪完整指令，不接舊權重續訓。

## 固定方案

以D001為主要基準，只改輸入cls0.3→0.375；五類／三層原公式下有效cls0.0234375，原box0.05／obj0.7／lr0.005／lrf0.1、SGD、warmup3／warmup_bias_lr0.1、60輪／train與val640、train batch1／val batch2／workers0、seed20261029、原anchors／停用重估、loss_ota0及全部增強保持。

使用configs/G001.json、configs/hyp.G001.yaml及src/run_mps_pilot.py的G001分流。hyp由D001原輸入準備，不把effective再當輸入；同官方weights/pretrained/yolov7_training.pt重新開始，不接D／F best／last或合成checkpoint。正式結果固定runs/experiments/G001，目前未建立，禁止預建／覆寫／隱含續訓。

資料保持train560／890框／60空、val120／244框／12空；原人工框／身份／場景與1194／2393同集合不變。test120不匯入labels/test，不推論或用於調參選模。仍S4，未定最終模型。

## 1. CPU準備與來源保護

CPU測試／資料乾跑結果見reports/private/S4_2026-11-01_G001_preparation_v1/，不載入YOLO或checkpoint、不執行GPU。資料乾跑獨立程序不import torch／建模型／run；核對D001原opt、輸入／effective hyp與39份快照、680組資料／官方權重／anchors、唯一cls差異／縮放、路徑／禁止覆寫、舊PASS拒絕及六頁總表。

目前G001核心45份（原43加G設定／hyp），已保存新指紋／快照與Python／套件版本。共用入口變更後，原F001訓練43份／診斷47份及D／E歷史PASS均不能當新版已驗收；歷史完成成果保持，但原診斷入口預期拒絕目前核心。不改舊報告、不放寬雜湊、不重跑舊實驗。

如需自行重查，以下僅乾跑：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline --experiment G001 --epochs 60
```

應顯示PASS_PREFLIGHT_ONLY、training_started=false、640、input_cls0.375。未加--execute不執行模型，也不建立run。

## 2. 現在由使用者執行：新版合成GPU驗收

目的：驗G001有效cls0.0234375／box0.05／obj0.7在MPS FP32可正常計算，640正／負例、有限梯度／參數變動、2次合成optimizer更新、EMA2、batch2／672 padding驗證、NMS／矩陣、FP32 checkpoint存讀。正式圖片optimizer更新0；合成lr0.0001與分數不是正式lr0.005／G001成績。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage device-check \
  --experiment G001 \
  --execute \
  --run-dir runs/mps/device_check_2026-11-01_G001_v1
```

使用既有Python／套件，不安裝或建虛擬環境；caffeinate為macOS內建。新run目前未建立，請勿預建目錄或重複執行。遇目錄已存在或任何錯誤，保留run／failed與console交Codex，不刪除／覆寫／續跑，不自動CPU／縮尺寸／改batch。

預期保存report、preflight、45份code_snapshot、command、synthetic_hyp.effective、checkpoint與日誌。驗收要求status=PASS、experiment=G001、MPS／FP32／fallback0、與新45份來源／資料／環境完全相同，device_profile有效cls0.0234375／box0.05／obj0.7與形狀正確、synthetic_optimizer_steps=2、formal_image_optimizer_steps=0；其他數值與檔名依實際輸出核對。合成PASS不保證完整60輪資源必然成功。

完成或失敗後回覆「完成」或貼錯誤；Codex核對後才提供正式命令，現在只執行本步。

## 3. 新報告通過後，使用者才執行正式60輪

固定獨立runs/experiments/G001，目前不提供啟動命令、不建立目錄。須同45份程式／設定／資料／權重／環境，變更就重新判斷驗收，不沿用舊PASS。訓練從官方權重重新開始，禁止resume或自動CPU／batch／尺寸退讓；失敗保存完整run，不直接重跑同目錄。

完整預期60輪、每輪train560／val120；實際optimizer次數／最佳輪／分數不預填。資料完整、有限梯度／參數變動、MPS FP32、來源與輸入／有效hyp／anchors正確、逐輪及五類指標、最佳／最後EMA、原矩陣與成功或失敗日誌均須保存；執行完整性PASS不等於成績改善。

同val120／EMA：AP conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45、列預測欄真值、原始計數與原座標流程。按fitness=0.1×mAP50＋0.9×mAP50:95選G自己的最佳輪，不預指定46／56／60。AP操作點與矩陣不混算Recall。

## 4. Codex分析與總表結案

完成後Codex核對best／last／逐輪／五類／原矩陣與來源，與D001最佳56輪、F001最佳46輪比較。主看嚴格mAP，兼看Bart、Maggie、Marge及其他類、Lisa↔Maggie混淆、背景FP和成本；不能只挑單項、不以加權cls／total loss大小跨組判改善。結果可能改善／持平／退步，單seed限制保留。

程式與鐘錶時間並列；D／F約150～151分鐘只供規劃，非等待時間保證。每次保存程式／資料／權重SHA、命令、環境、輸入與實際hyp、anchors、曲線／矩陣／指標／日誌。總表保留history及新版本，讀回並驗版面；G成績在執行前全空，合成分數不當正式成績。

原圖／人工框／官方原權重／舊run／YOLO_CVAT不動；不安裝、Docker／CVAT、Git提交上傳。後續調參／診斷／多seed另提方案，不因一次成績就直接進test。
