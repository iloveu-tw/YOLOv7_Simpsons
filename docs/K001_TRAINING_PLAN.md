# K001執行說明：obj 0.7→1.0，三seed配對D

## K001已結案：整體小升但弱類未達條件，維持D並停止本輪調參｜2026-11-03（目前有效）

K001三組均完成60輪／33600訓練batch／625次optimizer更新，合計180輪／100800 batch／1875更新；最佳EMA依既定fitness重算為56／47／59輪。54份目前／準備／GPU／訓練來源、seed與實際opt、輸入／effective hyp／原anchors、資料680組／環境11套件、180份逐輪／900角色逐輪／矩陣、best／last SHA與ZIP CRC、使用者EMA MPS存讀及最終console SHA純CPU核對PASS。唯一輸入差異仍obj0.7→1.0，其餘保持D；未載入模型或代跑GPU。

三seed平均嚴格mAP D64.58%→K64.91%（+0.33個百分點），樣本SD0.52→0.36點，三對均小升（+0.24／+0.51／+0.23點）；但Bart Recall56.57%→56.38%，Maggie AP50 66.21%→64.36%、嚴格AP47.05%→47.02%、Recall59.99%→54.99%。Lisa Recall81.34%→76.47%。預先六項升級條件僅整體平均提高／至少兩對提高通過，其餘四項未達；不以obj1.0取代D，不挑最好seed或事後放寬條件。三seed不是顯著性或原因證明。

最佳輪固定矩陣正確D180／180／174→K182／181／178，未匹配57／56／61→54／51／48，但錯類7／8／9→8／12／18，Lisa↔Maggie互錯合計2／1／3→3／6／4，三對均增加；FP30／33／31→22／22／36，平均下降但第三對增加。AP與矩陣門檻不同，不用矩陣未匹配減少冒充AP Recall改善。本輪沒有逐圖新推論、新增審圖或標註稽核。

程式合計450.55分鐘、逐run鐘錶合計450.54分鐘；2026-11-02 23:22:06～2026-11-03 06:52:43整段450.62分鐘（約7小時31分），兩種時間並列；三run邏輯大小13.92GB。後十輪嚴格mAP均值均升，val cls第一組上升、後兩組下降，不能保證加輪有效；obj改變後加權loss大小不可跨組直接判優劣，不加輪。

六頁總表已統一新增三正式／三合成GPU紀錄，2026-11-03_v1共42筆／正式完成18筆、95角色／3130參數／1050逐輪／108矩陣列。38,411來源格、三摘要公式、舊36筆成績及格式、六張原生表格、八個變更範圍版面及錯誤掃描PASS；history／舊版保留，新版本與固定總表SHA一致，GPU成績空白、沒有虛構K001平均訓練列。完整報告reports/private/S4_2026-11-03_K001_review_v1/REPORT.md及training_summary／paired_summary／audit／workbook_audit／delivery_audit。

依已同意的一個新方案／三seed上限，本輪停止猜測式調參，維持D家族候選，尚未指定最終checkpoint。沒有下一組參數／seed／輪數／診斷／最終test執行核准或實作。後續可另確認D候選定稿、模型選定規則與最終評估安排；test仍封存、不匯入／推論／選參數，不能拿test繼續調參。原圖／人工label／身份／場景分組／1194與2393集合／官方權重／舊run／YOLO_CVAT保持，沒有安裝、Docker／CVAT、Git提交或上傳。下方待GPU／正式訓練文字為歷史，不需重跑。

## K001三組新版GPU核對PASS，可依序執行三組正式訓練｜2026-11-02（目前有效）

使用者已完成三組K001新版合成GPU驗收，Codex純CPU核對PASS：每組54份目前／準備／GPU封存來源及指紋一致，seed20261029／20261102／20261103、Python／NumPy／Torch初始化、資料／環境／官方權重SHA吻合；實際有效obj1.0／cls0.01875／box0.05、MPS FP32／fallback0、640正空例有限loss梯度及兩次合成更新、EMA2、672 batch2驗證、NMS／矩陣方向及FP32存讀通過。最終console／report SHA、全部GPU輸出SHA與合成權重ZIP CRC通過。三組程式各16.00／14.09／14.27秒，合計44.37秒；23:15:59～23:16:47整段47.92秒。合成分數不代表模型能力，正式圖片更新0。

現在可由使用者依docs/K001_TRAINING_PLAN.md頂端命令，以caffeinate啟動reports/private/S4_2026-11-02_K001_device_review_v1/run_all.sh。先純CPU核對三組已審report／preflight／全部驗收輸出SHA、當前來源指紋、三個新目錄及三組完整成果兩倍緩衝空間，再依序K001_S20261029→K001_S20261102→K001_S20261103，各60輪／640，唯一輸入hyp變更obj0.7→1.0；其餘維持D／lr0.005／scale0.5／mosaic1，每組從同官方原權重重新開始。任一非零錯誤即停止，不並行、自動重試、跳過、覆寫、續訓或轉CPU；不接D／J／前一seed／合成權重。

腳本zsh語法、5個假命令案例（完整順序／預檢失敗／首組或第二組失敗停止／第三組既有目錄全停止）及真實CPU預檢PASS，只執行了預檢程式段，沒有啟動後方正式訓練迴圈。新腳本沒有改54份訓練來源，三份新版GPU PASS適用；三個正式run交付時均不存在。預估三組約7.5小時／13.92GB另留驗收備份緩衝，實際分列程式／鐘錶時間。

完成或中斷後Codex統一核對並更新六頁總表、history與新版本，讀回及版面驗收；組間無需等總表更新。此時總表仍v2六頁36筆，三份GPU紀錄留待本輪統一納入，K001正式成績空白、不預填。完整核對reports/private/S4_2026-11-02_K001_device_review_v1/REPORT.md、audit／protected_hashes／launcher_tests／delivery_audit。仍依提案六項配對條件及五類、Lisa↔Maggie、FP／空圖與時間判讀；obj改變後加權loss大小不直接作能力證據，不自動追加參數／seed／輪數。

D仍方案候選、未定最終checkpoint，test封存不匯入／推論／選參數。Codex未import torch／載入模型或代跑GPU／訓練；沒有新增審圖、資料／人工框／身份／分組／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。下方待GPU說明為歷史，不需要重跑驗收。

完整貼上以下指令，開始三組正式訓練：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_K001_device_review_v1/run_all.sh
```

完成或中斷後回覆Codex，分析與總表一次更新；若失敗先保留輸出，勿直接重貼命令。以下準備階段及合成命令保留為歷史。

目前：使用者已確認方案與三次60輪預算，程式／CPU測試／資料乾跑已備妥；尚待使用者新版GPU驗收，正式訓練未開始。提案與先固定的比較條件見 `docs/K001_PROPOSAL.md`，下列步驟依序進行。

## 1. 已完成的準備

獨立入口 `src/run_k001_obj.py`、固定設定 `configs/K001.json`、輸入 `configs/hyp.K001.yaml`。相同seed配對既有D001／I001_D_S20261102／I001_D_S20261103，不重跑D；唯一輸入hyp差異為obj 0.7→1.0，有效obj1.0、box0.05、cls0.01875。其餘維持D的60輪／640／lr0.005／scale0.5／mosaic1，train batch1／val batch2／workers0、原anchors／noautoanchor及原評估協定。

三組seed固定20261029、20261102、20261103，每組均從官方原權重重新開始，resume=False。train560／890框／60空用於更新，val120／244框／12空用於EMA驗證，test封存。沒有使用effective hyp當輸入、改標註或混入驗證集訓練。

已通過111項不同CPU測試（K001入口16、總表20、歷史準備／假框評估75），另5個假命令腳本案例與zsh語法、三組實際資料乾跑PASS。K001入口／乾跑未import torch；歷史CPU回歸包含假張量、假輸出與最小假元件存讀，沒有YOLO權重載入、模型推論、GPU或optimizer更新。

完整稽核與54份來源快照：`reports/private/S4_2026-11-02_K001_preparation_v1/`。共用核心、vendor、I／J及診斷入口沒有修改；總表工具只新增K001辨識，既有JSON／CSV／Excel保持36筆。新K001範圍尚未MPS實測，不能用歷史PASS替代。

## 2. 現在由使用者執行三組合成GPU驗收

目的：確認obj1.0能在本機MPS／FP32完成正／空例、有限loss與梯度、兩次合成optimizer更新／EMA、640輸入及672 padding的batch2驗證、NMS／原矩陣方向、FP32存讀。正式圖片optimizer更新為0；合成分數不代表模型能力，也不使用合成權重正式訓練。

流程：先核對全部三組新目錄不存在、當前54份來源／資料與封存快照完全相同，再依序三組GPU驗收。任一非零失敗立即停止，不自動重試、跳過、續跑或轉CPU。腳本含GPU運算，僅由使用者啟動。

在終端機完整貼上：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /bin/zsh /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/S4_2026-11-02_K001_preparation_v1/run_device_checks.sh
```

預期輸出目錄：

| trial | 新GPU驗收目錄 |
|---|---|
| K001_S20261029 | runs/mps/K001_S20261029_device_v1 |
| K001_S20261102 | runs/mps/K001_S20261102_device_v1 |
| K001_S20261103 | runs/mps/K001_S20261103_device_v1 |

各目錄保存report／preflight／command／experiment／seed_receipt、54份程式快照、實際synthetic_hyp.effective、synthetic_validation、合成存讀權重與console稽核。錯誤保留failed／console，不刪除或覆寫；若曾部分執行，不重貼同一指令硬跑，先交由Codex核對並安排新版本。

驗收標準：三份status PASS，trial／seed／Python／套件／資料／官方權重SHA與來源指紋均相符；實際有效obj1.0，MPS／FP32／fallback0及上述流程全部通過。執行完成回覆「完成」，由Codex純CPU核對來源、輸出SHA與報告；通過後才提供正式三組訓練連跑指令。

## 3. GPU報告核對後的正式訓練

目前尚未交付正式啟動指令。預定依序K001_S20261029→K001_S20261102→K001_S20261103，各60輪，獨立保存於 `runs/experiments/<trial>`；任何失敗即停止，不續訓、不接合成／D／J或前一seed權重。約7.5小時／13.92GB另留驗收與備份空間僅為估計，實際時間分列程式與鐘錶值。

各組保存輸入／有效hyp、opt、anchors、來源／資料／權重SHA、Python／套件、逐輪及五類指標、最佳／最後EMA、曲線、原始計數矩陣與成功或失敗日誌。每輪val不更新參數；最佳依fitness=0.1×mAP50＋0.9×mAP50:95選取。AP conf0.001／NMS IoU0.6／v5_metric=False；矩陣conf0.25／IoU0.45、列預測欄真值，不混算Recall。

三組完成或中斷後統一分析、更新六頁總表及history／新版本並讀回與版面驗收，無需組間更新總表。比較三對K−D與平均／樣本SD，不挑最高seed；依提案六項條件及五類、Lisa↔Maggie、FP、空圖與時間判讀。改obj後加權loss數字不可直接當進步證據；不自動增加參數／seed／輪數或選最終checkpoint，不使用test調參。
