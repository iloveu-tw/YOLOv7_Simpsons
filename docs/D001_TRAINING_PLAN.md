# D001｜640、60輪、lr0=0.005操作與驗收

## 已完成結案｜2026-10-31（目前有效）

D001完整60輪，最佳56輪EMA：mAP50 79.20%／mAP50:95 64.83%，較B001嚴格mAP提高1.51個百分點。Bart Recall未提高、Maggie AP下降，保留取捨。完整核對reports/private/S4_2026-10-31_D001_review_v1/REPORT.md；總表已更新，未重跑模型。

以下驗收／正式命令僅留歷史，D001已完成，勿再次啟動、覆寫或續訓。下一步先討論val逐圖診斷提案，不直接執行或使用test。

2026-10-31。使用者已確認D001提案。獨立設定configs/D001.json、輸入configs/hyp.D001.yaml及Python入口src/run_mps_pilot.py已準備；**新版GPU驗收已由使用者完成並經Codex核對PASS，15.32秒；正式訓練尚未開始，現在可執行第3步。** 不需重跑第2步；39份程式／設定與目前版本一致。原提案docs/D001_PROPOSAL.md保留為歷史討論快照，操作以本文件及最新HANDOFF為準。

## 固定方案與界線

以B001的640／60輪為參考，唯一主動超參數變更lr0由0.01→0.005。從同一官方weights/pretrained/yolov7_training.pt重新開始，不接B001／C001或合成checkpoint續訓。train／val640、train batch1／val batch2／workers0、MPS／FP32／fallback0、SGD、lrf0.1、warmup_epochs3、warmup_bias_lr0.1、seed20261029、loss_ota0、原anchors／停用自動重估與其他增強均保持B001。

D001輸入hyp獨立保存，僅lr0不同，原configs/hyp.cpu.compat.yaml不寫入。禁止把hyp.effective.yaml再作輸入；預期實際obj0.7／cls0.01875／box0.05維持B001，effective lr0為0.005。lrf固定會讓絕對cosine排程隨lr0降低，bias暖身起點仍0.1，因此不宣稱每個batch／組別都精確減半，也不保證效果改善。

資料保持train560／890框／60空與val120／244框／12空、類別與場景切分固定，1194／2393同集合。test保持封存，不匯入labels/test、不訓練／調參／選模；不刪除801／180等困難圖。A001／B001／C001原設定、原hyp、原圖／人工框／官方權重及舊run不改。

## 1. 不啟動模型的CPU資料乾跑

目的：比對B001實際opt、輸入／effective hyp、anchors及原程式快照；D001僅允許已核准的lr0／hyp路徑／實驗識別差異。核對680組train／val資料、來源manifest與官方權重，不是重新人工審圖或重做標註稽核。無--execute，不import torch、不建模型、不建立run。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment D001 --epochs 60
```

預期PASS_PREFLIGHT_ONLY、planned_epochs60、input_size640、input_lr0=0.005、expected_effective_obj=0.7、training_started=false與上述資料筆數。Codex已完成乾跑；本機有變更可先重查，不以此取代GPU驗收。

## 2. 新版D001 GPU合成驗收（已完成，命令僅留紀錄）

目的：新版入口新增D001設定與獨立hyp，受追蹤檔案由37增為39份；需要新實測，不能沿用C001／v5報告或改寫歷史報告。驗收D001的640、batch2、有效hyp、EMA與存讀，合成結果不當辨識成績。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage device-check --experiment D001 --execute --run-dir runs/mps/device_check_2026-10-31_D001_v1
```

本步已完成並核對PASS，不要再次執行相同命令或刪除結果目錄。使用既有Python，不安裝套件或建新環境。若已有目錄、失敗／中斷或任何錯誤，保留全部成果與日誌交Codex分析，不刪除重跑、不改CPU／batch／尺寸或續訓。

驗收內容：train[1,3,640,640]正／負例各1次有限梯度與參數更新，EMA更新2次；val一次batch2形狀[2,3,672,672]，含正／負例。672是640在rect／pad0.5／stride32的方形padding成本覆蓋，不是把名義尺寸改成672。合成SGD學習率固定0.0001；正式訓練設定lr0仍0.005，兩者不混稱。合成流程只測新版執行與紀錄，未使用正式圖片作模型運算，也沒有驗證60輪收斂。

沿用AP候選conf0.001／NMS IoU0.6／v5_metric=False，矩陣conf0.25／匹配IoU0.45、列預測欄真值，原生MPS NMS與FP32 checkpoint CPU保存至MPS讀回。報告須status=PASS、device=mps、precision=FP32、fallback_env=0、synthetic_optimizer_steps=2、formal_image_optimizer_steps=0、device_profile為D001／640／batch2／EMA／training_lr0=0.005。資源紀錄是取樣，不是全程精確峰值。

預期新目錄含preflight.json、39份code_snapshot、command.json、console.log、synthetic_hyp.effective.json、synthetic_validation.json、synthetic_roundtrip.pt及report.json；失敗則failed.json。合成2圖／1真值，任何分數都不是D001正式成績；合成權重不作正式起點。

**本步已由Codex核對通過，請接第3步；不需再次驗收。**

## 3. 現在由使用者執行：D001正式60輪

目的：使用同官方權重重新開始，以640／60輪、lr0=0.005完成獨立D001訓練與同val120評估，結果固定runs/experiments/D001。GPU報告已核對通過，不需再等待文書或重跑驗收。

以下使用macOS內建caffeinate，在Python執行期間避免自動休眠，無需安裝；螢幕可關閉。勿手動選擇睡眠／關機或中止終端。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i -s /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment D001 --epochs 60 --execute --device-report runs/mps/device_check_2026-10-31_D001_v1/report.json --run-dir runs/experiments/D001
```

不要預先建立結果目錄或重複執行；禁止覆寫或隱含續訓。中斷／失敗保留run及failed.json，交Codex分析，不自動改CPU／batch／尺寸。完成或出錯後回覆結果即可，Codex讀取本機run，不需壓縮或上傳。

入口嚴格比對新報告的程式／設定／hyp雜湊、Python、套件、資料、官方權重及D001驗收範圍；不同即停止要求新驗收，不放寬檢查或修改舊PASS。D001不接受舊3輪smoke入口。

正式驗收60輪／33,600批、有限梯度與loss、實際optimizer更新、骨幹參數改變、best／last EMA存讀；更新次數以實際紀錄為準。完整保存experiment／command／preflight、39份程式設定快照、Python與套件、資料／官方權重／best／last雜湊、opt.yaml、輸入hyp.yaml、hyp.effective.yaml、anchors.effective.json、60輪CSV／五類JSON、曲線、最佳／最後矩陣原始計數、成功／失敗日誌、程式與鐘錶時間及記憶體取樣。hyp與B001只有lr0不同，anchors必須相同，否則停止留存。

## 完成後比較

依相同fitness=0.1×mAP50＋0.9×mAP50:95選各組最佳，不預指定D001最佳輪。主看mAP50:95，兼看Bart／Maggie、Lisa↔Maggie、其他類別取捨與成本；AP操作點P／R與固定門檻矩陣分開。B001最佳58輪mAP50 79.29%／mAP50:95 63.32%為參考。

由使用者完成或失敗後，Codex分析原run、更新總表並保留history與新版本，做讀回／版面核對。不預填D001成績，不保證提升或相同耗時；仍S4，不使用test選模型。
