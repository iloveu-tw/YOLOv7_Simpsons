# D001最佳第56輪：val120逐圖診斷操作

## 已完成，請勿重跑舊命令｜2026-10-31（目前有效）

使用者已完成新版合成GPU與完整val120，Codex核對原第56輪成績／矩陣完全重現、逐圖及B→D比較PASS。完整診斷約23.19秒，optimizer0；報告reports/private/S4_2026-10-31_D001_val_diagnostic_review_v1/REPORT.md。原run不修改，下方命令僅留存歷史，兩個目錄都已存在，勿再次啟動。

下一步討論關鍵案例與單一超參數提案，不使用test，不新增診斷訓練成績。

## 最新狀態：GPU已核對，可執行完整val120｜2026-10-31

新版43份GPU合成驗收已由使用者完成，Codex唯讀核對PASS，約13.98秒。正式val尚未執行。舊段落的「尚未GPU」與「不提供完整命令」保留為歷史，本節優先。

目的：固定D001最佳56輪EMA在同val120取得逐圖紀錄，無optimizer或權重更新。輸出獨立新run，完成後交Codex核對重現及CPU比較。現在只需執行以下一次：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_d001_val.py \
  --stage diagnose \
  --execute \
  --device-report runs/diagnostics/D001_val_device_2026-10-31_v1/report.json \
  --run-dir runs/diagnostics/D001_val_best56_2026-10-31_v1
```

不要再跑第2步GPU驗收、預建或重複使用目錄。caffeinate為macOS內建；此命令在診斷執行期間避免自動閒置睡眠。若目錄存在或出錯，保留原成果交Codex核對。驗收標準與輸出依下方第3／4步：120張／244真值、原矩陣逐格相同、整體與五類指標差≤1e-6；失敗保留REPRODUCTION_MISMATCH，不改門檻貼分。合成PASS不保證640完整診斷一定成功。

2026-10-31。使用者已確認規劃，獨立入口與CPU測試已準備。**新診斷GPU驗收與完整val推論尚未執行，均由使用者操作。** 這是既有best EMA的驗證診斷，optimizer更新0，不是E001或重新訓練。原規劃docs/D001_VAL_DIAGNOSTIC_PLAN.md保留為歷史，最新狀態以本文件及HANDOFF為準。

## 固定來源與目的

使用runs/experiments/D001/weights/best.pt內第56輪EMA，checkpoint epoch=55，SHA-256：

```text
76e3eb8f84a98ea18bad762559e345434ce5d3694e29c4475fe9b18f0b4d9b15
```

固定同val120／244真值／12空、640／batch2／workers0、rect=True／pad0.5、MPS FP32／fallback0。AP候選conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／匹配IoU0.45，列預測欄真值。

找出Bart27未匹配＋1錯類的位置，檢查Maggie全部20真值、候選信心／重疊及誤報，並保留五類完整輸出。重用B001已完成逐圖紀錄比較244真值轉移，不重跑B001，不把不同run的prediction_index當同一個預測。

新程式src/diagnose_d001_val.py、configs/D001_VAL_DIAGNOSTIC.json，沿用未修改的src/val_diagnostic_records.py；新CPU工具src/compare_b001_d001_val.py產生Maggie候選線索並可於完整診斷後比較B→D。核心39份＋診斷4份共43份納入診斷指紋；CPU工具參與輸出，因此也納入版本核對。來源B001按自身已核對稽核與封存快照驗證，不要求舊指紋等於新版D001。

訓練入口、vendor、B001入口／設定、原hyp、人工框、身份／場景切分與舊run均不改。不融合模型、不計新loss、不回傳梯度、不更新／另存權重、不做增強；test不匯入／推論／調參／選模。原座標還原流程保持，候選線索不是原因或官方AP配對。

## 1. 不啟動模型的乾跑（Codex已通過，可自行重查）

目的：核對原D001結案報告、best／最佳指標雜湊、完整核心與B001已核對的逐圖來源。無--execute，不import torch／建模型／建立run或cache。CPU測試使用假框與固定假輸出，不載入YOLO或checkpoint。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_d001_val.py --stage diagnose
```

預期PASS_PREFLIGHT_ONLY、model_loaded=false、epoch_1based=56、val120／244與新diagnostic_fingerprint。乾跑的new_diagnostic_GPU_verified=false表示未在此步驗證GPU，不能拿歷史39份訓練PASS代替43份新診斷實測。

## 2. 現在由使用者執行：新診斷GPU合成驗收

目的：D001固定best EMA在MPS上執行2張64×64合成圖（1真值／1空例），驗收原NMS、旁錄、座標、矩陣加總、CSV與新來源雜湊保存。正式圖片模型推論0張、optimizer0。這只驗新紀錄流程，不當D001辨識成績或640完整資源保證。

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_d001_val.py --stage device-check --execute --run-dir runs/diagnostics/D001_val_device_2026-10-31_v1
```

不要預先建立結果目錄或重複執行同一命令。只使用既有Python，無需安裝套件或建立環境。若目錄已存在、MPS不可用或任何錯誤，保留原run與failed.json／日誌交Codex核對，不刪除／覆寫／續跑，不自動改CPU。

預期新目錄有preflight.json、43份code_snapshot、command.json、data.yaml／val清單、console.log、per_image.jsonl、validation_metrics.json、各CSV及report.json；合成資料沒有Maggie真值時，Maggie CSV只有標頭是正常情況。新報告需status=PASS、MPS／FP32／fallback0、optimizer_updates=0、formal_images_evaluated=0、synthetic_images=2、synthetic_input_size=64、source_epoch_1based=56、model_role=EMA及固定checkpoint SHA，並有diagnostic_fingerprint及輸出檔SHA-256。

**執行完或出錯後回覆「完成」或貼上錯誤。Codex先核對新report.json與console.log，再提供完整val120命令。現在只執行本步，不重跑訓練用GPU驗收。**

## 3. 新合成報告核對後，再執行一次val120

完整推論預計另存runs/diagnostics/D001_val_best56_2026-10-31_v1，現在不建立或提供啟動命令。入口要求相同43份診斷指紋及來源資料／權重／環境；任何受追蹤內容改變就須新驗收，不放寬檢查或竄改歷史PASS。

新cache與清單只寫本次新run，逐圖JSONL即時flush。完成須120唯一sample_id、244真值，五類85／39／66／34／20；逐圖矩陣加總等於原驗證矩陣，並逐格重現D001最佳56輪。整體與五類P／R／AP50／AP50:95絕對誤差≤1e-6。若不同保存REPRODUCTION_MISMATCH與完整輸出、結束碼2，不調門檻貼分、不覆寫原成績。

預期重現後Bart27未匹配＋1錯類共28列、Maggie全部20列、背景誤報30列；候選預測總數不預填。保留per_image.jsonl、truth_matches.csv、predictions.csv、bart_truth_errors.csv、maggie_truth_cases.csv、maggie_candidate_overlap.csv、background_false_positives.csv、validation_metrics.json與report／日誌。output_sha256記錄JSONL、CSV、指標及固定來源檔，console.log因後續還會寫入，另由結案稽核保存最終雜湊。

不計新驗證loss，不能把未計算loss當0或改善。CSV不是新的人工標註，不生成可直接匯入的YOLO TXT，不改框／身份／切分或刪除801／180。

## 4. Codex唯讀分析與B→D CPU比較

先核對重現與輸出雜湊，才用src/compare_b001_d001_val.py讀既有B／D紀錄比較；此工具不import torch或載入模型，預設乾跑，--write只允許新的reports/private子目錄，不寫回原run。完整診斷成功後再由Codex操作，不需額外推論。

以sample_id＋label_row＋class_id配對，先確認相同標註／圖片版本；背景誤報按圖片／類別比較數量，不硬配不同run的預測索引。輸出truth_transitions.csv、background_by_image_class.csv、maggie_candidate_overlap.csv及summary.json，保留來源SHA與既定場景組。後續分析另保存REPORT.md／audit與必要圖片檢視統計。

Maggie候選表的最大同類IoU、最高信心候選及IoU≥0.5／0.75個數都只是post-NMS線索，不是官方AP配對／Recall或原因結論。AP操作點與矩陣門檻不同，不混算；低於conf0.001或NMS前已抑制者未保存，不據此宣稱模型完全沒看到角色。原座標取整比例限制保留，不順便修正評估。

診斷結果不新增成訓練實驗分數，六頁總表維持D001最佳56輪原始成績。完成分析後才討論下一項單一超參數；現在不建立E001、加輪或最終test。
