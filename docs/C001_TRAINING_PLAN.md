# C001｜960尺寸、60輪操作與驗收

## 已完成結案｜2026-10-31（目前有效）

C001完整60輪，最佳58輪EMA，mAP50 77.32%／mAP50:95 61.06%；同val對B001嚴格mAP下降2.26個百分點。完整分析reports/private/S4_2026-10-31_C001_review_v1/REPORT.md，總表已更新。程式／資料／權重版本與輸入／有效hyp、anchors皆核對通過，沒有重跑模型。

C001已完成，以下GPU／正式命令只留歷史紀錄，勿再次執行，不刪除／覆寫或續跑原run。下一輪單一超參數提案先討論，test封存。

2026-10-30：**使用者已完成新版960 GPU驗收，Codex核對PASS，現在可開始第3步60輪正式訓練。** 驗收17.48秒、MPS／FP32／fallback0、2次合成更新、正式圖片更新0。37份程式／設定、資料、權重與環境均相同；不需重跑第2步。正式訓練尚未開始，GPU運算由使用者執行。原提案docs/C001_PROPOSAL.md保留為提案期快照，最新操作以本文件及HANDOFF為準。

## 目的、設定與比較界線

與B001比較train／val 640→960的完整方案；維持60輪、train batch1／val batch2／workers0、MPS／FP32／fallback0、SGD、lr0=0.01、lrf=0.1、warmup3、loss_ota0、seed20261029、原anchors且停用重估。從同一官方weights/pretrained/yolov7_training.pt重新開始，不使用B001 best／last或合成驗收權重續訓。

輸入hyp仍configs/hyp.cpu.compat.yaml，不能使用hyp.effective.yaml作輸入。既有三層／五類公式令預期實際obj=1.575、cls=0.01875、box=0.05；輸入obj仍0.7。這是完整960方案，不能把差異完全歸因於尺寸。未改vendor、座標還原、fitness、AP或混淆矩陣演算法。

資料保持train560／890框／60空、val120／244框／12空，五類ID不變、1194／2393同集合、801／180同val場景組保留。test不參與，也不匯入labels/test。原圖、人工框、原權重、A001／B001與診斷舊run不寫入。

## 1. CPU資料乾跑（Codex已通過，可自行重查）

目的：比對B001實際opt／輸入hyp／effective hyp／anchors及程式快照，核對資料、權重與新版設定。沒有--execute，不import torch、建模、GPU運算或建立run；只核對檔案與版本，不重做人工標註或身份稽核。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment C001 --epochs 60
```

驗收：PASS_PREFLIGHT_ONLY、planned_epochs=60、input_size=960、expected_effective_obj=1.575、training_started=false及上述train／val數量。任何版本不同就停止，不手動放寬檢查。

## 2. 新版960 GPU合成驗收（已完成，下列命令僅留紀錄）

目的：驗證新版程式／設定能在MPS FP32執行960正／負例更新、batch2驗證、原生NMS、EMA、矩陣原始計數及checkpoint存讀。入口變更並新增C001設定，追蹤檔案為37份；舊v5或B001診斷PASS均不能代替。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage device-check --experiment C001 --execute --run-dir runs/mps/device_check_2026-10-30_C001_v1
```

不要預先建立結果目錄，也不要重複執行同一命令。若已存在或失敗，保留原目錄交Codex核對，不刪除、不覆寫、不自動換CPU、batch或尺寸。使用既有Python，無需安裝套件或建立環境。

驗收流程：train形狀[1,3,960,960]，正／負例各1次合成SGD更新，有限loss／梯度且參數改變；EMA更新2次。val一次batch2、形狀[2,3,992,992]，含正例與空例；992是960在rect=True／pad=0.5下的方形padding上限，用於覆蓋實際驗證張量成本，不是把C001名義尺寸改為992。

驗證仍使用AP conf0.001、NMS IoU0.6、v5_metric=False、矩陣conf0.25／匹配IoU0.45，列預測欄真值。合成真值總數1、圖片2，成績僅測流程，不能當C001辨識成績。合成更新使用小學習率0.0001，不是正式SGD設定，不讀正式圖片進模型。

預期新目錄含preflight.json、37份code_snapshot、command.json、console.log、synthetic_hyp.effective.json、synthetic_validation.json、synthetic_roundtrip.pt及report.json，或failed.json。報告須status=PASS、device=mps、precision=FP32、fallback_env=0、synthetic_optimizer_steps=2、formal_image_optimizer_steps=0、device_profile符合960／batch2／EMA。取樣記憶體不是全程精確峰值，合成驗收也不保證完整60輪沒有資源問題。

**本步已由使用者完成並經Codex核對PASS，勿再次執行相同命令，也不要刪除結果目錄。請接第3步。**

## 3. 現在由使用者執行：C001正式60輪

目的：以同一官方權重重新開始，完成60輪960訓練與逐輪val120評估，獨立保存runs/experiments/C001。新版GPU已核對PASS；不需再等文書更新或重跑驗收。

下列命令使用macOS內建caffeinate，在這次Python訓練執行期間避免閒置／系統休眠，無需安裝；螢幕可關閉。不要手動選擇睡眠、關機或中止終端。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i -s /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment C001 --epochs 60 --execute --device-report runs/mps/device_check_2026-10-30_C001_v1/report.json --run-dir runs/experiments/C001
```

不要預先建立正式目錄或重複執行命令，禁止覆寫或隱含續訓；正式起點仍官方權重，不是合成checkpoint。入口會嚴格比對程式／設定雜湊、套件、Python、資料、官方權重及C001驗收範圍；不同即停止要求新驗收，不改舊報告或放寬檢查。若中斷或失敗，保留全部run與failed.json，不改CPU／batch／尺寸，交Codex分析。

預期60輪與33,600個訓練batch，完整產物與驗收標準如下。正式完成或失敗後回覆結果即可，Codex讀取runs/experiments/C001分析，不必上傳或壓縮。

正式流程驗收為60輪、33,600個MPS訓練batch、實際optimizer更新與有限梯度、骨幹參數改變、best／last EMA存讀通過。各輪同val120與EMA，依fitness=0.1×mAP50+0.9×mAP50:95選最佳；最佳與最後分開。流程PASS不要求分數必須提升。

保存程式／設定快照、資料與權重雜湊、指令、Python與套件、opt.yaml、輸入hyp.yaml、hyp.effective.yaml、anchors.effective.json、60輪與五類完整指標、best／last權重、曲線、最佳／最後矩陣原始計數、成功／失敗日誌、程式與鐘錶兩種時間、MPS記憶體取樣。C001實際hyp須僅obj相對B001連動，anchors保持原九組，否則停止並保留失敗報告。

## 完成後分析與下一階段

Codex比較B001與C001各自最佳EMA在原方案尺寸的val成績，主要看mAP50:95，兼看Bart AP／Recall、Maggie AP／Recall、Lisa↔Maggie混淆、其他類別取捨、時間及記憶體。AP操作點與固定矩陣Recall不混算；801／180困難案例可以另外描述，但完整val成績不得刪除其真值。

若需要C001最佳權重逐圖推論，另準備對應960的診斷入口與驗收，不能直接套用舊B001權重／640診斷。完成後仍可依val證據討論學習率、loss或增強等後續單一主要變更；現在沒有固定最終模型或動用test。
