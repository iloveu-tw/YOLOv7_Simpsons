# E001最佳第56輪：val120逐圖診斷操作

## 已完成並核對，請勿重跑下方命令｜2026-10-31（目前有效）

使用者完成合成GPU及完整val120，Codex核對原56輪成績／矩陣完全重現，約22.35秒，optimizer0。D→E CPU比較完成，11個Maggie錯類中8例有同類合格框但原矩陣配給較高IoU其他類框；原分數不修改。完整報告reports/private/S4_2026-10-31_E001_val_diagnostic_review_v1/REPORT.md。兩個run均已存在，下方命令保留歷史，勿重跑／覆寫／續跑。

下一步先討論D001基準的cls單一變更提案，不進test、不建立F001或新增診斷訓練成績。

## 最新狀態：新版GPU已核對，可執行完整val120｜2026-10-31

使用者完成45份新版合成GPU，Codex唯讀核對PASS，約13.25秒。正式val尚未執行；下方「尚未GPU／不提供完整命令」保留為歷史，本節優先。原程式／設定保持，現在只需執行以下一次：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_e001_val.py \
  --stage diagnose \
  --execute \
  --device-report runs/diagnostics/E001_val_device_2026-10-31_v1/report.json \
  --run-dir runs/diagnostics/E001_val_best56_2026-10-31_v1
```

目的：E001最佳56輪EMA在同val120取得完整逐圖紀錄、驗原成績／矩陣。輸出獨立新run，optimizer0，不更新權重，不用test。不要再跑第2步合成驗收、預建目錄或重複命令；出錯保留run／failed與日誌交Codex核對，不自動CPU。內建caffeinate -i隨命令期間避免自動閒置睡眠，不需安裝。

驗收標準依下方第3／4步：120張／244真值／12空、原矩陣逐格相同、整體／五類指標差≤1e-6，否則保存REPRODUCTION_MISMATCH，不改門檻貼分。2張64合成PASS只驗流程，完整640仍需實測。完成或出錯後回覆，Codex先核對，再純CPU比較D001既有紀錄。

2026-10-31。使用者已確認提案，獨立入口／設定／CPU工具及測試已準備。**新版診斷GPU與完整val120尚未執行，均由使用者操作。** 這是既有EMA驗證診斷，optimizer0；原提案docs/E001_VAL_DIAGNOSTIC_PLAN.md保留歷史，以本文件與HANDOFF最新狀態為準。

## 固定來源與目的

固定runs/experiments/E001/weights/best.pt內第56輪EMA（checkpoint epoch=55），SHA-256：

```text
34347908584b7906eb38a11da15fc8c757bb09df8cabae6fbf4931ae31651f74
```

原val120／244真值／12空、640／batch2／workers0、rect=True／pad0.5、MPS FP32／fallback0；AP候選conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45，列預測欄真值。原身份／人工框／場景切分及座標還原保持，test封存。

目的：定位Maggie11錯類（8→Lisa、3→Marge）、全部20真值的候選／實際匹配、47背景誤報與Bart24未匹配／3錯類。保留五類244真值轉移，不預填sample_id／原因／候選總數。重用D001已完成逐圖紀錄，不重跑D001，也不把不同run的prediction_index當成同一個預測。

新src/diagnose_e001_val.py、configs/E001_VAL_DIAGNOSTIC.json及src/compare_d001_e001_val.py，沿用未修改的src/val_diagnostic_records.py。41核心＋4診斷共45份納入新指紋／快照；CPU比較工具參與CSV輸出，因此也追蹤。D001歷史43份依自身指紋／封存快照與已核對59份來源驗證，不要求舊指紋等於新版E001。

沒有訓練、optimizer、增強、新loss計算或權重另存；不修改訓練入口、vendor、舊診斷入口／工具、原資料／框／權重或YOLO_CVAT，不產生可替代人工labels的TXT。

## 1. CPU準備驗收（Codex已通過）

33項CPU測試：E001新增12、共用假框12、歷史診斷保護9。涵蓋真假類配對、最高IoU／信心與實際匹配分離、IoU門檻邊界、空例／空候選、圖片／標註／真值座標變更、來源／舊PASS／覆寫／符號連結拒絕、CSV與D001真實紀錄介面；不載入YOLO／checkpoint或執行GPU。

資料乾跑不import torch、不建模型／run／cache，可自行重查：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_e001_val.py --stage diagnose
```

預期PASS_PREFLIGHT_ONLY、model_loaded=false、epoch_1based56與新diagnostic_fingerprint。乾跑的new_diagnostic_GPU_verified=false是正確狀態，E001訓練41份PASS不能取代本次45份診斷實測。

## 2. 現在由使用者執行：新診斷GPU合成驗收

目的：用固定E001 best EMA在MPS驗原NMS、旁錄、原座標、矩陣加總、CSV與來源保存。只處理2張64×64合成圖（1真值／1空例），正式資料模型推論0張、optimizer0。這不當辨識成績，也不保證完整640資源一定通過。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_e001_val.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/E001_val_device_2026-10-31_v1
```

不需安裝套件或新環境；caffeinate是macOS內建。不要預先建立目錄或重複同命令。若目錄已存在、MPS不可用、NaN／不足或任何錯誤，保留原run與failed.json／日誌交Codex核對，不刪除／覆寫／隱含續跑、不自動CPU／batch／尺寸退讓。

預期新run保存preflight.json、45份code_snapshot、command.json、data／val清單、console.log、per_image.jsonl、validation_metrics.json、CSV及report.json。報告須status=PASS、MPS／FP32／fallback0、optimizer_updates=0、formal_images_evaluated=0、synthetic_images=2／synthetic_input_size=64、source_epoch_1based=56、model_role=EMA、固定權重SHA／新指紋與輸出雜湊。

合成真值只有Bart，Maggie清單與三類候選CSV只有標頭是正常，不預造合成錯類。完成或失敗後回覆「完成」或貼上錯誤；Codex先核對report／console及輸出後才提供完整val120命令。現在只執行本步，不重跑訓練GPU驗收。

## 3. 新報告核對後，再由使用者執行一次完整val120

預計另存runs/diagnostics/E001_val_best56_2026-10-31_v1，目前不建立目錄或提供啟動命令。入口要求相同45份指紋、固定來源／資料／權重／Python／套件；任一受追蹤版本變更須重新判斷與驗收，不竄改舊PASS或放寬雜湊。

須120唯一sample_id／244真值／12空、各類85／39／66／34／20；逐圖矩陣加總等於原驗證並逐格重現E001第56輪原矩陣。整體與五類P／R／AP50／AP50:95差≤1e-6。不符保存REPRODUCTION_MISMATCH與完整輸出、結束碼2，不調門檻／座標／資料貼分。

預期重現矩陣177正確／15錯類／52未匹配／47背景誤報；Maggie20真值11錯類／6未匹配，Bart24未匹配／3錯類。原AP數字僅用於重現，不當新訓練實驗；候選總數與錯類sample_id待實測。

輸出per_image.jsonl、truth_matches.csv、predictions.csv、bart_truth_errors.csv、maggie_truth_cases.csv、maggie_wrong_class.csv、maggie_candidates_by_class.csv、background_false_positives.csv與指標／報告／日誌。真值CSV另列矩陣實際預測類別／信心；Maggie三類候選表為20×3＝60列，實際矩陣匹配與最高IoU／信心分開。

新cache／清單只寫新run，JSONL即時flush。output_sha256保存13份固定輸出／來源檔雜湊；console.log仍會續寫，完成後由結案稽核保存其最終SHA。不計新loss，未計loss不能當0或改善。

## 4. Codex唯讀核對與D→E CPU比較

重現通過後才執行src/compare_d001_e001_val.py，預設乾跑、不import torch／建模型。--write只准新reports/private子目錄，拒絕覆寫／符號連結／外部寫入；不寫回原run。

圖片／標註／真值座標先核對，再依sample_id＋label_row＋class_id配對244真值，保留完整正確／錯類／未匹配轉移、雙方實際匹配類別／信心／IoU與場景群組。背景按120×5＝600組圖片／類別比較數量，不能把淨增17當17個新框或硬配跨run預測索引。

預期另存truth_transitions.csv、background_by_image_class.csv、maggie_candidates_by_class.csv（D／E各20×3，合計120列）、summary.json，再保存完整分析／audit。三類候選包括Marge1／Lisa3／Maggie4，分列最佳IoU、其信心、最高信心與其IoU、足夠重疊候選信心，以及實際矩陣匹配。

以上是post-NMS／conf0.001候選線索，不是AP配對／Recall或確定原因；沒有NMS前／更低信心輸出，不宣稱模型完全沒看到角色。AP與矩陣操作門檻不同，不能混算Recall；原座標還原／取整限制保持。必要案例目視另列範圍與固定角色圖片統計，不修改人工身份／框或場景切分。

六頁訓練總表維持16筆／正式完成5筆及E001最佳56輪原成績，不新增診斷當訓練或預填結果。保留D001整體候選、B001弱類參考，仍S4。完成分析後再討論下一項單一超參數，現在沒有F001、加輪／續訓或test評估。
