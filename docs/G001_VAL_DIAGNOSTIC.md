# G001最佳60輪：val120逐圖診斷操作

## G001三組val診斷已完成：低誤報與弱類代價分開｜2026-11-01（目前有效）

使用者完成G001最佳60輪EMA逐圖診斷，09:36:42～09:37:06、程式／鐘錶約24.18秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標差0、原矩陣逐格相同；49來源／15輸出與既有保護來源PASS。Codex純CPU NumPy獨立核對D／F／G共360張配對、732真值標註列，未import torch／模型或新增審圖。

背景FP30／28／17，G主要減少Homer／Marge／Lisa，108張有真值圖片30／26／16，12空標註圖0／2／1；G仍有1643 Homer FP，不能說空背景全面優於D。Bart4錯類：2299／2326原D與F未匹配轉錯，617延續D錯類、1367原D與F正確轉錯。801／180同群組22 Bart在G全未匹配（D22、F21），其中17無IoU>0.45同類post-NMS候選、5有重疊但信心未過0.25，不是只降信心門檻就能全部救回，也不是原始網路無預測的證明。

Maggie相對F少1正確：1889第3列F正確→G Lisa錯類，同類重疊最高信心0.2171未過0.25；661錯類→未匹配不當救回。G共7錯類有6無合格同類候選，108第2列Marge例外：同類conf0.8079／IoU0.6215，但原矩陣配較高IoU0.7893的Homer（conf0.3630），剩餘Marge算背景FP；不改配對／原分數。完整244三組真值／600背景／495重點候選與180 Maggie子集保存reports/private/S4_2026-11-01_G001_val_diagnostic_review_v1/REPORT.md。

下一步先討論以D001為主要對照、轉向資料增強的單一超參數提案；數值與具體方案尚待確認，不再直接細切cls、加輪／續訓或用test。若優先確認近似mAP差距的穩定性，可另提多seed方案，不與新參數同時變更。

D001整體候選／F001較佳Maggie參考／G001固定門檻低誤報參考保持；仍S4、test封存，AP與矩陣門檻不混算、不預設因果。六頁v13總表20筆／正式完成7筆與原成績保持，診斷不新增訓練列。沒有模型／GPU重跑、權重更新、新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行／未重現為歷史，請勿重跑已完成命令。

## G001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/G001_val_device_2026-11-01_v1，09:34:40～09:34:55，程式／鐘錶約14.51秒。固定G001最佳60輪EMA、MPS FP32／fallback0、2張64×64合成圖／1 Bart真值／1空例、正式圖片0、optimizer0。缺席類別None保留，合成分數不當辨識成績。

Codex唯讀核對49份目前／封存來源、11套件與Python、680組train／val來源、D／F自身封存比較來源、15份固定輸出雜湊、全部CSV讀回與逐圖矩陣加總、原最佳權重SHA，既有保護來源保持。未import torch／模型或重跑GPU；程式／設定未改，新49份指紋適用，64合成PASS不保證完整640必然成功。

G001新版49份診斷合成GPU已核對PASS；由使用者依docs/G001_VAL_DIAGNOSTIC.md最新完整命令執行一次val120，完成／失敗後Codex先核對重現，再純CPU比較D／F既有輸出。不重跑合成／訓練／D／F模型，不用test。

新完整run預計runs/diagnostics/G001_val_best60_2026-11-01_v1，目前未建立。需120唯一ID／244真值／12空，原最佳60輪矩陣逐格相同、整體／五類P／R／AP差≤1e-6，不符保存REPRODUCTION_MISMATCH停止比較結論。optimizer0，不更新／另存模型權重；不預建／覆寫／隱含續跑，失敗保存，不自動CPU／尺寸／batch退讓。

重現後才純CPU輸出244列三組真值、600列背景、495列重點候選／180列Maggie子集，分開最高信心／IoU／合格候選／實際匹配，不跨run硬配索引、不混算AP Recall或當因果。D／F既有輸出不重跑。六頁v13總表20筆／正式完成7筆與原成績保持，診斷不新增訓練列；仍S4、test封存、未定H001或最終模型。沒有新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整核對reports/private/S4_2026-11-01_G001_val_device_review_v1/REPORT.md；以下待GPU為歷史。

### 現在執行一次完整val120

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_g001_val.py \
  --stage diagnose \
  --execute \
  --device-report runs/diagnostics/G001_val_device_2026-11-01_v1/report.json \
  --run-dir runs/diagnostics/G001_val_best60_2026-11-01_v1
```

不用再跑合成驗收；完成或失敗後回覆，交Codex核對。

## 目前狀態｜2026-11-01

使用者已確認具體提案。新增獨立入口src/diagnose_g001_val.py、configs/G001_VAL_DIAGNOSTIC.json、三組CPU比較src/compare_dfg_val.py及測試，沿用未改旁錄src/val_diagnostic_records.py。**現在只由使用者執行第2步新版合成GPU驗收；Codex核對通過後才提供一次完整val120命令。** 不重跑訓練或D／F模型。

## 固定來源與版本

G001的runs/experiments/G001/weights/best.pt內EMA，第60輪（checkpoint epoch59），固定SHA-256：

```text
b7c7e50cec2fb8fd89fc73f79fa1de5f0b9ef43fe84298b1bae61103f4f7d87c
```

原val120／244真值／12空TXT、五類85／39／66／34／20；640／batch2／workers0、rect=True／pad0.5、不增強、MPS FP32／fallback0。AP候選conf0.001、NMS IoU0.6、v5_metric=False；矩陣conf0.25／匹配IoU0.45、列預測／欄真值，原座標還原／取整保持。optimizer0、不計新訓練loss、不更新或另存模型權重，不用test。

45核心＋4診斷來源共49份納入新指紋／快照，CPU比較工具也參與CSV輸出。G訓練45份與F診斷47份PASS不能代替新49份驗收；任一受追蹤來源、資料、權重、套件／Python變更都須重新判斷驗收，不改舊報告或放寬雜湊。D／F舊入口保持原保護，不拿它們重跑目前核心。

D001最佳56輪與F001最佳46輪的已完成逐圖輸出，各依自身preflight／指紋／來源快照、結案audit與權重／報告雜湊核對，再確認同資料、vendor驗證程式、共用旁錄與Python／套件。舊指紋不需要等於新版G；只重用保存的紀錄。

## 1. CPU與資料乾跑

本次測試日誌、資料乾跑／49份來源及稽核保存於reports/private/S4_2026-11-01_G001_val_diagnostic_preparation_v1/。CPU測試只用假張量／假紀錄與唯讀來源，不載入YOLO或checkpoint，不執行GPU。資料乾跑另以獨立程序確認未import torch／建模型／建立run。

如需自行重查，以下僅乾跑：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_g001_val.py --stage diagnose
```

應為PASS_PREFLIGHT_ONLY、model_loaded=false、epoch_1based60。new_diagnostic_GPU_verified=false代表乾跑本身沒有證明新GPU通過。

未量測None回歸保護已保留：合成缺席類別的四項指標保留None，不填0；有真值類別及完整val五類都須有限數值，NaN／Inf／缺值拒絕。

## 2. 現在由使用者執行：新版合成GPU驗收

目的：固定G001最佳60輪EMA，在MPS驗原NMS、逐圖旁錄、原座標、矩陣加總、CSV與來源保存。僅2張64×64合成圖（1 Bart真值／1空例），正式圖片推論0、optimizer0。合成分數不當辨識成績，也不保證完整640資源必然成功。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_g001_val.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/G001_val_device_2026-11-01_v1
```

沿用既有Python／套件，不安裝、不建虛擬環境；caffeinate為macOS內建。不要預建目錄或重複指令。路徑已存在或任何錯誤時，保留run／failed／console交Codex，不刪除、覆寫、隱含續跑或自動CPU／縮尺寸／改batch。

預期該新run保存preflight、49份code_snapshot、command、data／val清單、console、per_image.jsonl、validation_metrics、CSV與report或failed。report須PASS、MPS／FP32／fallback0、source_epoch_1based60、EMA、固定權重SHA／新指紋、synthetic_images2／synthetic_input_size64、formal_images_evaluated0／optimizer_updates0，輸出雜湊正確且逐圖矩陣加總相同。

合成Bart重點候選表1列，實際預測框數待輸出；Maggie／Marge相關CSV只有標頭可正常。缺席類別None合法，不能將缺值改成0或當正式辨識分數。完成或出錯後回覆「完成」或貼錯誤，由Codex核對後才進第3步。

## 3. 新報告通過後，再執行一次完整val120

預計另存runs/diagnostics/G001_val_best60_2026-11-01_v1，目前不建立run或提供啟動命令。入口要求同49份指紋，新G訓練45份／舊D或F診斷報告不能代替。

完整驗收：120唯一sample_id、244真值／12空、五類85／39／66／34／20；原最佳60輪矩陣逐格相同、逐圖加總相等，整體與五類P／R／AP50／AP50:95絕對差≤1e-6。原摘要183正確／7錯類／54未匹配／17背景FP、Bart37／4／25、Maggie12／1／7僅作重現目標，不預填候選數、案例ID或原因。不符保存REPRODUCTION_MISMATCH與完整輸出、結束碼2；先查來源／協定，不改原資料、conf／IoU、座標流程或分數湊合，不自動CPU／batch／尺寸退讓。

新run保存15份固定輸出／來源雜湊，包含per_image、truth_matches、predictions、validation_metrics、Bart／Marge錯誤、全部Maggie真值／錯類／三類候選、重點候選、背景FP、preflight、command、data與val清單；console完成後另存最終雜湊。JSONL逐圖flush，新cache／清單只寫新run。CSV是診斷紀錄，不是人工labels。

## 4. Codex純CPU三組比較與結論

完整重現後，重用D／F原始輸出，核對同120張／標註與真值鍵，產出：

- truth_states_DFG.csv：244列，三組真值狀態／實際配對及D→G、F→G轉移，保留原場景群組。
- background_by_image_class.csv：600列，D／F／G背景計數、G−D與G−F，區分12空標註圖片與有真值圖片。不把淨差當可逐一配對的新增／刪除預測。
- focus_candidates_by_class.csv：三組共495列（每組Bart66＋Marge39＋Maggie60）；Maggie子集180列。最高IoU／信心、符合門檻候選與原矩陣配對分開。
- summary與分析報告：三組整體／各類轉移、Bart4錯類、Maggie流失與背景變化，包含改善與退步，不只挑少數案例。801／180同場景22個Bart真值不當獨立樣本。

AP操作點與固定矩陣門檻不同，不混算Recall、不另搜新門檻；post-NMS候選線索不是AP匹配或因果。不同run預測索引只作各自追溯。不新增推論或訓練來完成CPU比較。

診斷結論後才討論下一項單一超參數或另提多seed穩定性驗證；目前不指定H001數值、直接加輪／續訓或進test。六頁v13總表20筆／正式完成7筆及原成績保持，不新增診斷訓練列。仍S4，D／F候選與G低誤報參考保持。沒有新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。
