# YOLOv7_Simpsons訓練須知 v1.0

## A001正式30輪完成與判讀｜2026-10-30（目前有效）

使用者完成A001：30epochs、MPS FP32／640／batch1／workers0，16800訓練batch／363次更新，最佳第30輪。val120的五類平均P73.37%／R70.37%／mAP50 71.82%／mAP50:95 56.62%；最佳mAP50單項在第23輪72.77%，依原fitness綜合選第30輪，不能混用。Homer最穩，Bart漏抓、Lisa↔Maggie混淆為主要弱點；後期驗證loss仍下降，未見持續惡化，但不宣稱已完全收斂或最佳參數。

30輪CSV／JSON、五類宏平均與fitness、244真值矩陣計數、680組來源與歸檔、35份程式快照／套件、原權重、best／last SHA-256與ZIP CRC核對PASS。權重在使用者執行時MPS讀回通過，本輪Codex未重跑模型或GPU。程式計時125.72分，檔案時間與日誌約380.21分（10/29 20:50至10/30 03:10），差距原因尚無足夠證據；並列保存，不把程式計時當實際等待時間。MPS取樣最高配置0.738GiB／driver3.682GiB，非全程或全機精確峰值。

集中入口reports/private/training/訓練實驗總表.xlsx已更新6頁：實驗總覽／各角色表現／變更與判讀／參數明細／逐輪指標／混淆矩陣。9筆紀錄、10筆角色成績、511筆參數、A001的30筆逐輪紀錄及6列原始矩陣，逐格讀回及全部頁預覽PASS，舊版保留history。完整判讀reports/private/S4_2026-10-30_A001_review_v1/REPORT.md與summary.json／audit.json，記錄程式5項目標測試通過；訓練入口／vendor／設定未改。

下一組建議B001總epochs30→60、其他輸入設定保持A001、同官方權重重新起跑，不接A001續訓。總輪數也會拉長cosine排程，屬完整方案比較；不保證提升。提案docs/B001_PROPOSAL.md，尚待使用者確認，未實作可執行入口、未建立B001目錄／啟動。現有A001入口仍只接受30輪，勿直接把命令改60。

沒有新增審圖、改原圖／人工框、安裝、操作CVAT／Docker、上傳或提交Git；test未做模型評估或調參。test v3已結案但正式labels/test匯入仍待確認，完整800張圖片明細仍待辦。以下舊A001未開始／待驗收狀態已由本節取代；configs/A001.json的READY_NOT_STARTED是原始規劃快照，以實際run及總表完成狀態為準。

## 新版GPU驗收v4通過｜2026-10-29（目前有效）

使用者完成device_check_2026-10-29_v4，27.15秒、MPS FP32／fallback0；合成正負例2次更新、有限梯度與參數變更、FP32類別權重、原生NMS、矩陣方向、記憶體API、合成驗證與checkpoint讀回皆PASS。35份程式／設定及快照、11項套件、680組資料／歸檔與場景分組獨立核對通過，原權重雜湊不變。合成mAP0不是正式辨識成績，API當下記憶體值不是全程峰值。

A001現在可由使用者執行：30epochs、640／batch1／workers0、MPS FP32，從官方原權重開始，輸出runs/experiments/A001。**A001仍未啟動，Codex未代跑GPU。** 指令見docs/A001_TRAINING_PLAN.md；判讀reports/private/S4_2026-10-29_device_v4_review_v1/REPORT.md。集中總表更新為8筆紀錄／5筆角色成績／381筆參數，A001成績仍空，舊版保留；test5張與800張圖片明細待辦不變。沒有新增審圖、改原圖／框、安裝、操作CVAT／Docker、上傳或Git提交。以下舊「新版GPU待驗收」狀態已由本節取代。

## A001與訓練總表準備完成｜2026-10-29（本節優先，取代下方舊下一步）

已依使用者同意建立固定入口 `reports/private/training/訓練實驗總表.xlsx`，四頁含實驗總覽／各角色表現／變更與判讀／參數明細；7筆歷史及規劃實驗、5筆已量測角色成績、357筆參數，完整讀回與預覽通過。未開始A001成績留空，B001／C001尚未建立；來源JSON／CSV集中於同目錄，更新保留history。總表以文字相對路徑對照原始成果，不需從多個目錄拼表。

已校正混淆矩陣預測／真值方向、漏計FP與FN及零TP真值數；舊smoke_v3圖保留且禁用，未重跑。固定EMA及AP／矩陣協定，加入程式快照、實際hyp／anchors、逐輪CSV、完整精度五類JSON、最佳輪成績與MPS訓練取樣記憶體最高值（非全程精確峰值）。全部38項CPU測試通過；baseline乾跑680組資料與來源歸檔／場景分組核對通過。890框anchor幾何適配全通過，維持原anchors，不代表模型Recall100%。

A001設定 `configs/A001.json`：官方原權重起跑、30epochs、MPS FP32、640／batch1／workers0、SGD lr0.01／loss_ota0／seed20261029。**A001未開始、新版GPU尚未實測**；下一步由使用者先執行device_check_2026-10-29_v4，PASS再執行A001，不續smoke、不覆寫舊run。指令與保存規格見 `docs/A001_TRAINING_PLAN.md`；完整稽核 `reports/private/S4_2026-10-29_A001_preparation_v1/REPORT.md`、audit.json。舊smoke報告／日誌／結果與best／last及官方權重雜湊一致。

Codex本輪未代跑GPU或訓練、未新增審圖或更改人工框／原圖，未安裝、操作CVAT／Docker、上傳或提交Git。test5張及800張圖片明細總表仍待辦。以下為歷史紀錄，舊「總表未建立／矩陣未修」狀態已由本節取代。

## 真實3epochs試跑通過並完成判讀｜2026-10-29（目前有效）

使用者smoke_2026-10-29_v3已完整完成3epochs，MPS FP32／640／batch1／workers0，train560＋val120。實際1680個MPS訓練batch、127次optimizer更新，骨幹改變、首批梯度有限，best／last讀回MPS通過，總658.12秒（10分58秒）。第三輪P17.78%／R39.24%／mAP50 19.73%／mAP50:95 11.15%；三輪mAP50為6.55→12.53→19.73%，train及val三項loss均下降。最佳為第三輪（epoch2），評估使用EMA。Maggie AP50為4.79%、Recall5%，需後續觀察，不能憑短跑歸因。

這是已用正式圖片完成的流程驗收，不能再寫「尚無真實訓練」；但A001正式基準尚未開始。warmup1680 iterations覆蓋全部3輪，梯度累積推得更新86／24／17合計127；不能以batch數當optimizer次數，也不能據此宣稱收斂或最佳參數。日誌0G是CUDA記憶體欄位，MPS峰值未記錄；不代表沒用GPU。680組資料、程式套件、原權重及checkpoint雜湊獨立核對通過；本輪沒有新增審圖。

完整分析reports/private/S4_2026-10-29_smoke_review_v1/REPORT.md，另存epoch_metrics.csv、per_class_metrics.csv、summary.json，原run不變。混淆矩陣上游匹配類別索引與圖軸方向不一致，已用小型CPU框確認，暫不得直接用於期末報告；AP／P／R獨立計算，不受該圖問題影響。未改評估程式或重跑模型。

下一步先建立已規劃的訓練總表與正式紀錄、固定EMA與評估協定、確認anchor適配並校正矩陣，再提出A001 30epochs由使用者確認執行；從官方原權重重新開始，不接smoke。總表Excel與A001尚未建立，不能宣稱已交付。Codex只分析與更新文件，未續訓／調參／模型推論、未改資料／套件／CVAT／Docker／Git。test5張及800張圖片總表待辦不變。

## MPS類別權重float64修正｜2026-10-29（目前有效）

使用者smoke_2026-10-29_v2已掃描train／val資料，但在第一個訓練batch前，labels_to_class_weights的NumPy逆頻率float64張量.to(mps)遭拒，非資料缺檔、字型或GPU不可用。完成epoch／optimizer更新／權重檔均0，results.txt不存在，失敗v2目錄與failed.json完整保留。

已修utils/general.py共用函式，使權重輸出明確FP32，不改標註、超參數或類別。新增缺類及全空標註測試，修前兩項重現float64，修後全部8測試及資料預檢通過。另將相同類別權重初始化加入使用者device-check的兩個GPU檢查，因前次合成更新未涵蓋這條真實訓練初始化路徑；CODE新增追蹤utils/general.py雜湊。CPU測試不等於新增GPU項目實測通過。

下一步由使用者先執行device_check_2026-10-29_v3，report PASS後再執行smoke_2026-10-29_v3的3epochs；兩者都用新目錄，保留v1／v2，原始GPU報告不改寫。修正紀錄reports/private/S4_2026-10-29_mps_class_weights_fix_v1/；本次Codex不執行模型更新或啟動訓練、不改套件、CVAT／Docker、原圖／標註或Git。沒有新增審圖。

## 真實smoke啟動選項修正｜2026-10-29（目前有效）

使用者執行smoke_2026-10-29_v1後於train.py讀取opt.single_cls時失敗，原因是Codex啟動程式漏欄位，非字型、W&B或MPS故障。失敗在模型建構／訓練前，完成epoch0、optimizer更新0、權重檔0，沒有results.txt；原失敗目錄完整保留。

已於src/run_mps_pilot.py補single_cls=False與hyp設定路徑，保持五類訓練；未改MPS運算核心、上游程式或超參數。新增測試從實際SimpleNamespace建構選項，對照上游train函式讀取的全部opt欄位，修前可重現缺漏，修後6項測試與資料預檢通過。只有不訓練測試，未代跑GPU或真實資料。

由於現有入口嚴格比對整份啟動程式SHA-256，本次變更後需由使用者先重新device-check至runs/mps/device_check_2026-10-29_v2/，PASS再以該report.json啟動runs/mps/smoke_2026-10-29_v2/的3epochs。舊device_check_v1為歷史GPU核心通過證據，沒有改寫其SHA或放寬檢查；合成device_check函式AST與上游／hyp雜湊已確認未變。禁止重用或刪除失敗v1目錄。

修正前快照、差異、失敗與修後測試紀錄在reports/private/S4_2026-10-29_smoke_option_fix_v1/。詳細新指令見本輪REPORT.md。資料、原圖、原權重、套件、VS Code設定、CVAT／Docker、Git均未改；沒有新增審圖。

## 使用者GPU合成驗收通過，下一步真實資料smoke｜2026-10-29

已讀使用者執行runs/mps/device_check_2026-10-29_v1/的報告與完整日誌：MPS FP32、fallback0、320／batch1合成正例與全負例共2次optimizer更新、有限梯度與參數變更、GPU NMS、上游合成驗證、CPU FP32存檔後MPS讀回均PASS，總25.6623秒。正式圖片更新0次。獨立核對目前程式／套件與run版本、680組train／val影像及TXT雜湊、原權重及checkpoint ZIP CRC均通過。日誌字型快取與meshgrid提示未導致失敗，不為此改套件或程式。

目前最合適方案為繼續本機MPS，以640／batch1／workers0／3epochs從官方原權重做真實資料smoke（SGD、lr0=0.01、loss_ota0、FP32、seed20261029；autoanchor重估暫停），由使用者執行、Codex判讀後才確認30epochs正式A組與anchor適配。不要拿合成checkpoint續訓、25.66秒估真實每輪速度或合成mAP0當辨識結果；這輪未改動已通過程式，device報告可供同版本smoke使用。3輪可能全屬暖身期，不藉此判定收斂或最佳參數。

完整判讀與整合建議reports/private/S4_2026-10-29_mps_device_review_v1/REPORT.md，操作docs/MPS_PILOT.md，入口LATEST_MPS_PREPARATION.json。下一個命令在報告中，輸出runs/mps/smoke_2026-10-29_v1/。本次Codex只讀檢核與更新文件，沒有重跑模型或代開訓練；沒有新增審圖、改資料、套件、CVAT／Docker或Git提交。test5筆與800張總表待辦不變。

## MPS相容程式準備完成，等待使用者GPU驗收｜2026-10-29

使用者已同意優先準備Apple GPU整合。新增src/run_mps_pilot.py及docs/MPS_PILOT.md，預設只讀預檢；帶--execute才由使用者啟動合成device-check或1～3 epochs真實資料smoke。Codex沒有啟動任何GPU模型運算、optimizer更新或正式訓練。

上游必要修改4檔：utils/torch_utils.py加入明確MPS選擇與計時同步；models/yolo.py搬移非buffer grid／stride；train.py區分CUDA與MPS、MPS FP32標準損失、CPU FP32模型存檔、保留optimizer／epoch及真實MPS批次／更新證據；test.py的半精度只限CUDA。保留修改前快照、SHA-256與差異，沒有改原權重或loss_ota算法。configs/yolov7_runtime.yaml仍是歷史CPU基線，未假稱MPS已驗收；MPS入口明確指定mps，不讀該CPU裝置選項。

train560／890框／60空TXT、val120／244框／12空TXT預檢通過。5項CPU／meta不訓練單元測試及6檔Python語法通過；測試只用小型模組，不用原圖或預訓練模型前向，不做optimizer更新。這些不等同真實MPS可用或完整訓練已通過。沒有新增審圖，資料統計、集合與標註未變。

下一步請使用者先執行文件中的device-check，提供runs/mps/device_check_2026-10-29_v1/report.json或failed.json及console.log，Codex判讀後才進真實3 epochs smoke。合成驗收產生的synthetic_roundtrip.pt不能作正式起始權重。smoke須通過同版本device-check報告，從官方原權重重新開始，使用640／batch1／workers0／FP32／loss_ota0／SGD與lr0=0.01、seed20261029，仍屬試跑設定，不是30輪正式A組參數核准；autoanchor在smoke停用，正式方案待確認。

所有run須新目錄；清單、cache與日誌留在run，禁止隱含續跑或覆寫。啟動torch前關閉MPS算子自動fallback，不可用或不支援就停止保留錯誤；資料讀取、增強、繪圖與NumPy指標仍用CPU。無W&B上傳、不下載或安裝、不動CVAT／Docker、原圖、正式標註、舊YOLO_CVAT或Git提交。訓練仍由使用者執行，Codex提供程式及報告判讀。

稽核reports/private/S4_2026-10-29_mps_preparation_v1/，最新入口reports/private/LATEST_MPS_PREPARATION.json。測試集5筆及800張總表後續待辦不變。

日期：2026-10-25。適用於本專案五角色偵測；先完成自行標框及匯出驗收，再由使用者執行訓練。

## 1. 目前進度與執行分工

**人工標框與正式訓練尚未開始。** 已完成的CPU／Apple GPU測試僅使用合成數字張量與虛構座標；沒有使用正式800張圖片、沒有產生正式標註，也沒有保存訓練後模型。

| 項目 | 目前狀態 |
|---|---|
| 圖片切分 | train 560張、val 120張、test 120張，已複製分目錄並驗收 |
| 訓練主程式及依賴 | 已安裝，沿用Python 3.13；不建立虛擬環境 |
| 預訓練權重 | 官方yolov7_training.pt已下載、核對來源及雜湊，五類轉移驗證通過 |
| 本機執行基線 | CPU、FP32、loss_ota=0；合成640尺寸／batch 1驗收通過 |
| Apple GPU（MPS） | 參與過合成驗收，但尚未整合正式訓練入口；不可直接以--device mps訓練 |
| 人工標框、匯出品質驗收 | 尚未完成 |
| 正式data.yaml、執行程式與完整超參數 | 開跑前另行準備及確認 |

分工固定為：**Codex提供Python程式、設定、指令與驗收標準 → 使用者執行 → Codex判讀結果、整理報告與調參建議 → 使用者執行下一輪。** Codex不自行啟動、續跑或重跑訓練，也不自行進行批次超參數搜尋。

## 2. 正式開跑前的條件

- [ ] train 560張及val 120張完成自行標框與覆核；負例確認不含應標而漏標的五主角。
- [ ] 從CVAT匯出YOLO標註，核對每張圖片與標註對應、五類ID、座標、邊界、漏標及重複框。
- [ ] 空標註須能區分「已確認負例」與「尚未標註」；不能把缺少TXT直接當負例。
- [ ] 五類ID固定：0 homer_simpson、1 marge_simpson、2 bart_simpson、3 lisa_simpson、4 maggie_simpson；不是CVAT內部ID 3～7。
- [ ] 仍依正式切分清單，保護組不跨集合；1194／2393及781／1129各自維持同集合。
- [ ] 17張AI試做及相關場景仍排除test，未知場景關聯與原有品質待驗事項維持追蹤。
- [ ] 建立並驗證data.yaml的train／val路徑、nc=5及names；不能用test冒充val。
- [ ] 核對本輪程式版本、權重SHA-256、裝置、超參數、隨機種子與全新輸出目錄。
- [ ] 使用者先執行短程試跑，確認真實資料載入、增強、訓練、驗證及存檔；合成測試不能代替此步驟。

test 120張可在初期訓練後再完成標框，但最終測試前必須完成並驗收。不要以測試集表現反覆挑選參數或模型。

## 3. 訓練流程與輪數

**1 epoch是訓練集完整走過一遍；一次實驗（run）可包含30 epochs。** 資料增強可能讓同一張來源圖片在不同輪呈現不同樣貌。每個batch不等於一次epoch，也不一定等於一次optimizer更新，YOLOv7可能累積梯度。

| 步驟 | 目的與流程 | 預期輸出 | 驗收／下一步 |
|---|---|---|---|
| 匯出與資料驗收 | 核對人工標註與既有切分 | 驗收清單、正確data.yaml | 無影響開跑的錯誤 |
| 短程試跑3～5 epochs | 使用者檢查完整真實資料流程 | 日誌、曲線、權重與耗時 | 無NaN／Inf，驗證及存檔正常 |
| A：基準實驗30 epochs | 從相同官方預訓練權重開始 | 可追溯的基準結果 | Codex判讀是否學習、是否有資料問題 |
| B／C：各30 epochs | 每組先改一項主要因素 | 完整設定與比較表 | 依相同驗證方式比較 |
| 較長訓練 | 依曲線與實際耗時另規劃輪數 | 最終候選模型 | 不以固定30輪宣稱充分收斂 |
| 最終測試與報告 | 選定設定及模型後再用test | 獨立測試指標與錯誤分析 | 記錄限制及結論 |

3～5／30 epochs是目前採用的流程規劃，尚未寫入正式啟動程式或授權執行；batch、尺寸、學習率、最佳化器及最終輪數仍需開跑前確認。YOLOv7原版預設300 epochs，不代表本專案必須跑滿300輪。

短程試跑只用於流程驗收，不拿來選最終參數。正式A組重新由官方預訓練權重開始；不能無紀錄地接續試跑後的模型。若要續訓，需另記來源checkpoint、已完成輪數與學習率排程，不能混稱為同起點的30輪實驗。

## 4. 可以調整的超參數

以下是可調項目與解讀，不是已核准的參數值。現有hyp.cpu.compat.yaml除loss_ota外仍沿用官方值作參考，正式啟動時必須明確指定這份相容設定。

| 項目 | 程式名稱 | 控制內容 | 優先順序／注意事項 |
|---|---|---|---|
| 訓練輪數 | epochs | 資料反覆學習次數 | 先以每組30輪固定預算比較；後續看是否收斂 |
| 批次大小 | batch-size | 每批圖片數 | 先確認記憶體與速度，再固定；實際有效批次還受梯度累積影響 |
| 輸入尺寸 | img-size | 模型輸入解析度 | 較大可能幫助小目標，但更慢、需更多記憶體 |
| 初始學習率 | lr0 | 更新步伐 | 優先調整；與最佳化器、batch一起記錄 |
| 後期學習率比例 | lrf | 排程末端相對初始學習率的比例 | 不是另一個獨立的初始學習率 |
| 最佳化器 | SGD／--adam | 權重更新方法 | 先固定一種；更換時需重新檢視學習率 |
| 動量 | momentum | 保留先前更新方向的程度 | 先沿用基準，再依結果調整 |
| 權重衰減 | weight_decay | 正則化強度 | 過強可能學不足；不能用它補救標註錯誤 |
| 暖身 | warmup_epochs等 | 訓練初期逐步調整更新 | 原程式還有最低iteration限制，不只看名目epochs |
| 框／物件／分類損失權重 | box／obj／cls | 不同學習目標的相對權重 | 先固定，進階實驗才改；不能僅因某項數值大就降低其權重 |
| 目標匹配等進階設定 | anchor_t、fl_gamma等 | 目標分配／損失行為 | 初期不調，先排除資料及標註問題 |
| 損失相容選項 | loss_ota | OTA或標準損失 | 本機CPU基線固定0，避免全負例觸發寫死CUDA路徑 |

YOLOv7還會在程式內依類別數、輸入尺寸等縮放部分損失係數，並處理batch與梯度累積。因此每輪要保留輸入設定及實際執行紀錄，不能只看單一YAML數字。

資料增強也是超參數：

| 設定 | 意義 | 本專案的觀察重點 |
|---|---|---|
| hsv_h／hsv_s／hsv_v | 色相、飽和度、明暗變化 | 角色顏色是線索，觀察是否改得不自然 |
| scale／translate | 縮放、平移 | 是否改善不同大小、位置的角色辨識 |
| fliplr／flipud | 水平／垂直翻轉機率 | 不預設上下顛倒符合實際情境 |
| degrees／shear／perspective | 旋轉、剪切、透視 | 避免過強變形讓辨識特徵失真 |
| mosaic | 多圖拼接 | 多場景變化與小角色更小之間的取捨 |
| mixup | 圖片混合 | 畫面混合後是否仍有助於辨識 |

信心門檻conf-thres與NMS的iou-thres主要是推論／評估門檻，改變它們不會讓既有模型重新學習。它們也不同於訓練時的目標匹配設定；比較模型時要固定評估協定。

## 5. 公平比較與調參原則

1. A、B、C各自從同一份官方預訓練權重開始，固定資料版本、五類順序、切分與種子。
2. 先固定輪數、尺寸、batch及最佳化器；第一輪優先比較學習率，接著才依結果調資料增強或尺寸。
3. 每組先改一項主要因素，寫明原因、預期改善與成功判準；相關設定需要一起改時，明確記錄而非宣稱單變量實驗。
4. 每次使用新輸出目錄，保留所有實驗，包括失敗或較差結果；不覆寫A組來產生B組。
5. 不同總輪數會改變學習率排程；30輪後接續30輪，不等同於一開始規劃60輪。
6. 同種子仍不保證跨裝置逐值相同；若差距很小，不急著宣稱某組更好，先評估是否需要使用者重複實驗。
7. 只用train／val調參；測試集保留到最終方案選定後。若發現資料或場景關聯問題，先版本化修正並重新驗收。
8. 不假設原版已有自動早停。出現NaN／Inf、錯誤或記憶體問題時，由使用者停止執行並保留日誌，Codex判讀後再提供下一步。

## 6. 執行後要回報什麼

最方便的方式是提供本機實驗目錄，讓Codex唯讀檢查，不必先壓縮整包或上傳原圖。

| 回報內容 | 用途 |
|---|---|
| 實驗名稱與結果目錄 | 對應本輪設定，防止混用 |
| 實際執行指令、Python與程式版本 | 重現操作、定位環境差異 |
| 資料／標註版本、起始權重與種子 | 確認公平比較 |
| opt.yaml、hyp.yaml、data.yaml或其版本副本 | 查看本輪完整設定 |
| 完整終端日誌、results.txt、TensorBoard事件檔（若有） | 觀察每輪損失、指標與錯誤 |
| results.png及PR／F1等曲線（若有產生） | 觀察收斂、分類與門檻影響 |
| 每類評估表、混淆矩陣及驗證預測範例（若有） | 找出哪些角色漏抓或誤抓 |
| weights/best.pt與weights/last.pt的存在狀態 | 確認保存成功；best依程式驗證fitness選取，與最後一輪不同 |
| 計畫／完成epochs、每輪與總耗時、是否中斷 | 評估時間預算與結果完整性 |

沒有產生的檔案如實標示；不要為了補齊報告而重跑。權重、資料、私密清單不納入Git歷史或推送遠端。

回報模板：

```text
實驗名稱／目錄：
使用的程式與指令：
資料及標註版本：
起始權重／隨機種子：
本輪改動及對照實驗：
裝置／精度／尺寸／batch：
計畫epochs／完成epochs：
總耗時／每輪耗時：
結果檔案位置：
錯誤、警告或中斷原因：
```

## 7. Codex如何判讀並提出下一輪建議

| 觀察 | 先確認的事項 | 可能的後續方向，不代表必然原因 |
|---|---|---|
| 訓練損失下降，但驗證表現惡化 | 標註品質、分布差異、曲線趨勢 | 檢視過擬合、增強與正則化，勿只增加輪數 |
| 訓練與驗證皆差 | ID、資料載入、標註、權重轉移 | 排除流程錯誤，再檢視學習率與訓練預算 |
| 損失劇烈震盪或非有限值 | 日誌、數值、資料與梯度 | 檢查學習率、暖身與環境，不直接歸咎單一參數 |
| 小角色常漏抓 | 框品質、像素大小、各類Recall | 考慮尺寸或增強強度，先保留同一評估協定 |
| 某角色特別差 | 該類數量、標註一致性、混淆對象 | 先查資料，再決定取樣或損失設定 |
| mAP進步很小 | 差距大小、重現性與最佳輪次 | 視需要增加訓練預算或做重複實驗 |

正式報告至少說明：本輪設定、資料與環境、完成情況、Precision／Recall、mAP@0.5與mAP@0.5:0.95、各角色表現、曲線與限制、下一組只改什麼及原因。不同損失項目或不同加權設定的數值，不直接拿來判定模型優劣；以固定協定的驗證指標共同判讀。

## 8. 相關文件與參考

- [本機環境安裝紀錄](YOLOV7_ENVIRONMENT.md)
- [預訓練權重與裝置驗收](YOLOV7_PRETRAINED_DEVICE.md)
- [標註規範](ANNOTATION_GUIDELINES.md)
- [最新交接](worklog/HANDOFF.md)
- [官方訓練程式](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/train.py)
- [官方自訂資料超參數](https://github.com/WongKinYiu/yolov7/blob/a207844b1ce82d204ab36d87d496728d3d2348e7/data/hyp.scratch.custom.yaml)

本文件是訓練準備與操作須知，不是已執行的實驗報告。本次未訓練、未新增圖片審查、未建立CVAT任務、未變更資料與既有環境。
