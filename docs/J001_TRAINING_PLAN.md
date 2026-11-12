# J001 執行流程：scale=0.25／固定三個seed

## J001三seed已結案：scale0.25三對整體均退步，維持D｜2026-11-02（目前有效）

J001_S20261029／20261102／20261103各完整60輪／33600 batch／625次更新，合計180輪／100800 batch／1875更新。最佳EMA依既定fitness重算為58／58／44輪，嚴格mAP各61.94%／63.19%／59.74%；相同seed D為64.83%／63.99%／64.93%，J−D各−2.89／−0.79／−5.19個百分點。三seed平均D64.58%±0.52點、J61.63%±1.75點，平均差−2.96點（樣本SD，非信賴區間或顯著性證明）；後兩seed平均差-2.99點，原探索seed另列。

J五類平均嚴格AP皆下降。Bart Recall三對均較低，平均56.57%→54.38%；Marge Recall平均77.66%→68.62%。Maggie嚴格AP兩降一升，平均47.05%→46.57%，seed20261102提高2.88點但20261103下降4.19點；Recall平均59.99%→58.33%，非每對同向。矩陣正確數三對下降、FP及Lisa↔Maggie互錯合計三對皆增加；錯類／漏抓不全同向。AP與矩陣門檻分開，沒有新逐圖推論或新增審圖。

不採用scale0.25，維持D的scale0.5／mosaic1作整體候選。J001預先固定的六項升級條件全未達，不挑最高單次或用最後輪冒充最佳，不自動續訓／加seed／改中間值或進test，尚未指定最終checkpoint。使用者詢問超參數、評估標準及最終目標，已新增docs/TRAINING_METRICS_GUIDE.md白話表格；目前沒有下一組新參數核准／實作／啟動。

55份來源、三seed與實際opt／輸入／effective hyp／anchors、資料680組／環境／官方權重、180份逐輪／900角色逐輪／矩陣、best／last SHA及ZIP CRC、使用者MPS EMA存讀與最終console SHA純CPU核對PASS，未import torch／載入模型或代跑GPU。程式合計452.61分鐘、各run鐘錶合計452.61分鐘；06:48:50～14:21:31整段452.69分鐘（約7小時33分鐘），兩種時間分列。

三GPU＋三正式trial統一納入總表2026-11-02_v2，六頁36筆／正式完成15筆、80角色／2650參數／870逐輪／90矩陣列。32,156來源格、三摘要公式、舊30筆結果與格式保留、八個變更範圍版面PASS；history及v1保留，未虛構J001彙總訓練列，GPU成績空白。完整報告reports/private/S4_2026-11-02_J001_review_v1/REPORT.md及audit／training_summary／paired_summary／workbook_audit／delivery_audit。以下待GPU／訓練命令為歷史，不需重跑。

仍S4，test封存不匯入／推論／選參數，沒有原圖／人工標註／身份／分組／場景／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT、Git提交或上傳。

## J001三組新版GPU核對PASS，可一次依序執行三組正式訓練｜2026-11-02（目前有效）

使用者已完成三組J001合成GPU驗收，Codex純CPU核對PASS：各55份目前／準備／GPU封存來源與指紋一致，seed20261029／20261102／20261103及Python／NumPy／Torch初始化、MPS FP32／fallback0、原資料／環境／官方權重／有效hyp均符合。各640正空2次合成更新、EMA2、672 batch2驗證、NMS／矩陣與FP32存讀PASS，另各4次scale=.25的正／空×四張／九張拼接無更新前向PASS。每組38份合成來源SHA、最終console／report SHA與roundtrip ZIP CRC通過。三組06:40:19～06:41:10完成，程式各16.48／15.89／14.81秒，合成分數不作正式成績。

現在可依docs/J001_TRAINING_PLAN.md最新指令，一次以caffeinate啟動reports/private/S4_2026-11-02_J001_device_review_v1/run_all.sh。腳本先做純CPU全三組驗收報告SHA／來源指紋／新目錄及總空間檢查，再依序J001_S20261029→J001_S20261102→J001_S20261103，各60輪／640／scale.25／mosaic1／lr0.005／cls.3，唯一輸入hyp變更仍scale，均同官方權重重新開始。任一非零失敗即停止，不並行／自動重試／跳過／續訓；完成或中斷後Codex統一分析更新總表。

連跑腳本zsh語法、假命令全三組排序／第二組失敗停止／預檢失敗不啟動，以及真實CPU預檢PASS；沒有啟動正式訓練。三個正式run交付時均未建立，預估約7.5小時／13.92GB另留緩衝，實際另記錄。新腳本不改55份訓練來源，三份新版GPU PASS適用，不需重跑GPU。

完整核對reports/private/S4_2026-11-02_J001_device_review_v1/REPORT.md、audit.json、protected_hashes.json、launcher_tests.json及delivery_audit.json。總表維持I001結案版六頁30筆，包含本輪三份GPU紀錄的統一更新延至正式三組完成或中斷後，不預填成績。D仍整體候選；test封存不匯入／推論／選參數，未定最終checkpoint。Codex未載入模型／import torch／代跑GPU或訓練，無新增審圖、資料／人工框／場景／權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳；下方待GPU為歷史。

## 現在執行：一次依序完成三組正式60輪

目的：用已驗收的J001來源，比較scale=.25與既有D三個相同seed。流程：先檢查全部驗收與新目錄，依序三組獨立訓練，任一失敗即停止。每組保存來源／資料／環境／指令、輸入與有效hyp、anchors、逐輪與五類成績、最佳／最後EMA、曲線、矩陣、成功／失敗日誌；結束後由Codex核對最佳fitness與配對統計、統一更新總表及history並驗收。

請在終端機完整貼上一次：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_J001_device_review_v1/run_all.sh
```

固定順序：J001_S20261029 → J001_S20261102 → J001_S20261103。你不用中途等待Codex或更新總表。預估合計約7.5小時，caffeinate覆蓋整段，實際可能不同。不要同時另開相同命令；失敗保留原run與日誌，回報後由Codex處理，不刪除／覆寫／自行續跑。腳本會先確認三個正式目錄全部不存在；任一已有目錄即停止，不會自動略過。

正式入口命令形態（由上述腳本各自使用對應trial／device-report／run-dir呼叫，不需再手動執行）：

```zsh
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_j001_scale.py \
  --trial J001_S20261029 --stage baseline --execute \
  --device-report runs/mps/J001_S20261029_device_v1/report.json \
  --run-dir runs/experiments/J001_S20261029
```

驗收：三組各完整60輪、同val120／EMA／fitness與評估門檻、實際opt／hyp／anchors及來源吻合、逐輪／最佳輪五類／原始矩陣／best與last／時間完整。依提案看mAP50:95三seed平均與每seed差、Bart Recall、Maggie AP／Recall、Lisa↔Maggie及FP／成本；正式分數仍空白，不保證提升，不自動改最終候選或進test。完成或中斷後回覆「完成」或貼錯誤，由Codex讀回結果分析。

以下待GPU與「未發出正式命令」為先前準備紀錄，以本節優先；不要重跑已完成GPU腳本。

## 目前狀態｜2026-11-02

使用者已確認J001及三次訓練預算。獨立入口src/run_j001_scale.py、configs/J001.json、輸入configs/hyp.J001.yaml及src/j001_scale_probe.py已準備；117項不同CPU測試與三組資料乾跑PASS。尚未執行新版GPU驗收，尚未訓練；目前只能進行下列GPU驗收。

核心比較仍依docs/J001_PROPOSAL.md：以D為基準，只改scale 0.5→0.25；60輪、640、mosaic1.0、lr0.005、同官方權重重新開始及其他輸入／資料／評估不變。固定seed20261029／20261102／20261103，配對既有D三組，不重跑D；預估約7.5小時／13.92 GB加驗收與備份，實際可能不同。test保持封存，沒有最終checkpoint決定。

## 1. 已完成的CPU準備

- J001入口／保護16項、合成增強6項、總表相容20項、既有準備與評估回歸75項，共117項不同測試；未載入實際YOLO模型或執行GPU／optimizer更新；評估回歸使用CPU假模型／假輸出。增強測試僅CPU張量及合成PNG／TXT，在暫存目錄測試原dataset／getitem與random_perspective，未讀正式圖片做模型運算。
- 三組資料乾跑未import torch：確認train560／890框／60空TXT及val120／244框／12空TXT、來源與標註歸檔SHA、既有分組、環境及原權重，並與各seed的D實際opt／輸入hyp／effective／anchors／程式快照核對。只差scale及必要的保存路徑／hyp檔路徑，各配對seed相同。
- 每組55份執行來源與完整準備快照封存；舊I001的51份與共用訓練核心保持。總表工具僅新增J001 trial／seed及唯一GPU ID支援，現有registry逐值相同，Excel／CSV／JSON均未更新，沒有預填新成績。
- 原GPU PASS只涵蓋各歷史來源；不修改舊報告，不放寬雜湊檢查，不把CPU結果當成新版MPS已驗收。

核對與測試證據：reports/private/S4_2026-11-02_J001_preparation_v1/REPORT.md、audit.json、dry_run_audit.json、三份preflight、code_snapshot及各測試log。

## 2. 現在由使用者執行：一次完成三組新版GPU驗收

目的：驗證新版55份來源、三個seed及scale=0.25的實際MPS／FP32路徑。流程：依序驗收20261029→20261102→20261103；任一非零失敗立即停止。只使用合成資料，不進入60輪訓練，不讀test，也不拿合成分數作成績。

在終端機完整貼上：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_J001_preparation_v1/run_device_checks.sh
```

腳本先檢查三個預定驗收目錄皆不存在，再依序呼叫既有Python環境：

```zsh
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_j001_scale.py \
  --trial J001_S20261029 --stage device-check --execute \
  --run-dir runs/mps/J001_S20261029_device_v1
```

第二、第三次由同一腳本將trial／run-dir分別換成J001_S20261102及J001_S20261103，不需要你手動逐組執行。不要重複執行已建立目錄的腳本；若失敗保留現場與log，交Codex核對後另給新目錄，不刪除舊目錄或自行續跑。

預期產物依序為：

- runs/mps/J001_S20261029_device_v1/
- runs/mps/J001_S20261102_device_v1/
- runs/mps/J001_S20261103_device_v1/

每組產生report.json／console.log／console_audit.json、preflight.json、command.json、seed_receipt.json、experiment.json、完整55份code_snapshot、run內train／val清單與data.yaml、合成驗證與存讀檔、scale_probe/report.json及合成來源雜湊；清單是唯讀正式來源索引，不把正式圖片送入合成驗收。

驗收標準：每組status=PASS、MPS／FP32、fallback=0；seed／opt seed／初始Torch seed一致，Python／NumPy RNG符合seed；640正／空2次合成更新、正式圖片更新0、EMA更新2、batch2／672驗證、原AP／矩陣協定、NMS、矩陣與FP32存讀正常。另有正／空×mosaic4／mosaic9共4次no_grad前向，額外optimizer更新0，確認實際random_perspective收到scale=.25且抽值在.75～1.35，輸入／框／預測有限。三組合計6次合成更新及12次增強前向，均非正式成績。

四張／九張拼接是mosaic1.0可到達的分支，不另加single分支，也不更改正式訓練的分支抽樣或框過濾。檢查以J001自己的55份指紋與專用profile／增強證據為準。程式在內部借用D的640合成驗收規格，不改共用入口；外層仍嚴格檢查J001身分／來源／seed／scale，不能拿D或I001報告替代。

完成或出錯後回覆「完成」或貼錯誤，Codex會讀回三組報告、快照、合成來源、指紋、seed、最終console SHA與存讀證據。GPU PASS尚未取得前不進入下步。

## 3. GPU報告核對通過後：三組正式連跑

目前尚未發出正式啟動命令。Codex核對三份新版報告與當下來源一致後，才提供一條caffeinate命令依序執行：

| 順序 | 正式trial／獨立目錄 | seed | 既有對照 |
|---|---|---|---|
| 1 | runs/experiments/J001_S20261029 | 20261029 | D001 |
| 2 | runs/experiments/J001_S20261102 | 20261102 | I001_D_S20261102 |
| 3 | runs/experiments/J001_S20261103 | 20261103 | I001_D_S20261103 |

正式入口已具備baseline階段，但每次必須提供本trial同版device-report才會開始；固定新目錄、官方權重重新初始化、60輪／MPS FP32，禁止覆寫、隱含續訓、CPU退回或自動降低batch／尺寸。每組獨立保存原始輸入與實際hyp、anchors、來源／資料／權重雜湊、環境、指令、逐輪與五類成績、best／last、曲線、原始矩陣與日誌。

保留成功與失敗成果，失敗即停止後續，不自動重試或換seed。三組結束或中斷後統一核對及更新總表，保留history與新版本並做讀回／版面驗收。

## 4. 比較與停止標準

各組依既定fitness選最佳EMA：0.1×mAP50＋0.9×mAP50:95。主要比較三seed嚴格mAP平均／樣本SD／範圍／各seed J−D，另呈現原探索seed與新增兩seed；不挑最高seed代表整組。

候選升級門檻維持提案：平均mAP50:95提高、至少兩對提高，且Bart Recall與Maggie AP50／嚴格AP／Recall平均均不低於D；再檢視全部角色、Lisa↔Maggie混淆、FP、變異與時間成本。達門檻也不自動選最終模型，不宣稱統計顯著。未達則維持D，說明取捨，不自動追加seed或下一參數。

AP conf=.001／NMS IoU=.6／v5_metric=False；矩陣conf=.25／匹配IoU=.45，列預測／欄真值，原始計數保留；兩種Recall門檻不能混算。test、原圖／人工標註／場景／官方權重／舊run與YOLO_CVAT保持不動。本輪沒有新增審圖，沒有安裝、Docker／CVAT、Git提交或上傳。
