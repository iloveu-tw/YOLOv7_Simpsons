# H001最佳56輪 val120逐圖診斷操作

## H001四組val診斷已完成：Bart困難群組救回1框、混淆代價仍在｜2026-11-01（目前有效）

使用者完成H001最佳56輪EMA的val120診斷，18:22:16～18:22:40、程式／鐘錶約23.79秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標差0，原矩陣逐格相同；52來源、16輸出及最終console／report SHA與既有保護來源PASS。Codex純CPU NumPy獨立核對四組480張配對／976真值標註列，沒有import torch／載入模型／重跑GPU或新增原圖審查。

801／180同群組22 Bart在H為1正確／3判Homer／18未匹配（D0／0／22、F1／0／21、G0／0／22）。H救回180第18列，但F曾抓對的180第19列在H判Homer；18未匹配中13無IoU>0.45同類post-NMS候選、5有重疊但低信心。全部Bart相對D救回1374第3列與180第18列，另失去884第4列／944第1列，固定矩陣38正確不變。不能用少4未匹配當4個抓對，也不證明mosaic因果。

Lisa→Maggie三例1889第5列／1963第4列／1356第1列，Maggie→Lisa為1116第4列；互錯共4，D／F／G皆2。H10錯類中4有合格同類候選但較低IoU，原矩陣配其他類且同類剩餘計FP（1116／4、1889／5、1963／4、180／19）；其餘6無合格同類，不改原配對或分數。Maggie D13／F13／G12／H11正確；相對D流失1116與1705。Marge相對D救回1116／3、失去2299／2與1253／3，矩陣31→30，不將AP Recall−10.26點直接換成框數。

背景FP D／F／G／H30／28／17／30，12空圖0／2／1／2、有真值圖30／26／16／28。H消掉1643 Homer FP，但202 Marge仍在、另有8 Marge；不保住G低誤報。全部244真值／600背景／932候選／240 Maggie子集／244候選細節與22 Bart群組／4競爭案例保存reports/private/S4_2026-11-01_H001_val_diagnostic_review_v1/REPORT.md及CSV／summary／audit。

建議下一步先討論多seed重複驗證的具體方案，優先檢查D001整體候選與H001的Bart改善是否穩定；seed清單、組數與時間預算待確認，不直接追加mosaic中間值、加輪或續訓，不使用test。確認具體提案後才實作與由使用者執行GPU。

D整體候選／F Maggie AP參考／G固定門檻低誤報／H Bart嚴格AP參考保持，未定最終模型。六頁v16總表22筆／正式完成8筆與原訓練成績不變，診斷不新增訓練列。仍S4、test封存不匯入／推論／調參／選模，沒有資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。H診斷已完成，下方GPU／val命令為歷史，請勿重跑。

## H001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/H001_val_device_2026-11-01_v1，17:48:08～17:48:23，程式／鐘錶約14.83秒。固定H001最佳56輪EMA、MPS FP32／fallback0、2張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0。缺席類別None保留，合成零分不當辨識成績。

Codex唯讀核對52份目前／封存／準備來源指紋、11套件與Python、680組train／val來源、D／F／G各自59／66／68份歷史來源、16份輸出雜湊、全部CSV讀回／逐圖矩陣加總、原最佳權重SHA及console_audit最終SHA；既有保護來源保持。沒有import torch／載入模型或重跑GPU，程式／設定未改，新52份指紋仍適用。64合成PASS不保證完整640必然成功。

H001新版52份診斷合成GPU已核對PASS；由使用者依docs/H001_VAL_DIAGNOSTIC.md最新完整命令執行一次H最佳56輪val120，完成／失敗後Codex先核對指標與原矩陣重現，再純CPU比較D／F／G既有輸出。不重跑合成／訓練／D／F／G模型，不用test。

完整run預計runs/diagnostics/H001_val_best56_2026-11-01_v1，目前未建立。需120唯一ID／244真值／12空，五類85／39／66／34／20；原最佳56輪6×6矩陣逐格相同、整體／五類P／R／AP差≤1e-6。不符保存REPRODUCTION_MISMATCH停止比較，不改門檻／資料／座標取整湊分、不自動CPU／batch／尺寸退讓。禁止預建／覆寫／隱含續跑，失敗保留日誌。

重現後才純CPU保存244列四組真值／三種對H轉移、600列背景、932列候選／240列Maggie子集與Bart場景摘要；重點801／180同群組22 Bart、Lisa／Maggie互錯與Marge代價。最高信心／IoU／合格候選／原矩陣匹配分開，不跨run硬配索引，不混算AP Recall或當因果。D／F／G既有輸出不重跑。

六頁v16總表22筆／正式完成8筆與原成績保持，診斷不新增訓練列；仍S4、未定最終模型或下一訓練參數，test封存不匯入／推論／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整稽核reports/private/S4_2026-11-01_H001_val_device_review_v1/REPORT.md。以下待GPU命令為歷史，請勿重跑已完成驗收。

### 現在執行一次完整val120

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_h001_val.py \
  --stage diagnose \
  --execute \
  --device-report runs/diagnostics/H001_val_device_2026-11-01_v1/report.json \
  --run-dir runs/diagnostics/H001_val_best56_2026-11-01_v1
```

不需再跑合成驗收；完成或失敗後交Codex核對。

## 目前狀態｜2026-11-01

提案已確認，獨立入口src/diagnose_h001_val.py、固定設定configs/H001_VAL_DIAGNOSTIC.json、四組CPU比較src/compare_dfgh_val.py與測試已準備。101項CPU測試（新增H27項、既有74項）及資料乾跑通過；CPU測試只用假資料與既有紀錄，沒有載入模型或執行GPU。**現在由使用者執行第2步新版合成GPU驗收；Codex核對通過後才提供完整val120指令。**

## 固定來源與保護

固定runs/experiments/H001/weights/best.pt內EMA，最佳56輪（checkpoint epoch55），SHA-256：

```text
b2e16bfe64ec5f385e7ccb5faa41b200877477c01364d0a8ef86cba15fc09864
```

val120／244真值／12空TXT，五類85／39／66／34／20。640／batch2／workers0、rect=True／pad0.5、不增強、MPS FP32／fallback0；AP conf0.001／NMS IoU0.6／v5_metric=False，矩陣conf0.25／IoU0.45、列預測／欄真值，保持原座標還原與取整。optimizer0，不更新或另存權重、不訓練，不用test。

新指紋追蹤48核心加4診斷來源，共52份，包含CPU比較工具與共用旁錄。原H訓練48份及G診斷49份PASS不是新診斷驗收；來源、設定、權重、資料或環境改變須重新判斷驗收。D／F／G各自以原快照、稽核與SHA驗證，僅重用已完成結果，不要求歷史指紋等於新版、不重跑舊入口或放寬雜湊。

新增輸出只寫新的runs/diagnostics子目錄。禁止預建、覆寫、隱含續跑、符號連結或路徑逃逸。若失敗保留failed／console／部分輸出交Codex，不自行刪除或修改參數重跑。原資料、人工框、官方權重、全部舊run與YOLO_CVAT保持。

## 1. CPU與資料乾跑（已完成，可選擇重查）

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_h001_val.py --stage preflight
```

只核對資料／來源／權重雜湊與套件，不import torch、不讀模型物件、不建立run。完整指紋與程式快照保存於reports/private/S4_2026-11-01_H001_val_diagnostic_preparation_v1/。

## 2. 現在執行新版合成GPU驗收

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_h001_val.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/H001_val_device_2026-11-01_v1
```

兩張64×64合成圖：1 Bart真值、1空例；正式圖片0、optimizer0。使用固定H001 EMA驗MPS FP32、原NMS、逐圖旁錄、原座標、矩陣、CSV與來源保存。缺席類別指標保持None，不填0；合成分數不當辨識成績。完成或失敗後回覆「完成」並交Codex核對，不自行執行完整val。

預期新run包含report或failed、preflight／完整52份快照、command、console、per_image.jsonl、validation_metrics.json、CSV。成功或REPRODUCTION_MISMATCH正常結束時另存console_audit.json，核對關閉後的console與report最終SHA；若例外中斷，保留failed與console，由後續稽核計算SHA。

## 3. 通過後才執行一次完整val120

由Codex核對第2步實測與52份指紋後，提供使用者一次完整val命令。預計runs/diagnostics/H001_val_best56_2026-11-01_v1，尚未建立；本頁不提供可提前執行的完整命令。若日期或路徑需新版本，依實際準備狀態確認，不覆寫。

驗收須120唯一ID／244真值／12空、五類85／39／66／34／20，整體與五類P／R／AP相對H最佳56輪差≤1e-6，6×6矩陣逐格相同且逐圖加總一致：182正確／10錯類／52未匹配／30背景FP，Bart38／4／24，Maggie11／1／8，Lisa→Maggie3／Maggie→Lisa1。不符保存REPRODUCTION_MISMATCH停止比較，不更改門檻／座標／資料或退回CPU湊結果。

## 4. Codex純CPU分析

H重現後使用src/compare_dfgh_val.py比較D56／F46／G60／H56，不重跑D／F／G推論。保存244列四組真值與三組對H轉移、600列背景表、932列候選（每組233）／240列Maggie子集、Bart場景摘要及來源雜湊。候選組合包含Bart66、Marge39、Maggie20×3、Lisa34×2；列數不是預測框數。

重點核對801／180同場景22個Bart真值，以及Lisa／Maggie流失、Marge與Homer取捨。分開最高信心、最高IoU、合格候選與原矩陣匹配；預測索引只在自身run追溯，不跨run硬配。AP與矩陣不混算Recall，不把post-NMS線索當因果或穩定泛化證明。

六頁總表v16與原成績保持，診斷不新增訓練列；實測分析完成後再判斷是否需要新版本判讀。test封存，不直接加輪／續訓或指定下一超參數。
