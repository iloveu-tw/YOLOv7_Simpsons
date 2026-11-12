# I001配對seed操作順序

## I001四組重複訓練已結案：D整體較佳，H的Bart Recall有改善但伴隨代價｜2026-11-02（目前有效）

使用者已依序完成D20261102→H20261102→H20261103→D20261103，各60輪／33600 batch／625次optimizer更新，合計240輪／134400 batch／2500更新。最佳輪依原fitness重算為58／59／57／48，EMA／MPS FP32／fallback0。四組各51份目前與封存來源、seed收據／實際opt.seed、Python／11套件、同680組資料／官方權重／anchors、輸入與effective hyp、全部逐輪／五類／原矩陣、best／last SHA與ZIP CRC、最終console SHA核對PASS。無Torch／實際模型載入、推論或GPU重跑。

新增配對20261102：D嚴格mAP63.99%、H62.91%（H−D −1.07862點）；20261103：D64.93%、H64.08%（−0.84549點）。新兩對D皆較高，平均H−D −0.96206點。含舊探索seed20261029的三seed D64.58%±0.52點、H63.81%±0.81點（樣本SD、分母n−1，非信賴區間），平均差−0.76652點。新增兩對與舊探索結果分開，三次不宣稱顯著或泛化，不挑最高單次作方案成績。

H的Bart Recall三對皆提高，三seed平均D56.57%→H59.56%，新增兩對平均+4.00點；但Bart嚴格AP20261103由D60.94%→H60.06%，有一對下降。Maggie嚴格AP三對均H較低，三seed平均47.05%→43.86%；Recall兩降一升（20261103 D55%→H60%），平均59.99%→56.38%。Marge Recall三對H較低，平均77.66%→70.08%。完整其他角色保留，不把均值方向套成每次同向。

新增兩對矩陣正確數同seed相同（各180／各174），H錯類13／12高於D8／9，背景FP H38／33高於D33／31，Lisa↔Maggie互錯H4／5高於D1／3。AP與矩陣門檻分開，不混算Recall。四個新run沒有逐圖診斷，不能據總量推斷801／180新seed案例或沿用舊H配對競爭原因。

維持D方案作整體候選，H保留Bart Recall改善參考；最高單次I001_D_S20261103嚴格mAP64.93%只是描述，不自動選最終checkpoint。F Maggie／G低誤報仍是單seed參考，不能與三seed平均作同等穩定性結論。

四組程式合計600.03分鐘、各run鐘錶合計600.02分鐘；2026-11-01 19:23:27～2026-11-02 05:23:36整段經過600.14分鐘（約10小時，含程序間空檔），程式與等待時間分開。完整配對與四組來源稽核reports/private/S4_2026-11-02_I001_review_v1/REPORT.md、training_summary、paired_summary／paired_results、interpretation_data及audit／delivery_audit。

I001多seed比較已完成。建議以D方案作後續整體對照，先討論下一項單一變更的具體目的與提案；不沿用mosaic0.5作整體提升、不自行加輪／續訓／追加seed或新逐圖推論，也不直接進test。最終checkpoint與最終評估流程另行確認。

總表2026-11-02_v1六頁30筆／正式完成12筆、65角色／2170參數／690逐輪／72矩陣列；四筆正式trial獨立保存，沒有虛構彙總訓練列。25,901來源格／公式／原結果與格式讀回及變更版面PASS，history與v18保留；配對統計另按定義式交叉驗證。I001已完成，不需重跑四組腳本或GPU。仍S4、未定最終checkpoint，test封存不匯入／推論／調參／選模；沒有新增審圖、身份投票、標註稽核、資料／人工框／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行與四組連跑指令為歷史。

## I001改為一次啟動四組依序訓練，完成後統一更新總表｜2026-11-01（目前有效）

使用者明確要求第一組完成自動接第二組，依序到第四組，並詢問總表是否可最後一次更新。已改為四組序列執行，中途不需等待Codex分析或更新Excel。每組仍由既有入口獨立保存逐輪／最佳與最後EMA／矩陣／日誌，全部完成後Codex逐組核對再一次更新；若中途失敗，已完成成果保留，停止後續並分析已產生的結果，不補0或換seed。

新增reports/private/S4_2026-11-01_I001_sequential_plan_v1/run_all.sh，只負責固定四條正式命令的順序：D20261102→H20261102→H20261103→D20261103。set -e使任一程式非零結束即停止；caffeinate覆蓋整段shell執行。這是使用者執行的啟動腳本，Codex未啟動它；沒有背景排程、並行訓練、自動重試、跳過舊run或隱含續訓。每次仍檢查本trial GPU指紋與新目錄，腳本不可重複啟動，已有目錄會停止。

使用者已改為授權四組依序自動銜接：依docs/I001_TRAINING_PLAN.md最新一次啟動命令執行run_all.sh，全程caffeinate，任一失敗停止；全部完成或中斷後Codex逐組核對並一次更新總表，不需中途等待分析。四組原51份GPU驗收仍適用，test封存。

核對當下四個正式run均未建立，四組新版GPU／各51份來源與指紋均有效。沒有修改模型／訓練入口、設定、seed、資料或評估協定，不需為純命令排序重跑GPU；啟動腳本SHA另封存，不冒充新模型程式驗收。預估四次合計約10小時5分，實際可不同。總表v18／26筆／正式完成8筆與原成績保持，尚未啟動訓練，不預填新結果。

仍S4、test封存不匯入／推論／調參／選模。沒有模型／GPU／optimizer執行、原圖審圖、資料／人工框／身份／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方「每組等Codex核對再給下一組」已由使用者最新序列執行授權取代。

### 現在一次啟動四組

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh reports/private/S4_2026-11-01_I001_sequential_plan_v1/run_all.sh
```

請只啟動一次，保持終端機開啟。四組全部完成後回覆「完成」；若中途報錯，停止後貼上錯誤，保留全部目錄。

## I001四組GPU已核對PASS，可開始第一組D／seed20261102｜2026-11-01（目前有效）

使用者已完成四組新版GPU：D20261102約16.20秒、H20261102約14.69秒、H20261103約15.05秒、D20261103約14.37秒，19:07:32～19:08:38依序執行。每組MPS FP32／fallback0、正／空2次合成更新、EMA2／batch2與672 padding／NMS／矩陣／FP32存讀PASS；四組合計8次合成更新、正式圖片更新0。H兩組各6次無更新增強前向，合計12次，兩份增強報告／各38來源SHA核對PASS。

Codex唯讀核對每trial的51份目前／封存／準備來源、四個獨立指紋、680組資料、11套件與Python、官方權重、原effective hyp、資料清單、合成矩陣／EMA、seed_receipt與console_audit最終SHA、roundtrip ZIP CRC。seed／training_opt_seed／torch_initial_seed逐組一致，Python／NumPy初始狀態符合對應seed。程式／設定未修改，四份新版PASS適用，不互借report、不把合成lr0.0001／分數當正式訓練設定／成績。Codex未import torch／載入模型／重跑GPU或訓練。

I001四組51份新版GPU驗收均已核對PASS；使用者依docs/I001_TRAINING_PLAN.md最新命令只開始第一組I001_D_S20261102的獨立60輪。完成或失敗後Codex核對報告／逐輪／seed／來源／最佳EMA與時間，再提供第二組；不重跑GPU、不自動連跑、不用test。

第一組固定D家族mosaic1.0／seed20261102／60輪／640／lr0.005／cls0.3、原資料／anchors／評估與EMA，從同官方權重重新開始，不接D／H或合成checkpoint。新目錄runs/experiments/I001_D_S20261102尚未建立，其餘三個正式run也未建立；禁止預建／覆寫／隱含續跑，失敗保留failed／console與部分輸出，不自動CPU／尺寸／batch退讓。原D約150分鐘只是參考，程式與鐘錶時間分開保存。

六頁總表26筆／正式完成仍8筆、45角色／1654參數／450逐輪／48矩陣列；新增四筆GPU驗收，合成分數空白，不預填正式成績。18,285來源格、公式與既有結果／格式讀回、變更版面／報告路徑核對PASS。保留history／v16與v17中間版，v18為補齊驗收報告路徑後的正式交付版本。完整稽核reports/private/S4_2026-11-01_I001_device_review_v1/REPORT.md。

仍S4、四次正式訓練尚未開始，後續每次完成先核對再提供下一組，不自動連跑。未定最終模型，test封存不匯入／推論／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。以下待GPU與四組合成命令為歷史，請勿重跑已完成驗收。

### 現在只執行第一組正式60輪

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py \
  --trial I001_D_S20261102 \
  --stage baseline \
  --execute \
  --device-report runs/mps/I001_D_S20261102_device_v1/report.json \
  --run-dir runs/experiments/I001_D_S20261102
```

完成或失敗後交Codex核對，再提供第二組；不需再跑合成驗收。

## 目前狀態｜2026-11-01

四次訓練與約10小時預算已獲確認，程式已準備。217項不同CPU測試及四組獨立資料乾跑PASS，尚未載入實際YOLO權重、執行GPU或建立run。現在只執行下面四組合成GPU驗收，不是正式60輪訓練。

## 固定四組與版本

|trial|家族|seed|mosaic|正式獨立目錄|
|---|---|---:|---:|---|
|I001_D_S20261102|D001|20261102|1.0|runs/experiments/I001_D_S20261102|
|I001_H_S20261102|H001|20261102|0.5|runs/experiments/I001_H_S20261102|
|I001_H_S20261103|H001|20261103|0.5|runs/experiments/I001_H_S20261103|
|I001_D_S20261103|D001|20261103|1.0|runs/experiments/I001_D_S20261103|

四組均60輪／640、SGD lr0.005／lrf0.1、cls0.3／有效0.01875、box0.05／obj0.7、train1／val2／workers0、MPS FP32／fallback0，原anchors／停用autoanchor、其餘增強／評估保持。從同官方權重重新開始，不接舊best／last或合成checkpoint。

src/run_mps_repeats.py只接受configs/I001_REPEATS.json固定四組，不提供任意seed、epochs或尺寸覆寫。共用src/run_mps_pilot.py相對H封存只做三處seed參數化：device_check增加預設seed、合成torch.manual_seed使用該值、training_options讀取顯式seed且舊預設仍20261029。整份其餘程式與vendor保持，實際opt除seed與保存路徑／名稱外逐值等於原D／H。vendor原train已使用opt.seed初始化Python／NumPy／Torch，沒有改訓練演算法或額外啟用確定性設定。

每個trial追蹤51份來源（48核心＋I001入口／固定清單／CPU彙總工具），各自指紋包含trial／seed／資料／環境，四份指紋不同，不能互借report。preflight的experiment_plan保留D／H家族ID供既有流程分流；trial欄位與experiment.json保存唯一trial ID，GPU報告同時保存家族／trial／seed，正式報告experiment為trial ID。

共用程式已改，原H訓練48份與H診斷52份PASS維持歷史；舊GPU報告不能當新版51份已實測，H歷史診斷入口應拒絕目前核心。不改舊report、不放寬雜湊、不重跑D／H。

## 1. CPU乾跑（已完成）

預設或省略--execute，只核對檔案與資料，不import torch、不讀模型物件、不建立run。例如：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py --trial I001_D_S20261102 --stage preflight
```

217項包含I001新增16、診斷101、總表20、訓練準備68、增強5、評估7；重查不重複計數。CPU只用假張量／假模型物件存讀與合成增強圖片、既有紀錄，沒有載入正式checkpoint、模型推論、GPU或optimizer更新。實測GPU仍待下一步。

## 2. 現在由使用者執行四組合成GPU驗收

可一次貼上本段。`&&`使任一命令失敗就停止後續命令；這四組都是合成驗收，不會啟動正式訓練。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons && \
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py \
  --trial I001_D_S20261102 --stage device-check --execute \
  --run-dir runs/mps/I001_D_S20261102_device_v1 && \

/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py \
  --trial I001_H_S20261102 --stage device-check --execute \
  --run-dir runs/mps/I001_H_S20261102_device_v1 && \

/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py \
  --trial I001_H_S20261103 --stage device-check --execute \
  --run-dir runs/mps/I001_H_S20261103_device_v1 && \

/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_repeats.py \
  --trial I001_D_S20261103 --stage device-check --execute \
  --run-dir runs/mps/I001_D_S20261103_device_v1
```

每組固定640正／空各1次合成optimizer更新，共2次，正式圖片更新0；合成lr0.0001不是正式lr0.005。驗MPS FP32、有限梯度／參數變動、EMA2、batch2與672 padding驗證、NMS／矩陣／FP32存讀。H兩組另沿用增強四張／九張／單張、正／空共6次eval/no_grad前向，0額外optimizer更新；受控增強probe仍使用既有固定合成seed，不當正式訓練seed。

每組seed_receipt.json與report須保存本trial的seed、實際training_opt_seed、torch.initial_seed，以及Python／NumPy的初始狀態是否符合該seed。入口在使用者路徑實際初始化並驗證，CPU假report不當GPU證據。四組共8次合成更新，H增強共12次無更新前向；不使用正式圖片做更新。

預期每個新run保存report或failed、preflight／51份程式快照、experiment／command／資料清單、seed_receipt、合成檢查／effective hyp、合成roundtrip、console與關閉後console_audit；cache只寫新run。完成或任一失敗後回覆「完成」並提供錯誤，保留全部目錄，勿刪除／覆寫／改參數重跑。

## 3. 核對GPU後，逐次執行正式60輪

Codex先核對四份獨立GPU報告／指紋／seed／MPS與原來源。通過後才提供第一組正式訓練命令；目前不提供正式可執行命令。後續每次完成或失敗先交Codex核對，再提供下一次命令，不自動連跑四次訓練。

每次固定新目錄，禁止預建、覆寫、隱含續訓或符號連結。不自動退回CPU、縮尺寸／batch或換seed。完整核對60輪／33600 train batch、實際opt.seed／hyp／effective／anchors、逐輪有限值／五類／矩陣、原fitness最佳EMA、best／last SHA與存讀、optimizer實際更新數及程式／鐘錶時間，不預填最佳輪或成績。正式執行前檢查可用空間至少為原同家族完整run邏輯大小的兩倍，提供本次輸出與緩衝；這不是對所有磁碟需求的保證。

預估四次正式總計約605.20分鐘／18.56GB邏輯檔案，GPU驗收與備份另計，實際可不同。使用既有Python，不安裝或新建環境。

## 4. 完成配對後CPU彙總

src/summarize_i001_repeats.py只讀六個結果（原D／H seed20261029＋四個新run）。缺組、重複或非有限指標拒絕，不補0、不挑最好seed。主要比較最佳EMA的嚴格mAP，列H−D配對差、家族三次平均／樣本標準差（n−1）／最小最大，五類完整指標／矩陣及時間原值均保留。新增兩對與舊探索結果分開，不宣稱統計顯著或部署泛化。

目前總表v16六頁22筆／正式完成8筆保持不變；新run產生後總表工具會辨識trial／家族／seed並保存JSON／CSV，GPU ID各自獨立、合成分數不列正式成績。結案再更新工作簿、保留history／新版本與讀回／版面驗收，不將I001彙總當第5次訓練。

仍S4，test封存，不匯入labels/test、不推論／調參／選模；原圖／人工框／身份／場景／官方權重／全部舊run／YOLO_CVAT不動，不Git提交或上傳。
