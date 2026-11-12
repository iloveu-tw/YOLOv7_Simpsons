# F001操作順序｜輸入cls0.45／640／60輪

## F001已完成分析：最佳46輪，保留D／F取捨｜2026-10-31（目前有效）

F001完整60輪／33600 batch／625次更新，使用者MPS FP32／fallback0實跑PASS；Codex核對43份程式／快照、11套件、680組train／val資料、同官方起始權重／anchors、全部逐輪／五類／矩陣及最佳／最後EMA雜湊與ZIP CRC。相對D001只改輸入cls0.3→0.45、有效0.01875→0.028125；box0.05／lr0.005／640／60輪保持，同官方權重重新開始，未續訓。Codex沒有載入torch／模型或執行GPU。

最佳46輪；嚴格mAP64.74%與D001的64.83%近乎持平（−0.08百分點）。Precision93.72%提高7.30點，Recall69.92%下降4.02點；Maggie AP50:95 53.00%提高6.89點，但Recall降至60%，Bart Recall53.78%亦下降。保留D001整體候選與F001高Precision／Maggie候選，未定最終模型。

最佳46輪P93.72%／R69.92%／mAP50 79.12%／mAP50:95 64.74%，最後60輪嚴格mAP61.99%另存。41～50輪至51～60輪train loss下降、三項平均val loss上升、嚴格mAP63.63%→63.02%，有後期過擬合跡象，不直接加輪。cls／total加權尺度改變，不跨組比loss大小當改善。程式151.36分鐘／鐘錶151.36分鐘，19:54:33～22:25:55，兩者並列。

最佳矩陣244真值：正確184／錯類5／未匹配55／背景FP28（D180／7／57／30）。Lisa→Maggie2、Maggie→Lisa0未變；AP與矩陣門檻不同，不混算Recall，尚無F逐圖候選，不推斷sample_id或原因。完整報告reports/private/S4_2026-10-31_F001_review_v1/REPORT.md及summary.json／audit.json。

總表六頁18筆，正式完成6筆、35角色／1222參數／330逐輪／36矩陣列。history與2026-10-31_v10保存，13,451來源格、公式與格式讀回及變更版面PASS；A～E成果保持。F001已完成，不重跑下方歷史訓練命令。

先討論F001最佳46輪val120逐圖診斷，對照既有D001結果，釐清Bart／Marge漏抓與Maggie配對；確認後才準備新版入口與驗收，不進test、不直接加輪。

仍S4、尚未定最終模型；F001診斷尚未提案確認／實作／GPU驗收／執行，訓練43份PASS不當新版診斷已實測。E001診斷是原45份歷史成果，既有D／E逐圖結果可供後續CPU比較，但不放寬舊入口版本保護。test120封存、不匯入labels/test、不調參選模。沒有新增審圖、資料／標註／身份／場景切分變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入，原權重／舊run保持。下方可開始／待執行為歷史狀態。

## 最新狀態：新版GPU已核對PASS，現在可執行60輪｜2026-10-31

使用者完成F001目前43份新版合成GPU驗收，19:40:11～19:40:25，程式／鐘錶約14.85秒。Codex唯讀核對目前來源／快照、11套件／Python、680資料組、有效cls0.028125／box0.05／obj0.7、EMA／NMS／矩陣與checkpoint ZIP CRC通過，沒有載入torch或模型。原程式／設定未改，新報告仍適用。

現在直接執行下列正式命令，不需再跑第2步驗收或等待文書。目的：同官方權重重新開始F001獨立60輪／640／lr0.005／輸入cls0.45，其餘沿用D001（box0.05）。輸出runs/experiments/F001；流程驗收60輪／33,600訓練batch、有限梯度／參數變化、實際optimizer次數、best／last EMA存讀、逐輪／五類／原矩陣與日誌，不保證提升。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage baseline \
  --experiment F001 \
  --epochs 60 \
  --execute \
  --device-report runs/mps/device_check_2026-10-31_F001_v1/report.json \
  --run-dir runs/experiments/F001
```

不要預建F001目錄、重複執行、覆寫或隱含續訓；不接合成／D／E權重。MPS不可用、NaN、記憶體不足或任何錯誤保留run／failed與日誌交Codex核對，不自動CPU／batch／尺寸退讓。caffeinate為macOS內建，隨命令期間避免自動閒置睡眠。

合成optimizer lr0.0001與合成分數不是正式lr0.005或F001成績。使用train560訓練、同val120驗證，test封存。完成／失敗後回覆，Codex依第4步分析並更新總表，並列程式／鐘錶時間，不預填分數或optimizer次數。下方「待GPU／不提供正式命令」保留為歷史，本節優先。

2026-10-31。使用者已確認docs/F001_PROPOSAL.md；F001獨立設定／輸入hyp、入口與CPU測試已準備。**新版GPU與正式訓練尚未執行，均由使用者操作，Codex核對報告。** 這是D001基準的單一cls比較，不接D001／E001權重續訓。

## 固定方案與版本

相對D001只改輸入cls0.3→0.45，依原五類／三層公式，預期effective cls0.028125；box0.05／obj0.7／lr0.005不變。60輪／640、train batch1／val batch2／workers0、SGD lrf0.1／warmup3／bias起始0.1、seed20261029、原anchors／停用autoanchor、loss_ota0／cls_pw1／fl_gamma0與全部增強保持。

使用configs/F001.json與configs/hyp.F001.yaml，同官方weights/pretrained/yolov7_training.pt重新開始。從D001「輸入hyp」複製，禁止拿effective重複縮放；不是從E001的box0.075起跑。分類加權loss與total尺度改變，不能直接跨D／F比較大小判斷提升。

固定train560／890框／60空、val120／244框／12空，EMA驗證；AP conf0.001／NMS IoU0.6／v5_metric=False，矩陣conf0.25／匹配IoU0.45、列預測欄真值，原multi_label／座標還原保持。test封存，不調參／選模。

核心追蹤43份（原41＋F001設定／hyp），共用入口變更。歷史E001訓練41份／診斷45份、D001診斷43份都是原版本成果；檔數相同也不代表清單或雜湊相同，不能替代新F001驗收。舊run／報告不修改、不放寬檢查；E001完成與原分數保持。

## 1. CPU驗收已通過

99項相關CPU測試：訓練準備50、總表16、診斷及歷史保護33。包含F001單一輸入／effective差異、禁止重複縮放／混入E001 box、固定60輪／640／官方起點、未--execute不啟動、拒絕舊PASS／錯誤scope／覆寫／符號連結，以及既有A～E功能保留。共用診斷只用CPU假框與假輸出，不載入YOLO／checkpoint。

資料乾跑不import torch、不建立模型／run，已核對D001實際opt／輸入／effective hyp與原39份快照、同680組來源資料。可自行重查：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment F001
```

預期PASS_PREFLIGHT_ONLY、planned_epochs60、input_cls0.45／input_box0.05／input_lr0.005、training_started=false。沒有--execute就不啟動模型或GPU。

## 2. 現在由使用者執行：F001新版訓練GPU合成驗收

目的：驗收有效cls0.028125／box0.05／obj0.7與640正／負例更新、batch2／672 padding驗證、EMA／NMS／矩陣及FP32 checkpoint存讀。只使用合成資料，正式圖片更新0次；正／負例各1次optimizer更新，共2次。合成optimizer lr0.0001不等於正式lr0.005，合成分數不當F001成績。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py \
  --stage device-check \
  --experiment F001 \
  --execute \
  --run-dir runs/mps/device_check_2026-10-31_F001_v1
```

沿用既有Python；caffeinate為macOS內建，無需安裝／新環境。不要預先建立目錄或重複執行。若目錄已存在、MPS不可用、NaN、記憶體不足或其他錯誤，保留原run／failed.json／日誌交Codex核對，不刪除／覆寫／隱含續跑，不自動改CPU、batch或尺寸。

預期新run保存preflight、43份code_snapshot、指令／日誌、synthetic_hyp.effective.json、合成存讀權重與report。驗收需status=PASS、experiment=F001、MPS／FP32／fallback0、synthetic_optimizer_steps=2、formal_image_optimizer_steps=0、device_profile有效cls0.028125／box0.05、640／batch2／672與EMA／有限梯度／參數變化／存讀通過。

**完成或出錯後回覆「完成」或貼上訊息。Codex先核對新報告與雜湊／實際hyp，再提供正式60輪完整命令。現在只執行本步，不重跑D001／E001或歷史診斷。**

## 3. 新GPU核對後才執行正式60輪

預計獨立保存runs/experiments/F001，現在不建立目錄或提供啟動命令。從同官方權重重新開始，不接合成checkpoint或D／E best／last，不隱含續訓。受追蹤程式／設定、資料／權重／環境變更需重新判斷驗收，不竄改歷史PASS或放寬雜湊。

流程須60輪／33,600訓練batch、有限loss／梯度檢查、實際optimizer更新與骨幹變化、best／last EMA存讀、逐輪／五類／原始矩陣及成功或失敗日誌。optimizer次數依實測，不預填625。依既定fitness選F001自己的最佳輪，不預指定56輪或拿最後輪代替；流程通過不要求成績一定提升。

## 4. 完成後分析與保存

主要對照D001最佳56輪：mAP50 79.20%／mAP50:95 64.83%，Bart Recall57.58%、Maggie AP50:95 46.11%／Recall64.98%。主看mAP50:95，兼看所有角色、Maggie／Bart、Lisa↔Maggie／Marge錯類、背景誤報及時間取捨。保留D001整體候選與B001弱類參考，F001不預先取代或保證提升。

矩陣按原IoU一對一配對，仍可能有其他類候選競爭；不能把錯類數當成完全沒有同類候選，也不能與AP Recall混算。必要逐圖診斷另依版本驗收流程準備，不自動推論。原分類loss／total尺度不同，不跨組直接比大小。

保存指令、Python／套件、程式／設定／資料／權重SHA、輸入與effective hyp、anchors、逐輪／五類、best／last、曲線／矩陣與日誌，程式與鐘錶時間並列。六頁總表保留history、新版本與來源讀回／版面驗收，準備階段F001成績保持空白。仍S4，test封存，未決定最終模型。
