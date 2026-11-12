# F001最佳第46輪：val120逐圖診斷操作

## F001 val120診斷已完成：確認信心取捨與案例交換｜2026-11-01（目前有效）

使用者完成F001最佳46輪EMA逐圖診斷，05:47:10～05:47:34、程式／鐘錶約24.15秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標最大差0、原矩陣逐格相同；47來源／15輸出雜湊與既有保護來源PASS，Codex NumPy獨立核對D／F共240張配對、488真值標註列，未import torch／模型或新增審圖。

Bart正確38→37：180救1框、944／872各失1框、617錯類→未匹配；後三者同類重疊候選信心未過0.25。801／180同SG_0180，兩張逐標註核對共22個Bart真值，F仍21/22未匹配（D22/22），不是獨立場景證據；歷史24分母不沿用。Marge固定矩陣31正確未變，1116救1／1253失1，不能把AP報表Recall下降直接當固定門檻多漏抓。

Maggie正確仍13：1705／1253兩個原正確流失、1889／1963兩個原漏抓救回；661新增Marge錯類，合格同類候選0。Lisa→Maggie仍2但由D的1963／1356換成F的884／142，前者分別轉正確／未匹配，後者原本也是其他錯類。F全部5錯類沒有conf>0.25且IoU>0.45同類post-NMS候選，不照搬E001合格框配對競爭的解釋。背景FP30→28，各圖片類別格增加18／減少20，不能硬配跨run預測。

保留D001整體候選與F001高Precision／Maggie候選，嚴格mAP64.83%／64.74%近乎持平，單seed不足以斷言穩定勝負。AP操作點與固定矩陣門檻分開，不因案例信心而直接搜門檻。完整報告reports/private/S4_2026-11-01_F001_val_diagnostic_review_v1/REPORT.md。

先討論下一項單一超參數提案：可評估D001 cls0.3與F001 cls0.45之間的分類權重，數值與方案尚待確認；保留D／F候選，不直接實作G001、加輪／續訓、改門檻或用test。

六頁v10總表18筆／正式完成6筆與原成績保持，診斷不新增訓練列。仍S4、test封存；不重跑本文件下方已完成的診斷命令，v1失敗／v2成功及正式val完整保留。沒有GPU重跑／權重更新、新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行／未重現為歷史。

## F001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/F001_val_device_2026-11-01_v2，05:39:20～05:39:34，程式／鐘錶約14.32秒。固定最佳46輪EMA、MPS／FP32／fallback0、2張64×64合成圖／1 Bart真值／1空例、正式圖片0、optimizer0。缺席四類保持null、有真值類別0為合法值；不將合成分數當辨識成績。v1失敗run保留，不覆寫或補PASS。

Codex唯讀核對47份當前／封存來源、11套件與Python、680組train／val來源、15份固定輸出雜湊、全部CSV逐值讀回、逐圖矩陣加總與固定最佳權重SHA通過，原受保護來源保持；未import torch／模型或重跑GPU。程式／設定未再改動，新指紋適用；64合成PASS不代表完整640必然成功。

F001診斷v2合成GPU已核對PASS；由使用者依docs/F001_VAL_DIAGNOSTIC.md最新完整命令執行一次val120，完成／失敗後Codex先驗重現，再純CPU比較D001既有輸出。不重跑合成或訓練、不用test。

預計新run：runs/diagnostics/F001_val_best46_2026-11-01_v1，目前未建立。完整須120唯一ID／244真值／12空、原最佳46輪矩陣逐格相同、整體與五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH並停止比較結論。optimizer0，不計新loss或改權重，不自動CPU／尺寸／batch退讓，禁止預建／覆寫／隱含續跑。

保留Bart／Marge同類與Maggie三類候選（合計165列）、全部244真值與背景。重現通過後才比較D→F轉移／候選／群組，不跨run硬配預測索引、不混算AP與固定矩陣Recall、不把候選當因果。六頁v10總表18筆／正式完成6筆與原成績保持，診斷不新增訓練列；仍S4、D／F候選保持、test封存。沒有新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整稽核reports/private/S4_2026-11-01_F001_val_device_review_v2/REPORT.md；以下v2待驗收／v1命令為歷史。

### 現在執行一次完整val120

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_f001_val.py \
  --stage diagnose \
  --execute \
  --device-report runs/diagnostics/F001_val_device_2026-11-01_v2/report.json \
  --run-dir runs/diagnostics/F001_val_best46_2026-11-01_v1
```

不需再跑合成驗收，執行完成或失敗後交Codex核對。

## F001合成空類指標已修正，請執行v2新驗收｜2026-11-01（目前有效）

v1合成推論後在Codex新增的指標檢查中失敗：未出現真值的Homer／Marge／Lisa／Maggie正確回傳null（未量測），程式卻直接math.isfinite(None)，導致TypeError。Bart1真值的四項0是合法有限值，合成辨識分數不當正式成績；Matplotlib字型快取與meshgrid警告不是本次中止原因。v1沒有PASS報告，不能當完整新版驗收完成。

只修src/diagnose_f001_val.py的指標檢查，新增check_validation_metrics：合成缺席類別必須保留None；有真值類別與完整val五類仍須有限值，NaN／Inf／缺值拒絕，不填0或跳過正式檢查。新增3項回歸測試包含本次真實失敗JSON，全部52項CPU測試PASS（F19／共用12／D與E歷史21），不載入YOLO／checkpoint或GPU。資料乾跑不import torch／建模型／run，47份新指紋／快照已保存，訓練43份及舊診斷來源保持。

使用者依docs/F001_VAL_DIAGNOSTIC.md最新v2命令重新執行合成GPU驗收，保留v1失敗run、不覆寫續跑。Codex核對新版47份指紋PASS後才提供完整val120命令。

新版run：runs/diagnostics/F001_val_device_2026-11-01_v2，目前未建立；2張64×64合成圖、正式圖片0、optimizer0，固定F001最佳46輪EMA與原SHA。v1的failed.json、console、原始逐圖輸出與47份快照完整保留並核對雜湊；不刪除、覆寫、竄改或補寫PASS。此次受追蹤入口已改，v1指紋不可沿用，v2尚未GPU實測。失敗不自動CPU／尺寸／batch退讓。

完整val120仍未執行，驗收協定不變：原最佳46輪矩陣逐格相同、整體／五類指標差≤1e-6。六頁v10總表18筆／正式完成6筆與成績保持，不將診斷失敗新增成訓練成績列。test封存、仍S4。未新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整修正稽核reports/private/S4_2026-11-01_F001_val_diagnostic_fix_v2/audit.json；以下v1命令只供歷史追溯，勿再執行。

### 現在可執行的完整命令

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_f001_val.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/F001_val_device_2026-11-01_v2
```

預期report.json為PASS、MPS／FP32／fallback0、EMA第46輪、合成2張／64、正式圖片0／optimizer0，新指紋與輸出雜湊正確。完成或失敗後交Codex核對，不預建目錄、不重跑下方v1。

## 目前狀態｜2026-11-01

使用者已確認提案。獨立入口／設定／D→F CPU比較工具已準備，CPU測試與資料乾跑紀錄見reports/private/S4_2026-11-01_F001_val_diagnostic_preparation_v1/。**現在只由使用者執行第2步新版GPU合成驗收；Codex核對後才提供完整val120命令。** 不重跑訓練或D001診斷。

## 固定方案與版本

固定runs/experiments/F001/weights/best.pt內EMA，第46輪（checkpoint epoch45），SHA-256：

```text
30d3c38f4154fefbefec38bf738f55bd24c32e6830a731f0391e8404532e91d9
```

原val120／244框／12空TXT、640／batch2／workers0、rect=True／pad0.5、不增強、MPS FP32／fallback0。AP候選conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45，列預測／欄真值。optimizer0、不計新訓練loss、不更新或另存權重。test封存。

新增src/diagnose_f001_val.py、configs/F001_VAL_DIAGNOSTIC.json、src/compare_d001_f001_val.py，沿用未改的src/val_diagnostic_records.py；43核心＋4診斷共47份納入新指紋／快照，CPU比較工具也參與CSV輸出。舊F001訓練43份PASS不是新版47份診斷已實測；任何來源／設定／權重／環境變更須重新判斷驗收，不竄改舊報告或放寬雜湊。

D001最佳56輪的已完成輸出按自身preflight／封存快照／稽核來源唯讀驗證，再作CPU比較；不要求其歷史指紋等於新版F001，不重跑D／E舊入口。原訓練入口、vendor、共用旁錄、人工框、身份、場景分組、1194／2393同集合與原run／權重保持。

## 1. CPU與資料乾跑

Codex以假框與紀錄測試候選門檻、最高IoU／信心與矩陣實際配對分離、空例／空候選、D→F轉移、來源變更／舊PASS／覆寫／符號連結拒絕，並核對既有旁錄及D／E歷史保護。不載入YOLO或checkpoint、不執行GPU。資料乾跑另以獨立程序確認未import torch、未建立run／cache。

如需自行重查，以下僅乾跑：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_f001_val.py --stage diagnose
```

應顯示PASS_PREFLIGHT_ONLY、model_loaded=false、epoch_1based46。new_diagnostic_GPU_verified=false表示乾跑沒有證明新版GPU已通過。

## 2. 現在由使用者執行：新版GPU合成驗收

目的：固定F001最佳EMA，在MPS驗收原NMS／旁錄／座標／矩陣加總／CSV與來源保存。流程僅2張64×64合成圖（1個Bart真值／1空例），正式圖片推論0、optimizer0。合成分數不當辨識成績，也不保證完整640資源一定通過。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_f001_val.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/F001_val_device_2026-11-01_v1
```

使用既有Python與套件，不安裝；caffeinate為macOS內建。不要預建目錄或重複命令。若路徑已存在或發生MPS／其他錯誤，保留原run及failed.json／console交Codex核對，不刪除／覆寫／續跑，不自動CPU／縮尺寸／改batch。

輸出該新run，保存preflight、47份code_snapshot、command、data／val清單、console、per_image.jsonl、validation_metrics、CSV及report或failed。預期report status=PASS、device=mps、precision=FP32、fallback_env=0、optimizer_updates=0、formal_images_evaluated=0、synthetic_images=2、synthetic_input_size=64、source_epoch_1based=46、model_role=EMA；固定權重SHA／診斷指紋／輸出雜湊正確，逐圖矩陣加總一致。

合成Bart會有focus候選表1列（候選數依實際輸出），Maggie／Marge相關CSV只有標頭可正常；不預造錯類或辨識結果。完成或出錯後回覆「完成」或貼錯誤，Codex核對後才提供第3步完整命令。

## 3. 新GPU報告通過後，再執行一次完整val120

預計另存runs/diagnostics/F001_val_best46_2026-11-01_v1，目前不建立或提供啟動命令。入口會要求新版合成報告的同47份指紋；F001訓練報告或D／E歷史診斷報告均不能代替。

完整驗收：120唯一sample_id／244真值／12空，五類85／39／66／34／20；逐圖矩陣加總與原最佳46輪矩陣逐格相同，整體與五類P／R／AP50／AP50:95差≤1e-6。參考正確184／錯類5／未匹配55／背景FP28，不預填sample_id、候選數或原因。不符保存REPRODUCTION_MISMATCH、完整輸出與結束碼2，先查來源／流程，不改門檻、原座標還原／取整方式、原資料或原成績來貼合。

15份固定輸出／來源雜湊包括per_image、truth_matches、predictions、validation_metrics、Bart錯誤、Marge錯誤、全部Maggie真值／錯類／三類候選、focus候選、背景FP、preflight、command、data與val清單。console仍會續寫，結束後由結案稽核保存其最終SHA。旁錄JSONL逐圖flush，新cache／清單只寫新run，CSV不是新的人工labels。

focus_candidates_by_class.csv為Bart66列＋Marge39列＋Maggie20×3列＝165列，全部Maggie另存60列。最高IoU與其信心、最高信心與其IoU、同類conf>0.25且IoU>0.45候選數、實際矩陣匹配分列；候選為post-NMS線索，不等於原網路沒有預測或AP匹配。

## 4. Codex分析後，再討論下一次訓練

完整重現後，Codex純CPU比較D→F全部244真值轉移、120×5背景計數、兩組合計330列focus候選（Maggie子集120列）與原場景分組。以sample_id＋label_row＋class_id配對真值，不跨run硬配prediction_index；雙向保留改善／退步，優先Bart／Marge漏抓、Maggie與Lisa／Marge競爭，也列Homer／Lisa變化。

AP報表P／R來自各run共同F1操作點，與固定矩陣門檻不同；本次不另搜門檻，不用矩陣比值冒充AP Recall，不把候選當因果。診斷結論交付後才討論下一項單一超參數或另提重複seed驗證，不自動建立G001、加輪／續訓或進test。

六頁v10總表18筆／正式完成6筆保持，不新增診斷訓練列或覆寫原成績。仍S4、保留D001整體候選及F001高Precision／Maggie候選，未定最終模型。沒有新增審圖、標註／資料／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。
