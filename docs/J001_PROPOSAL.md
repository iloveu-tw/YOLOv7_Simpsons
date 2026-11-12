# J001 提案：只降低隨機縮放強度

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

## J001已實作與CPU乾跑通過，待使用者新版GPU驗收｜2026-11-02（目前有效）

使用者已確認scale0.25與三次預算。新增src/run_j001_scale.py、src/j001_scale_probe.py、configs/J001.json與configs/hyp.J001.yaml，固定seed20261029／20261102／20261103，各60輪／640，唯一hyp差異scale0.5→0.25，其他維持D／官方權重重新開始。共用run_mps_pilot.py、I001入口與vendor保持不變；總表工具只新增J001固定trial／seed及GPU ID辨識，既有registry逐值與Excel不變，沒有預填成績。

117項不同CPU測試PASS（J001入口16＋真實合成增強6＋總表20＋既有準備／評估75）；三組資料乾跑未import torch、未載入模型或建立run，train560／890框／60空及val120／244框／12空、原資料／環境／anchors、各seed對照的opt／輸入hyp／effective／程式快照均核對。55份執行來源與三個獨立指紋已封存。CPU增強僅合成資料張量，驗證0.75～1.35倍、裁切／過濾與正／空四張／九張拼接，未執行模型／GPU／optimizer。

現在可依docs/J001_TRAINING_PLAN.md第2步，由使用者一次執行run_device_checks.sh完成三組新版MPS FP32合成驗收，任一失敗即停止。三個預定GPU目錄與正式run均未建立。每組2次合成更新＋4次額外無更新增強前向；歷史PASS不能替代新55份來源驗收。Codex核對三份新版報告後才提供正式三組連跑命令，完成或中斷後一次分析更新總表。正式訓練尚未開始，預估7.5小時／13.92GB另留驗收／備份，非保證。

完整準備稽核reports/private/S4_2026-11-02_J001_preparation_v1/REPORT.md／audit.json／dry_run_audit.json／delivery_audit.json，最新入口LATEST_J001_PROPOSAL.json與LATEST_MPS_PREPARATION.json。I001已結案，D仍整體候選；test封存，未定最終checkpoint。沒有新增審圖、資料／標註／身份／場景／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳；下方J001待確認為歷史。

狀態：PROPOSED_PENDING_APPROVAL｜2026-11-02。使用者目前只要求規劃；尚未同意本提案的三次訓練預算，尚未實作、GPU驗收或啟動。以下為待確認方案，不是執行指令。

## 目的與依據

I001三個相同seed的比較中，D的整體mAP50:95均高於H。D三seed平均64.58%、樣本SD0.52個百分點；H為63.81%、SD0.81個百分點。H改善Bart Recall，但Maggie嚴格AP與Marge Recall三對皆下降，因此維持D作整體對照。

本次只測試D的隨機縮放強度scale由0.5降為0.25，保留mosaic=1.0。目的在觀察較少極端縮小／放大，是否有助Bart與Maggie，同時保住整體表現。沒有證據證明現有漏抓由scale造成；降低增強也可能減少外觀多樣性而退步。

本機vendor/yolov7/utils/datasets.py第1039行實際為random.uniform(1-scale, 1.1+scale)，所以範圍是0.5～1.6倍改成0.75～1.35倍，兩者中點均1.05倍。這是隨機幾何變換的一部分，不是把網路輸入改成960，也不保證每個最終物件都落在此比例範圍；仍受原圖縮放、mosaic、平移、裁切影響。框的裁切與過濾規則維持原樣，存活框數可能隨scale自然改變。官方原始碼也有相同公式：https://github.com/WongKinYiu/yolov7/blob/main/utils/datasets.py；驗收以本機封存程式為準，不下載或替換vendor。

## 唯一變更與固定條件

| 項目 | D基準 | J001提案 |
|---|---|---|
| scale輸入值 | 0.5 | 0.25 |
| 隨機縮放公式範圍 | 0.5～1.6 | 0.75～1.35 |
| epochs／影像尺寸 | 60／640 | 相同 |
| mosaic／translate／其他增強 | 1.0／0.2／D原值 | 相同 |
| SGD lr0／lrf | 0.005／0.1 | 相同 |
| 輸入box／cls／obj | 0.05／0.3／0.7 | 相同 |
| 實際box／cls／obj | 0.05／0.01875／0.7 | 相同 |
| train／val batch、workers | 1／2、0 | 相同 |
| warmup_epochs／loss_ota | 3／0 | 相同 |
| 執行裝置 | MPS／FP32、禁止CPU fallback | 相同 |

其他全部D輸入值與原anchors、停用autoanchor、cosine排程、EMA及儲存方式不變。由D「輸入hyp」複製後僅改scale，禁止把hyp.effective.yaml作輸入再縮放。每次都從weights/pretrained/yolov7_training.pt獨立重新開始，不接D、I001或合成權重。

固定train560張／890框／60空TXT，val120張／244框／12空TXT；身份、分組、1194／2393同集合均不變。只有train參與梯度更新，val用於驗證與依既定fitness選輪；test封存，不匯入正式labels/test、不推論或選參數。

## 三次配對比較與預算

| J001新trial（尚未建立） | seed | 直接沿用的D對照 |
|---|---|---|
| J001_S20261029 | 20261029 | D001 |
| J001_S20261102 | 20261102 | I001_D_S20261102 |
| J001_S20261103 | 20261103 | I001_D_S20261103 |

三個seed固定作配對區組，唯一實驗因素仍是scale；不新增／更換seed，不重跑D，不從六次中挑最高分代表方案。相同seed不保證MPS逐位一致或所有後續增強完全相同。原探索seed與後來兩個seed的結果也分開呈現，三次不宣稱統計顯著或測試集泛化。

參考已完成D約150分鐘／run，三次約450分鐘（7.5小時），GPU驗收與其他程序另計；只是估計，實際可能不同。依原run約4.64 GB，三次約13.92 GB，另留驗收、報告與版本備份空間。不為節省空間刪舊權重；程式計時與實際鐘錶經過時間並列。

## 實作與執行順序（待確認後才進行）

1. 新增獨立J001設定、輸入hyp與固定三trial清單／入口，沿用現有安全流程，僅做必要的scale支援；保存與D實際opt、輸入hyp、effective hyp、程式快照的差異及雜湊。不可直接修改I001四組命令當J001執行。
2. Codex先完成不啟動模型的CPU測試與資料乾跑：只差scale、seed正確、資料／路徑／不覆寫保護、有效hyp不重複縮放、真實增強路徑與框過濾的合成測試；不得讀取test。CPU合成框測試不是GPU驗收。
3. 由使用者執行新版MPS／FP32合成GPU驗收。每trial核對來源指紋、seed、正／空樣本、EMA、驗證batch與padding、NMS／矩陣、存讀；並覆蓋scale=0.25的真實增強路徑。合成資料不當正式成績。原I001 PASS僅適用舊來源，不能修改舊報告或放寬雜湊檢查。具體追蹤清單待實作後固定。
4. Codex核對新版報告PASS後，提供一條caffeinate命令，依上表順序完成三次獨立60輪；任一非零失敗即停止，不自動重試、覆寫、跳過或續訓。使用者執行，Codex不代跑GPU。
5. 三次完成或中斷後，Codex一次核對所有已產生成果，更新總表與history／新版本，完成讀回及版面驗收。失敗保留證據，不補0或換seed。尚未決定最終checkpoint或進test。

## 驗收與判讀（先固定，再看結果）

技術PASS與實驗有效果分開：完整各60輪、逐輪與五類成績、原始矩陣、輸入／實際hyp、原anchors、實際opt／seed、來源／資料／官方及best／last權重SHA、環境版本、指令與成功／失敗日誌均完整可追溯，才納入三組比較。每組以0.1×mAP50+0.9×mAP50:95選最佳EMA，非一律取最後輪。

AP固定conf=0.001、NMS IoU=0.6、v5_metric=False；矩陣固定conf=0.25、匹配IoU=0.45、列預測／欄真值並保留原始計數。AP與矩陣不能混算Recall。

主要比較三seed的mAP50:95平均、樣本SD、範圍與每seed的J−D差；同時列AP50、P／R及全部五類。特別檢查Bart Recall、Maggie AP50／嚴格AP／Recall、Lisa↔Maggie互錯、背景FP與時間。

預定候選升級門檻：三seed平均mAP50:95高於D、至少兩對同向提高，且Bart Recall及Maggie AP50／嚴格AP／Recall的三seed平均均不低於D。仍須檢視全部角色、矩陣、變異與成本，達門檻也不自動選最終checkpoint；只有平均輕微提高不宣稱顯著。若整體未提升、只靠單seed或弱勢角色退步，維持D並說明取捨，不因執行成功就宣稱改良有效，不自動追加第四次。

## 預期產物與目前狀態

確認後的產物包含獨立Python入口／設定／三組清單、CPU與乾跑報告、新版GPU報告、一次依序啟動腳本；正式三run各保存完整來源與資料雜湊、環境、指令、hyp、anchors、逐輪指標、五類成績、best／last、曲線、矩陣與日誌，最後產生配對分析與新版六頁總表。

本輪僅交付本提案、私密study_spec／來源稽核與交接更新；程式／configs／vendor／總表及registry保持不變，J001成績不存在，run目錄未建立。待使用者確認「scale0.25＋三seed／約7.5小時預算」後才實作。
