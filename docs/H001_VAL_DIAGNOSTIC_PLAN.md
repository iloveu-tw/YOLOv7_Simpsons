# H001最佳56輪 val逐圖診斷提案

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

## H001四組val診斷已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認docs/H001_VAL_DIAGNOSTIC_PLAN.md。新增src/diagnose_h001_val.py、configs/H001_VAL_DIAGNOSTIC.json、src/compare_dfgh_val.py及27項H CPU測試，沿用未改旁錄；48核心＋4診斷共52份完整指紋與快照。固定H001最佳56輪EMA／SHA開頭b2e16bfe、val120／244框／12空、640／batch2／workers0、MPS FP32／fallback0與原AP／矩陣協定，optimizer0。

101項不同CPU測試PASS（H新增27、既有74）；最後27項於最後版本重查，不重複計入101。涵蓋四組真值對齊、Lisa同類／Maggie雙類候選、None／有限值、門檻／一對一競爭、歷史PASS與未重現報告拒絕、禁止覆寫／符號連結。獨立資料乾跑不import torch／建模型／建立run，核對680組來源、固定H權重與原結案、D／F／G自身59／66／68份封存來源；用G紀錄作第四組的CPU介面測試明示為假輸入，不當H實測。

使用者依docs/H001_VAL_DIAGNOSTIC.md第2步執行新版52份診斷合成GPU驗收；完成／失敗後Codex核對來源、MPS FP32／固定H最佳56輪EMA、原旁錄／NMS／矩陣與CSV，通過後才提供一次H val120完整命令。D／F／G不重跑、test封存。

新版合成預計runs/diagnostics/H001_val_device_2026-11-01_v1，尚未建立：2張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0，缺席類別保留None，合成分數不當成績。H訓練48份及G診斷49份PASS不代替新52份診斷驗收，不改舊報告或放寬雜湊。原訓練入口／vendor／舊診斷程式與全部原run保持；console關閉後另存console_audit核對最終SHA。

完整val命令等新GPU報告核對後才提供，預計runs/diagnostics/H001_val_best56_2026-11-01_v1，尚未建立。需120唯一ID／244框／12空、H最佳56輪原矩陣逐格重現、整體／五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH停止比較，不改門檻或座標湊分、不自動CPU／batch／尺寸退讓。重現後純CPU比較244列四組真值／三組對H轉移、600列背景、932列候選及240列Maggie子集、Bart場景摘要。801／180同群組22 Bart、不沿用24分母；不預填H案例或原因，不混算AP與矩陣Recall。

總表v16六頁22筆／正式完成8筆與原成績保持，診斷不新增訓練列。仍S4，未定最終模型或下一訓練參數；test封存不匯入／推論／調參／選模。Codex沒有載入模型／GPU／optimizer、原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整準備稽核reports/private/S4_2026-11-01_H001_val_diagnostic_preparation_v1/REPORT.md。下方待確認提案為歷史。

狀態：具體方案待使用者確認；尚未實作、GPU驗收或執行。2026-11-01。

## 目的與需要回答的問題

H001只將D001的mosaic1.0改成0.5。最佳56輪嚴格mAP64.45%低於D64.83%，Bart嚴格AP56.14%→61.00%、Recall57.58%→58.55%，但固定矩陣Bart正確仍38，錯類1→4、未匹配27→24。Lisa與Maggie互錯2→4，Marge Recall79.49%→69.23%。總分與矩陣不能告訴我們是哪個真值改變，因此先保存H逐圖結果，再和已完成的D／F／G比較。

1. **Bart提升是否涵蓋原本困難場景？** 追蹤全部66個Bart真值，分開D→H、F→H、G→H的正確／錯類／未匹配轉移。801／180同群組SG0180／LG0180共有22個Bart真值，依既有表重核，不沿用歷史24分母。D／G在該群組22個皆未匹配、F有21個未匹配，不預設H已救回。另列同類候選在IoU≥0.5／0.75的數量與信心，提供定位線索；不能將此候選統計當正式AP配對或完整解釋嚴格AP的增加。
2. **Lisa與Maggie互錯增加在哪裡？** 保留全部34個Lisa、20個Maggie真值及四組狀態。H原矩陣Lisa→Maggie3／Maggie→Lisa1，與D2／0、F2／0、G1／1比較。分清原本抓對變錯類、原本未匹配變錯類、同類低信心與候選競爭，不憑矩陣總量推斷同一框轉移。Maggie在H為11正確／1錯類／8未匹配，不能預填哪個案例流失。
3. **Marge與其他角色的代價？** 保存五類全部244個真值的四組狀態，包含Homer改善、Marge下降，不只選Bart或混淆案例。背景FP D／F／G／H為30／28／17／30，按120圖片×5類拆分600列，分開108張有真值與12張空標註圖片。

AP的P／R採各run共同F1操作點，和conf0.25矩陣不同。本次不搜尋新門檻、不改配對協定、不將固定矩陣Recall取代AP Recall。沒有合格同類post-NMS候選只表示保留下來的候選中未找到，不能推斷原始網路完全沒有預測，也不證明標註錯誤或mosaic造成特定失誤。單seed案例比較不是穩定性或因果證明。

## 固定來源與評估協定

|項目|方案|
|---|---|
|權重|runs/experiments/H001/weights/best.pt內EMA，最佳56輪，checkpoint epoch55|
|SHA-256|b2e16bfe64ec5f385e7ccb5faa41b200877477c01364d0a8ef86cba15fc09864|
|原始成績|runs/experiments/H001/best_validation/metrics.json；不用最後60輪替代|
|資料|固定val120／244真值／12空TXT；五類85／39／66／34／20|
|推論|640／batch2／workers0、rect=True／pad0.5、不增強|
|裝置|MPS／FP32／fallback0；失敗不自動改CPU、尺寸或batch|
|AP|conf0.001、NMS IoU0.6、v5_metric=False、EMA|
|矩陣|conf0.25、匹配IoU0.45、列預測／欄真值，保留原始計數|
|D001來源|runs/diagnostics/D001_val_best56_2026-10-31_v1，已完成、不重跑|
|F001來源|runs/diagnostics/F001_val_best46_2026-11-01_v1，已完成、不重跑|
|G001來源|runs/diagnostics/G001_val_best60_2026-11-01_v1，已完成、不重跑|
|更新|optimizer0，不訓練、不更新或另存模型權重|

只新增H一次val120推論。D／F／G各依自身封存preflight、程式快照、report及結案稽核核對，並確認同影像／標註／vendor評估協定；不要求歷史核心指紋等於現在的48份，不重跑舊入口，不修改舊PASS或放寬雜湊。原圖、人工框、身份表、場景分組、1194／2393同集合維持；test120不匯入labels/test、不推論、不調參選模。

## 確認後的實作範圍

預計新增src/diagnose_h001_val.py、configs/H001_VAL_DIAGNOSTIC.json、src/compare_dfgh_val.py及必要CPU測試、操作文件。沿用未改src/val_diagnostic_records.py及原NMS／矩陣行為，不修改訓練入口、vendor、舊診斷入口或原run。不建立通用實驗框架。

新診斷固定H最佳EMA／SHA與協定，預設只讀乾跑。只有使用者明確--execute才載入模型、建立新run。實作後列出完整追蹤來源：按目前48核心加入口、設定、CPU比較工具與共用旁錄預期52份；若實際匯入其他執行檔也要納入，不能為湊52省略相依。H訓練48份PASS與G診斷49份歷史PASS都不是新版H診斷已實測。

保留F001修正規則：合成圖缺席類別的未量測指標保留None，有真值類別及正式val五類指標須有限；拒絕NaN／Inf／正式缺值，不能對None直接math.isfinite，也不能用0冒充未量測。

## 順序、產物與驗收

1. **確認提案後準備程式。** Codex編寫入口、固定設定與四組CPU比較；此提案沒有GPU執行命令，也不預建run。
2. **CPU測試與資料乾跑。** 乾跑不import torch、建模型或讀取模型物件。測試空例／None／有限值、信心與IoU邊界、原一對一競爭、四組真值鍵／來源一致、缺漏或重複資料拒絕、舊PASS拒絕、禁止覆寫／符號連結。測試數與PASS須以實作後結果為準。
3. **使用者執行新版合成GPU驗收。** 預計runs/diagnostics/H001_val_device_2026-11-01_v1，日期以實際準備日為準。兩張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0，驗固定H EMA、MPS FP32、原NMS／旁錄／座標／矩陣、CSV與來源保存。合成分數不當辨識成績。
4. **Codex核對GPU報告後提供完整命令。** 使用者執行一次val120，預計runs/diagnostics/H001_val_best56_2026-11-01_v1。若路徑已存在則另建版本，不刪除、覆寫或隱含續跑；64合成PASS不保證完整640必然成功。
5. **先驗重現，再比較。** 120唯一sample_id／244真值／12空、五類85／39／66／34／20；整體及各類P／R／AP50／AP50:95相對H最佳56輪精確JSON差≤1e-6；原6×6矩陣逐格相同，逐圖加總一致。核對摘要182正確／10錯類／52未匹配／30背景FP，Bart38／4／24、Maggie11／1／8、Lisa→Maggie3／Maggie→Lisa1。所有SHA、EMA角色、輪次、資料與指紋一致。
6. **不符即保存並停止比較。** 保留REPRODUCTION_MISMATCH或failed、部分輸出及console，不改門檻／座標取整／資料／分數湊重現，不自動CPU／batch／尺寸退讓。
7. **重現後純CPU四組比較。** 用sample_id＋原標註行鍵對齊244個真值，核對四組影像／標註SHA及原座標，再列三種對H轉移。不同run預測索引只在各自run追溯，不能硬配為同一預測。保存600列背景表（四組計數／三組差值）、場景摘要與候選線索。

候選明細每組233列：Bart66同類、Marge39同類、Maggie20×3類（Maggie／Lisa／Marge）、Lisa34×2類（Lisa／Maggie），四組共932列；Maggie子集240列。這是「真值與候選類別組合」列數，不是預測框數。分開最高IoU及其信心、最高信心及其IoU、IoU>0.45最高信心、conf>0.25且IoU>0.45合格候選、IoU≥0.5／0.75線索及實際矩陣匹配，不更改原矩陣。

## 保存與下一個決策

新run保存preflight／完整程式快照／指紋、命令、Python／套件、資料／權重雜湊、逐圖flush的per_image.jsonl、原整體／五類／矩陣、全部post-NMS預測／真值／背景CSV、重點角色候選與錯類、成功或失敗日誌；cache與清單只寫新run，console結束後另算最終雜湊。診斷CSV不寫回人工labels，不另存模型權重。

Codex只用CPU讀檔分析四組，另存比較表、來源雜湊、報告與稽核。若後續需要目視原圖，再明列範圍並依固定圖片統計回報；本次提案沒有新增審圖。六頁v16總表22筆／正式完成8筆及原成績保持，診斷不新增訓練列；實際診斷結論回來後再依必要更新判讀並保留版本。

診斷後再討論下一項單一超參數，或另提多seed確認小差距是否穩定。不預定下一實驗數值、不直接加輪或續訓、不啟動最終test。D整體候選／F Maggie參考／G低誤報參考／H Bart嚴格AP改善參考保持，仍在S4。
