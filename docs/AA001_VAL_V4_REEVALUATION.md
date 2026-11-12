# AA001三seed既有最佳EMA重評val v4｜2026-11-12

## AA001三seed val v4重評完成、報告與三類表格更新｜2026-11-12

三組皆完整val120／246框／12空，原EMA58／60／50輪、train v5，MPS FP32／fallback0、零optimizer；固定權重重評非新訓練。來源／輸出SHA與全部逐圖、矩陣核對PASS。嚴格AP67.54%／66.46%／63.29%，平均65.76%（舊v3平均66.57%，−0.81點）；Bart平均Recall61.62%、Maggie68.33%。第一seed為AA家族本次較高分，不等於最終定稿。程式43.058秒、鐘錶43.058秒並列。完整報告reports/private/S4_2026-11-12_AA001_val_v4_review_v1/REPORT.md、summary.json與source_audit.json。無新增審圖、未操作test或新GPU。

使用者已同意後續統一val v4，依標註正確性而非挑高分版本；其他候選須同v4重評，不能跨v3／v4排名。原總表7頁110筆（正式訓練50筆不變，新增3重評）、角色表6頁53筆，角色歷史265筆，registry JSON／CSV與review_notes同步；history與兩Excel 2026-11-12_v1保留。110778舊格核對與192新增成績格、版面／公式錯誤掃描通過，未新增逐輪訓練列。統計與詳細驗收同目錄workbook_readback_audit.json、layout_audit.json。

下一步保留AA三seed新版基準，另提下一輪單一參數調整；尚未批准新數值或開始新訓練／test。LATEST_VAL_V4_REEVALUATION.json與LATEST_TRAINING_RECORDS.json已更新。

## AA001三seed val v4新GPU驗收核對PASS，可由使用者依序重評｜2026-11-12

使用者完成device-check，Codex純CPU核對preflight／當前指紋、所有封存程式、三權重／seed／EMA58／60／50輪、報告／console與每組輸出SHA、合成2圖1框／缺席None／原始矩陣重算全部通過。MPS FP32／fallback0／零optimizer／零正式影像，合計22.90秒。三組實際輸入hyp.yaml完全相同，僅原訓練seed不同；這次只固定權重重評。

可由使用者執行reports/private/S4_2026-11-12_AA001_val_v4_device_review_v1/evaluate_command.txt，單一命令依序三組val v4 120／246／12，失敗停止；新目錄AA001_val_v4_reeval_2026-11-12_v1核對不存在、空間足夠。三組完成後統一分析、保留v3歷史並更新表格，不預填v4成績。最新狀態LATEST_VAL_V4_REEVALUATION.json；此輪Codex未執行模型／GPU或test。

使用者已選定三組既有模型依序重評，不是新增訓練。train v5保持，固定原最佳EMA，不重新搜尋最佳輪次。

| 順序 | 實驗 | seed | 原最佳EMA輪次 |
|---:|---|---:|---:|
| 1 | AA001 | 20261029 | 58 |
| 2 | AA001_S20261102 | 20261102 | 60 |
| 3 | AA001_S20261103 | 20261103 | 50 |

本輪只重評三個AA基準，其他超參數候選不混入本批；後續若比較其他候選，也須相同v4 val另評，不拿舊v3分數直接排名。

## 固定協定與保護

val v4：同120張影像／246框／12空，五類框數87／39／66／34／20。640、batch2、workers0、MPS／FP32、fallback0、EMA、AP候選conf0.001、NMS IoU0.6、v5_metric=False。矩陣conf0.25、匹配IoU0.45，列預測欄真值，保留原始計數。AP與矩陣門檻不同，不混算Recall。

不載入optimizer、不更新參數、不使用test。原run、權重、正式train／val不改；每組重評在全新run內建立圖片及標註副本，快取只寫新目錄。禁止覆寫／隱含續跑，任一組失敗即停止。

資料、三權重、訓練報告／設定、原訓練vendor依賴版本、全部vendor Python、新入口／設定與套件均封存雜湊。新版資料／入口須使用者新GPU驗收，舊PASS不能替代。入口預設或缺少--execute只做CPU檢查，不import torch。三模型device-check僅各2張64像素合成正／空例、無正式影像運算、零optimizer更新，驗證載入EMA／MPS FP32／NMS／逐圖與矩陣／有限指標。合成缺席類別留None，不當辨識成績。

## 已完成CPU驗收

12項測試通過：真實資料／三權重CPU乾跑、未execute不可運算、既有目錄／外部／訓練目錄拒絕、缺席類別None、錯框數／矩陣方向／NaN拒絕、新GPU報告各種指紋／裝置／更新／fallback錯誤拒絕。資料與來源讀回通過，未執行GPU或載入模型。

## 使用者執行順序

先執行一次指令，自動依序對三權重完成合成GPU驗收：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/reevaluate_aa001_val_v4.py \
  --stage device-check --execute \
  --run-dir runs/diagnostics/AA001_val_v4_device_2026-11-12_v1
```

完成後回覆GPU驗收完成，Codex先核對三組結果及來源SHA；現在不要接著執行以下正式重評命令。若驗收失敗，不刪舊目錄或直接改舊report，先交Codex分析；修程式後用新目錄重驗。

GPU結果經Codex核對通過後，再執行以下單一命令，會依序完成三組val120，無需組間等待更新總表：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/reevaluate_aa001_val_v4.py \
  --stage evaluate --execute \
  --device-report runs/diagnostics/AA001_val_v4_device_2026-11-12_v1/report.json \
  --run-dir runs/diagnostics/AA001_val_v4_reeval_2026-11-12_v1
```

三組是每組評120張，共360次影像評估；不是新增360張資料。只固定最佳權重重評，模型能力沒有因重評而改變；標註修正造成分數變動不保證上升。

## 產物及完成後驗收

每組子目錄含validation_metrics.json（整體、五角色P／R／AP50／AP50:95、6×6原始矩陣）、per_image.jsonl、report.json及data.yaml，正式重評另存120組資料副本及cache。父目錄preflight.json、command.json、console.log、console_audit.json、程式快照、總report.json，失敗保留failed.json。記錄seed／原最佳EMA輪次／train v5與val v4／權重及資料SHA、程式與鐘錶時間。先驗收再正式重評，現在所有GPU結果皆未驗證，不預填分數。

正式重評完成後Codex確認三組120／246／12、五角色指標與矩陣一致、零更新、來源不變及時間，分列三組與平均，並更新原總表及角色成績並排總覽／五獨立分頁。新列須註明「固定權重重評val v4」，保留原v3歷史分數，不能冒充三次新訓練或新最佳輪次。表格需保留版本、讀回及版面驗收；目前尚無新分數，不改歷史成績。
