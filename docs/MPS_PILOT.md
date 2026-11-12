# Apple GPU（MPS）試跑操作｜2026-10-29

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

MPS相容修改與分階段入口已準備。這代表程式準備完成，**尚不代表本機GPU完整訓練驗收通過**；合成GPU驗收、真實資料試跑都由使用者自行執行，Codex讀取結果判讀。目前沒有啟動任何GPU模型更新或正式訓練。

## 已完成的準備

- train560／890框／60空TXT、val120／244框／12空TXT，正式標註與版本歸檔、圖片SHA-256、角色ID及既定分組預檢通過。
- 原程式新增明確MPS裝置分支；不可用時停止，不默默改CPU。
- 模型grid／stride隨裝置、精度、EMA及checkpoint副本搬移。
- MPS訓練與驗證固定FP32，停用CUDA AMP／FP16假設，loss_ota固定0。
- MPS checkpoint保存CPU FP32模型與EMA，保留optimizer及epoch，不執行上游FP16 strip_optimizer；檔案可能比原上游精簡版大。
- 不上傳W&B、不下載權重、不使用test調參；原圖、原始人工標註、舊YOLO_CVAT不變。
- 五項CPU／meta裝置單元測試及Python語法檢查通過，沒有做模型前向或optimizer更新。GPU實測仍待使用者。

## 第一步：只讀資料預檢

使用既有Python環境，不需安裝新套件，也不建立虛擬環境。在本機終端執行：

```sh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
python3 src/run_mps_pilot.py --stage preflight
```

預期：PASS_PREFLIGHT_ONLY，train560／890框、val120／244框。此命令不建實驗目錄、不載入模型做前向、不更新權重。未帶--execute時，即使指定smoke也只預檢。

## 第二步：合成資料GPU流程驗收，請先只執行這步

```sh
python3 src/run_mps_pilot.py --stage device-check --execute --run-dir runs/mps/device_check_2026-10-29_v1
```

目的：使用既有官方預訓練權重轉移五類模型，以320／batch1合成張量驗收MPS正例及全負例前向、有限loss、有限梯度、兩次optimizer更新、原生NMS、上游驗證函式及CPU FP32存檔後重新搬回MPS的推論。正式圖片只做檔案雜湊預檢，不進入這步的模型運算。

預期輸出在runs/mps/device_check_2026-10-29_v1/：

- report.json：成功才產生，記錄PASS、MPS、FP32、各項結果及程式／套件版本。
- console.log、preflight.json、data.yaml與train_images.txt／val_images.txt。
- synthetic_roundtrip.pt：合成驗收產物，**不能當作正式實驗的起始權重或訓練成果**。
- failed.json：失敗或中斷時產生；保留完整錯誤，不會自動改CPU重跑。

驗收：report.json必須PASS，兩次更新的梯度有限、參數有變，NMS與驗證、存檔讀回都成功；不要求合成資料mAP有意義。請將報告目錄告訴Codex，先判讀再進第三步。

PYTORCH_ENABLE_MPS_FALLBACK=0會在import torch前設定，避免不支援的MPS算子自動退CPU。這不是宣稱所有工作都在GPU：圖片讀取、資料增強、NumPy指標、繪圖與檔案操作本來就會用CPU。程式另驗證模型參數、buffer、grid、stride及梯度位於MPS。

若顯示MPS不可用，確認是在本機既有Python終端執行，提供錯誤及python3路徑；不要改成CPU、不要自行升降套件。若算子不支援或記憶體不足，保留failed.json，交Codex判讀。

## 第三步：通過驗收並判讀後，使用者執行真實資料試跑

```sh
python3 src/run_mps_pilot.py --stage smoke --execute --device-report runs/mps/device_check_2026-10-29_v1/report.json --run-dir runs/mps/smoke_2026-10-29_v1 --epochs 3
```

入口會檢查device-check確實PASS，且程式與套件版本一致。變更後需重新驗收；新目錄若已存在會拒絕執行，不隱含續訓。失敗後若需再跑，先交Codex判讀，再使用新的v2目錄。

試跑設定：640×640、batch1、workers0、MPS FP32、SGD、lr0=0.01、loss_ota=0、seed=20261029；其他超參數沿用configs/hyp.cpu.compat.yaml。檔名雖含cpu，其標準損失配置亦用於本次MPS試跑；不是讀取configs/yolov7_runtime.yaml的CPU裝置選項。該檔仍保留歷史CPU基線，沒有被改成「MPS已驗收」。

為專注完整流程，smoke停用autoanchor重估；正式基準實驗前仍須決定anchor適配方案。此處只允許1～3 epochs，尚不提供30輪正式實驗啟動。3輪可能全處於原程式暖身期，不能拿來定論是否收斂或選超參數。

使用正式train560與val120，從原始官方預訓練權重重新開始，不接續合成更新。每輪都驗證並保存best.pt／last.pt；目前不建立TensorBoard writer，沒有事件檔不算失敗。

驗收：完整跑完指定epochs、loss及回傳驗證數值有限、首批MPS梯度有限、MPS批次數符合560×epochs、optimizer確有更新、骨幹參數較起始權重改變、best／last存在且可在MPS重新讀回推論。report.json記錄實測耗時及檢查；原始權重雜湊保持不變。短程mAP很低或0本身不是流程失敗，交Codex與曲線共同判讀。

## 後續

兩步都通過後，Codex判讀實測耗時、資源、日誌及驗證結果，再提出30 epochs基準A組設定。正式超參數與長程訓練另確認，由使用者執行；test仍保留最終評估。任何失敗都保留，不自動續跑、改裝置或調參。

程式src/run_mps_pilot.py；變更前上游快照、差異與靜態驗收存於reports/private/S4_2026-10-29_mps_preparation_v1/。沒有安裝套件、修改Docker／CVAT、上傳或提交Git。
