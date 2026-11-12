# E001操作順序｜box0.075／640／60輪

## 訓練已完成並分析，請勿重跑下方命令｜2026-10-31（目前有效）

使用者完成60輪，最佳56輪EMA，mAP50 76.93%／mAP50:95 61.80%，未優於D001，保留D001整體候選。完整報告reports/private/S4_2026-10-31_E001_review_v1/REPORT.md。正式run已存在，下方GPU／訓練命令僅留存歷史，不可覆寫或隱含續訓。下一步先討論E001逐圖診斷，尚未實作；test封存。

## 最新狀態：新版GPU已核對PASS，現在可執行60輪｜2026-10-31

使用者完成E001新版41份合成GPU驗收，15:50:49～15:51:05，約15.61秒。Codex唯讀核對目前程式／快照、11套件、680資料組、有效box0.075／cls0.01875／obj0.7、EMA／NMS／矩陣與checkpoint CRC通過，未重跑模型。原程式／設定未改，驗收仍適用。

現在直接執行下列正式命令，無須再跑第2步驗收或等待其他文書。目的：同官方預訓練權重重新開始獨立60輪／640／lr0.005／box0.075，其他沿用D001，使用EMA與同val120。輸出至runs/experiments/E001，驗收需60輪／33,600訓練batch、有限梯度與參數改變、實際optimizer次數及best／last存讀、逐輪／五類／原始矩陣和日誌。這是流程標準，不保證成績提升。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline \
  --experiment E001 \
  --epochs 60 \
  --execute \
  --device-report runs/mps/device_check_2026-10-31_E001_v1/report.json \
  --run-dir runs/experiments/E001
```

不要預建E001目錄、重複執行或隱含續訓；不接合成／D001權重。MPS不可用或任何錯誤保留原run／failed.json與日誌交Codex核對，不自動CPU／batch／尺寸退讓。caffeinate為macOS內建，隨本命令執行期間防止自動閒置睡眠。

合成optimizer小學習率0.0001、合成驗證分數都不是正式超參數／成績；正式lr0.005、box0.075。完成或失敗後回覆，Codex依第4步分析並更新總表，保留程式與鐘錶時間，不預填optimizer次數或分數。

下方「GPU尚未驗收」「不提供正式命令」保留為準備階段歷史，本節優先。test保持封存。

2026-10-31。使用者已確認docs/E001_PROPOSAL.md；獨立設定、輸入hyp、入口與CPU測試已準備，新版GPU與正式訓練尚未執行。以下運算均由使用者執行，Codex核對報告。

## 固定方案

相對D001只改輸入box0.05→0.075。lr0=0.005、lrf0.1、SGD、warmup3／bias0.1、60輪／640、train batch1／val batch2／workers0、seed20261029、原anchors／停用autoanchor、loss_ota0與全部資料增強保持。

使用configs/E001.json與configs/hyp.E001.yaml，從官方weights/pretrained/yolov7_training.pt重新開始；不接D001 best／last續訓。輸入cls0.3／obj0.7，預期effective box0.075／cls0.01875／obj0.7，禁止用effective檔當輸入重複縮放。加權box loss尺度改變，不能直接跨實驗比較加權loss大小判斷提升。

固定train560／890框／60空，val120／244框／12空；EMA驗證，AP conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45、列預測欄真值。test封存、不參與調參或選模。保留D001整體候選及B001弱類參考，E001不預填結果或保證提升。

## 1. CPU準備驗收已通過

64項CPU測試（訓練準備41、總表14、歷史診斷保護9）與資料乾跑通過，不載入torch／YOLO／checkpoint、不建run。新版本41份核心程式／設定有獨立快照；E001新增兩份設定並修改共用入口，D001原39份訓練及43份診斷PASS只代表歷史版本。

可自行重查，不會啟動訓練：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment E001
```

預期PASS_PREFLIGHT_ONLY、planned_epochs60、input_box0.075、input_lr0.005及training_started=false。

## 2. 現在由使用者執行：新版訓練GPU合成驗收

目的：驗收E001有效hyp及640更新、val batch2／672 padding、EMA／NMS／矩陣和FP32 checkpoint存讀。只用合成資料，正式圖片更新0次；正／負例各1次合成optimizer更新，共2次。合成optimizer lr0.0001不等於正式lr0.005，合成分數不是E001成績。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage device-check \
  --experiment E001 \
  --execute \
  --run-dir runs/mps/device_check_2026-10-31_E001_v1
```

既有Python即可；caffeinate為macOS內建，無需安裝或新建環境。不要預先建立目錄，不要重複執行相同命令。MPS不可用、NaN、記憶體不足或其他錯誤都保留run／failed.json與日誌，交Codex檢查；不自動改CPU、batch或尺寸，不刪舊目錄／覆寫／隱含續跑。

預期新目錄含preflight.json、41份code_snapshot、synthetic_hyp.effective.json、command與日誌、report.json及合成存讀成果。需status=PASS、experiment=E001、MPS／FP32／fallback0、synthetic_optimizer_steps=2、formal_image_optimizer_steps=0、device_profile符合640／672與effective_box0.075，核對有效hyp／有限梯度／參數變化／EMA更新與存讀。這是新版本實測，不使用任何舊PASS代替。

完成或失敗後回覆「完成」或貼上錯誤。Codex先核對報告、版本／資料／權重雜湊及實際hyp，再提供正式60輪命令。

## 3. 新GPU核對後才執行正式60輪

預計獨立保存runs/experiments/E001，目前不建立目錄或提供啟動命令。新版程式／設定若改變，需重新判斷並執行相符驗收，不能竄改報告或放寬檢查。從同官方權重開始、不接合成checkpoint或D001權重、不隱含續訓。

完整需60輪／33,600 train batch、實際optimizer更新紀錄、有限梯度／參數變化、best／last EMA存讀、逐輪／五類／矩陣與成功或失敗日誌；更新次數按實際核對，不預填625。依既定fitness選E001自己的最佳輪，不預指定56輪或用最後輪代替。

## 4. 完成後Codex分析與更新

比較D001最佳56輪：mAP50 79.20%／mAP50:95 64.83%；主看mAP50:95，同時檢查Bart Recall、Maggie AP／Recall、Lisa↔Maggie、全部角色誤報與時間取捨。AP與固定矩陣門檻不同，不混算Recall。過程成功不要求分數必須提升，不以單seed結果保證泛化。

保存程式／資料／權重雜湊、指令、Python／套件、輸入與effective hyp、anchors、逐輪／五類、best／last、曲線、原始矩陣、日誌；程式與鐘錶時間並列。六頁總表維護history、新版本與讀回／版面驗收，準備階段E001成績留空。
