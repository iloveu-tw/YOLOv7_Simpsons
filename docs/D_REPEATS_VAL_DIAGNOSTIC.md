# D兩個seed的最佳EMA逐圖診斷

## 三個D seed逐圖診斷已結案：Bart固定弱點重現，obj僅待提案假設｜2026-11-02（目前有效）

使用者已完成兩份新val120診斷，I001_D_S20261102最佳58輪及I001_D_S20261103最佳48輪EMA的整體／五類指標重現最大差0、矩陣逐格相同；各56份來源、權重／trial／seed／指紋、16輸出／console SHA、MPS FP32／fallback0及optimizer0核對PASS。程式各24.05／22.35秒，合計46.40秒；22:44:04～22:44:52整段47.82秒，診斷時間不覆寫原訓練時間。Codex只讀輸出，不import torch／載入模型／代跑推論。

原D＋兩seed共360張保存紀錄、732真值的NumPy獨立一對一矩陣核對PASS，三組資料SHA／label列／類別／真值座標相同，沒有重做標註品質稽核。固定矩陣正確180／180／174、錯類7／8／9、未匹配57／56／61、FP30／33／31；AP與矩陣門檻分開，不拿固定矩陣計數冒充AP Recall。

801／180同場景22個Bart，正確0／1／1、錯類0／2／2、未匹配22／19／19；後兩組抓對180第18／19列不同真值，17個三次皆未匹配。全66 Bart有26三次皆未正確、21三次未匹配，其中14三次都未保存到足夠重疊同類候選；617局部Bart三次判Lisa，173畫中Bart三次未正確。這是穩定難點，不把同場景22個人當22種獨立場景。

20 Maggie有9三次皆正確、5三次皆未匹配、6正確與否會變。固定未匹配1368／2、884／5、1500／2、661／1、1198／1；1889／3與1963／6為未匹配／正確／未匹配；1116／4三次正確，1705／2第三次未匹配，1253／1由正確變Bart／Marge錯類。1963 Lisa原錯類在後兩組正確；錯類中仍有合格同類候選的數量3／2／6，保留原矩陣不改配對、不刪FP。沒有新增審圖，原12張目視統計保持。

完整報告reports/private/S4_2026-11-02_D_seed_val_review_v1/REPORT.md、summary／audit／interpretation_details、244列truth_states_three_seeds、600格background、699候選摘要、原12圖78真值跨seed表及delivery_audit。總表v2六頁36筆／全部原成績／review_notes保持，診斷不是新訓練列。所有label／權重／舊run維持不動，test封存。

下一步可討論尚未測過的obj損失權重，僅作控制實驗假設，值／預算／新訓練尚未核准或實作。保存conf是objectness×class confidence，不能證明低分必因obj不足，提高obj也可能增加FP；沒有新訓練命令，不因時間充裕自動加輪／換seed。使用者詢問何時用train及訓練模式，已在docs/TRAINING_METRICS_GUIDE.md新增練習題／模擬考／正式考試白話流程：A～J正式訓練始終train更新、val記分，剛才是val診斷；新提案及驗收確認後才再由使用者啟動train。D仍方案候選、未定最終checkpoint，沒有安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。以下待val120為歷史。

## 兩組D seed新版GPU已核對PASS，可依序執行val120逐圖診斷｜2026-11-02（目前有效）

使用者已完成20261102最佳58輪、20261103最佳48輪EMA的新合成GPU驗收，程式各14.82／12.99秒，22:36:57～22:37:26依序完成。Codex純CPU核對各56份目前／準備／GPU封存來源與獨立指紋、checkpoint／seed／trial／epoch、MPS FP32／fallback0、2張64合成正空圖／1個Bart真值、optimizer0／正式圖片推論0、缺類None、16份輸出SHA、逐圖與總矩陣一致、最終console SHA及來源清單PASS。未代跑模型或GPU，合成分數不作正式能力證據，完整640／val120尚未執行。

現在由使用者依docs/D_REPEATS_VAL_DIAGNOSTIC.md頂端命令，以caffeinate一次啟動reports/private/S4_2026-11-02_D_seed_diagnostic_device_review_v1/run_val_diagnostics.sh。先純CPU核對兩組已審GPU report／preflight SHA、當前來源指紋與全部新目錄，再依序使用I001_D_S20261102的58輪EMA、I001_D_S20261103的48輪EMA，各診斷同val120／244框／12空，640／batch2／workers0、原AP／矩陣門檻與旁錄規則，optimizer0、不改label／權重、不用test。不得把val移入train或拿預測改答案。

腳本zsh語法與3個假命令測試（順序／首組失敗／預檢失敗停止）及真實CPU預檢PASS，沒有執行後方推論迴圈。任一非零錯誤即停止，不自動重試、跳過、覆寫或續跑。兩個正式新目錄D_S20261102_val_best58_v1／D_S20261103_val_best48_v1交付時均不存在；不重跑原D00156輪。每組須重現各自最佳整體／五類指標至1e-6及原矩陣逐格相同，否則保留REPRODUCTION_MISMATCH並停止，不調門檻。

完整核對reports/private/S4_2026-11-02_D_seed_diagnostic_device_review_v1/REPORT.md、audit／protected_hashes／launcher_tests／delivery_audit。來源56份與入口未改，現有兩份新版診斷GPU PASS適用，不需重跑合成。完成或中斷後Codex對三seed既有／新增逐圖證據作CPU比較，才討論新參數；目前沒有新訓練提案或預算核准。總表v2六頁36筆／原成績與12張目視紀錄保持，未新增審圖或標註稽核。D仍方案候選，未定最終checkpoint，test封存；沒有原圖／人工框／身份／分組／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。以下待GPU為歷史。

## 現在執行完整val120：一次依序兩組

目的：補足兩個D seed的逐圖證據，確認既有弱類錯誤是否跨seed重現。流程：兩組驗收／來源／新目錄預檢通過，再依20261102（最佳58輪）→20261103（最佳48輪）診斷；每組保存來源／環境／權重SHA、指令、完整預測與逐真值匹配、候選CSV、指標／原矩陣與日誌。驗收為同val120／244框／12空、五類85／39／66／34／20、原評估協定、EMA／MPS FP32與optimizer0，並重現各組最佳成績至1e-6、矩陣逐格一致。

終端機完整貼上一次：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_D_seed_diagnostic_device_review_v1/run_val_diagnostics.sh
```

預定輸出：

- runs/diagnostics/D_S20261102_val_best58_v1/
- runs/diagnostics/D_S20261103_val_best48_v1/

先預留數分鐘，參考原單組診斷約23～24秒，實際含雜湊、模型載入與字型快取可不同。這是既有模型的val推論，不是訓練；兩組皆optimizer0，不改label／權重，也不讀test。任何錯誤即停止，保留成果並回報，不刪除目錄或自行重跑；來源成績無法重現時也會非零停止，不能改門檻追分。

若要辨識腳本實際呼叫的單組命令形態，第一組如下（已由腳本執行，不需另貼一次）：

```zsh
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_d_repeats_val.py \
  --trial I001_D_S20261102 --stage diagnose --execute \
  --device-report runs/diagnostics/D_S20261102_val_device_v1/report.json \
  --run-dir runs/diagnostics/D_S20261102_val_best58_v1
```

完成或中斷後回覆「完成」或貼錯誤。Codex先核對重現／輸出與來源，再與原D001的56輪逐圖紀錄比較；不重跑原D、不新增訓練分數、不自動挑最終checkpoint或進test。新訓練參數／值及長時間預算須依診斷證據另提案確認。

下方準備階段的待GPU及「正式命令尚未交付」為歷史，以本節優先，不需重跑合成GPU腳本。

## 目前狀態｜2026-11-02

使用者已確認這兩組診斷，並提供11月2日晚上及11月3日白天可長時間運算的時段。時間可用不等於已核准新超參數或訓練；目前只準備兩個既有D權重的val診斷，optimizer0、label不改、test封存。

114項不同CPU測試PASS（新入口13＋既有診斷回歸101），另4個假命令腳本測試PASS。兩組資料乾跑未import torch、未反序列化模型或建立run；同val120／244真值／12空TXT及來源／環境／原權重／最佳EMA雜湊核對。56份執行來源與兩個獨立指紋封存。新版GPU尚未實測。

## 目的與固定方案

確認原D001目視看到的801／180密集Bart漏抓、畫中畫／局部／睡衣外觀、Maggie定位與Lisa候選競爭，是否在另外兩個seed重現。不是重訓、重選模型、重做身份票決或修改標註。

| source trial | 訓練seed | 固定最佳EMA輪次 | checkpoint SHA-256 |
|---|---|---|---|
| I001_D_S20261102 | 20261102 | 58 | d69148305046bd2ce5aadf002b6618845c392afb84f57adc41ab20113921f5f7 |
| I001_D_S20261103 | 20261103 | 48 | f89f7c5266270a6bcf371e43929d7159f0b4155452e4a4c19b0b1b2036a13a39 |

只讀各自runs/experiments/<trial>/weights/best.pt中的EMA，不使用last、raw模型或合成權重替代。原D001最佳56輪的既有診斷只作對照，不重跑；原D／兩個I001 D訓練結果保持。

正式模型輸入僅val120，640／batch2／workers0、rect=True／pad=.5，MPS FP32、禁止CPU fallback。AP候選conf=.001／NMS IoU=.6／v5_metric=False；矩陣conf=.25／匹配IoU=.45／列預測欄真值，保留原配對與取整規則。診斷須重現來源最佳整體／五類指標至1e-6及矩陣逐格相同；若不符，保存REPRODUCTION_MISMATCH並非零停止，不能改門檻貼分。

## 1. 已完成CPU準備

src/diagnose_d_repeats_val.py為獨立入口，configs/D_REPEATS_VAL_DIAGNOSTIC.json固定兩組權重／輪次／門檻。沿用未修改的H診斷匯出／合成缺類檢查及val_diagnostic_records原旁錄／矩陣邏輯；不執行H舊preflight、GPU或正式診斷。動態來源／epoch／seed與載入EMA是新入口的必要差異，execute_changes.diff保留逐行對照。

來源核對使用已驗收I001結案檔、51份訓練快照／當前核心與原GPU收據。另5份診斷來源納入新版指紋，共56份。歷史I001訓練GPU PASS只證明舊訓練；原D／H診斷43／52份PASS也不是新版診斷已實測。舊報告與檢查均未修改、未放寬。

CPU新測試涵蓋固定配置、58／48輪與EMA必須存在、其他seed／舊報告／錯誤權重與環境指紋拒絕、合成缺類None保留、有真值類別指標必須有限、正式五類真值數、門檻／矩陣方向、預設乾跑、禁止覆寫／symlink／跨trial目錄及舊報告在模型／run建立前被拒絕。101項回歸只用CPU假模型／假輸出與既有紀錄，非YOLO模型運算或GPU證據。

## 2. 現在由使用者執行：兩組新版合成GPU驗收

目的：各用本組已完成最佳EMA，在MPS FP32驗收新版旁錄／匯出流程，且確認不更新參數。流程：腳本先檢查兩個目的目錄皆不存在，兩組來源CPU乾跑均通過後，再依序執行兩組device-check，任一非零錯誤即停止。

終端機完整貼上一次：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_D_seed_diagnostic_preparation_v1/run_device_checks.sh
```

腳本中每組的實際命令形態如下（不用再手動逐組執行）：

```zsh
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_d_repeats_val.py \
  --trial I001_D_S20261102 --stage device-check --execute \
  --run-dir runs/diagnostics/D_S20261102_val_device_v1
```

第二組對應I001_D_S20261103／D_S20261103_val_device_v1。每組只有2張64×64合成影像，一正一空、1個Bart真值，optimizer0／正式圖片推論0。為了來源追溯會在run內產生val清單，但合成階段不把正式圖片送入模型；合成分數不是辨識能力成績。此64驗收只證明新紀錄流程及權重可用，完整640／val120要在下步正式診斷核對，不能提前當成已實測。

預期每組產生：preflight.json、完整56份code_snapshot、command.json、console.log／console_audit.json、report.json、data.yaml／val_images.txt、validation_metrics.json、per_image.jsonl、truth_matches.csv／predictions.csv、Bart／Lisa／Maggie／Marge案例、同類與跨類候選CSV、背景FP。CSV是診斷表，不是新labels；沒有寫出可替換人工標註的TXT，run內影像清單不是訓練標註。

驗收：PASS／device-check、來源trial／seed／EMA輪次／checkpoint SHA與獨立指紋吻合、MPS FP32／fallback0、optimizer0、formal_images_evaluated0、synthetic_images2／64、recorded_images2、AP／矩陣門檻與方向吻合、1個Bart真值、未出席類別為None、有真值類別有限、權重SHA不變。兩組report不能互借，不能使用舊D／H或I001訓練device-report替代。

完成或失敗後回覆「完成」或貼錯誤。Codex會核對報告、輸出SHA、快照、權重、最終console與矩陣紀錄，通過後才提供正式兩組val120連跑命令。不要重複啟動已有目錄的腳本；失敗保留現場，不刪除重跑或隱含續跑。

## 3. GPU核對後才執行完整val120

預定獨立目錄為runs/diagnostics/D_S20261102_val_best58_v1與runs/diagnostics/D_S20261103_val_best48_v1；目前尚未建立，正式命令尚未交付。每組須提供本trial同版device-report，固定120張／244真值／12空、同EMA與原門檻、optimizer0、不改權重。cache只留新run，不寫入資料集。兩組可依序執行，失敗即停止。

參考原D／H單組val診斷約23～24秒，但環境、載入、來源雜湊與字型快取可能讓實際時間增加；兩步先預留數分鐘，不保證秒數。這不是約7.5小時的三seed訓練，今晚可用長時段先保留，診斷後再決定是否有值得訓練的新方案。

正式兩組都完成後，Codex對原D＋兩seed的同244真值按sample ID／label列作CPU比較，保留各run自己的預測index，不把不同run的index硬配。檢查801／180的22個Bart是否仍集中失敗、低信心與定位的變化、Lisa↔Maggie及其他類別代價、背景FP與空圖、原矩陣規則的候選競爭，另列三seed一致與不一致案例，不選最好的seed當代表。

診斷不是新訓練列；總表仍維持J001結案36筆及原成績，分析後視需要只更新診斷註記與來源，不虛構新AP。若無足夠證據支持單一變更，維持D，不為填滿今晚／明天時間而硬排參數。新參數／值、三seed預算與停止條件、最終checkpoint或test評估均另確認。

## 本輪保存

準備報告與稽核：reports/private/S4_2026-11-02_D_seed_diagnostic_preparation_v1/，包含CPU日誌、兩份完整preflight、56份code_snapshot、execute差異、腳本測試、source／protected／delivery稽核與修改前備份。原圖／labels／官方權重／舊run／身份／分組／test／YOLO_CVAT保持，不安裝套件或新環境，不操作Docker／CVAT，不Git提交上傳。沒有新增審圖，已完成12張目視統計不重算為新圖片。
