# 預訓練權重與裝置驗收｜2026-10-25

## MPS相容程式準備完成，等待使用者GPU驗收｜2026-10-29

使用者已同意優先準備Apple GPU整合。新增src/run_mps_pilot.py及docs/MPS_PILOT.md，預設只讀預檢；帶--execute才由使用者啟動合成device-check或1～3 epochs真實資料smoke。Codex沒有啟動任何GPU模型運算、optimizer更新或正式訓練。

上游必要修改4檔：utils/torch_utils.py加入明確MPS選擇與計時同步；models/yolo.py搬移非buffer grid／stride；train.py區分CUDA與MPS、MPS FP32標準損失、CPU FP32模型存檔、保留optimizer／epoch及真實MPS批次／更新證據；test.py的半精度只限CUDA。保留修改前快照、SHA-256與差異，沒有改原權重或loss_ota算法。configs/yolov7_runtime.yaml仍是歷史CPU基線，未假稱MPS已驗收；MPS入口明確指定mps，不讀該CPU裝置選項。

train560／890框／60空TXT、val120／244框／12空TXT預檢通過。5項CPU／meta不訓練單元測試及6檔Python語法通過；測試只用小型模組，不用原圖或預訓練模型前向，不做optimizer更新。這些不等同真實MPS可用或完整訓練已通過。沒有新增審圖，資料統計、集合與標註未變。

下一步請使用者先執行文件中的device-check，提供runs/mps/device_check_2026-10-29_v1/report.json或failed.json及console.log，Codex判讀後才進真實3 epochs smoke。合成驗收產生的synthetic_roundtrip.pt不能作正式起始權重。smoke須通過同版本device-check報告，從官方原權重重新開始，使用640／batch1／workers0／FP32／loss_ota0／SGD與lr0=0.01、seed20261029，仍屬試跑設定，不是30輪正式A組參數核准；autoanchor在smoke停用，正式方案待確認。

所有run須新目錄；清單、cache與日誌留在run，禁止隱含續跑或覆寫。啟動torch前關閉MPS算子自動fallback，不可用或不支援就停止保留錯誤；資料讀取、增強、繪圖與NumPy指標仍用CPU。無W&B上傳、不下載或安裝、不動CVAT／Docker、原圖、正式標註、舊YOLO_CVAT或Git提交。訓練仍由使用者執行，Codex提供程式及報告判讀。

稽核reports/private/S4_2026-10-29_mps_preparation_v1/，最新入口reports/private/LATEST_MPS_PREPARATION.json。測試集5筆及800張總表後續待辦不變。

## 最新執行分工｜2026-10-25，Codex提供程式，使用者執行訓練

使用者明確指定後續訓練原則：「你來提供python程式碼，我來執行後，你來進行報告判讀與超參數優化建議」。此為後續訓練與調參的執行分工，不是現在開始訓練的指令。

1. Codex先說明每輪目的、操作流程、預期輸出與驗收，提供可重現的Python程式、參數設定及執行指令。
2. 使用者在本機自行執行訓練／後續調參實驗；Codex不自行啟動、續跑、重跑訓練或批次超參數搜尋。若日後希望改變此分工，需使用者另行明確指示。
3. 使用者執行後提供結果位置或輸出；Codex讀取訓練日誌、曲線、評估指標與錯誤，區分實測證據及推論，整理報告與超參數優化建議。
4. 每輪保留設定、程式版本、資料版本、種子、權重來源及結果路徑，說明調整依據與成功標準，再由使用者執行下一輪。調參使用train／val，不以test反覆選參；test留作最終評估。

人工標框與YOLO匯出驗收尚未完成，正式訓練與超參數仍未開始／定案。本次僅記錄分工，沒有新增程式運算、審圖、模型訓練、CVAT／Docker操作或Git提交。先前環境與權重的合成驗收為歷史準備工作，不能據此推定使用者同意Codex自行跑後續訓練。

## 已完成與未開始的工作

使用者授權完成預訓練權重準備及訓練裝置確認。已下載官方訓練版權重、完成五類模型轉移與合成運算驗收，選定CPU作為目前軟體可支援的訓練基線。人工標框尚未開始，這次沒有讀取正式800張圖片、沒有產生標註，也沒有開始Simpsons模型訓練。

測試圖片是程式產生的隨機數字張量；正例目標為程式造出的單筆座標，負例為空目標。它們不是任何專案原圖的標框。每個成功步驟只在記憶體副本做一次SGD參數更新，測完即丟棄，沒有保存best.pt、last.pt或五主角已訓練權重。只讀取官方預訓練權重；權重原檔保持不變。

## 預訓練權重

- 官方來源：https://github.com/WongKinYiu/yolov7/releases/download/v0.1/yolov7_training.pt
- 本機位置：weights/pretrained/yolov7_training.pt。
- GitHub資產ID：71509475；大小75,628,875 bytes，下載後核對符合API。
- SHA-256：54c0651ef2d866584f9dcdcbd2a60c9f8fb0ee9e444af3dfd67b8c1e023f75f4。
- 官方API未提供digest；上述SHA-256為本機後續完整性基準，不是官方簽章或獨立認證。
- 原模型80類；依官方intersect_dicts方式轉移555／566個state項目到五類模型，排除anchor相關項目及尺寸不符的輸出層。五類輸出層保留新初始化，並未學會辨識五主角。
- 類別0～4：homer_simpson、marge_simpson、bart_simpson、lisa_simpson、maggie_simpson。

## 裝置驗收與選擇

| 項目 | CPU | Apple MPS |
|---|---|---|
| 官方select_device入口 | PASS | FAIL：上游只接受CPU／CUDA |
| 標準損失：合成正例前向／反向／更新 | PASS | PASS，驗證程式另搬移網格快取 |
| 標準損失：全負例前向／反向／更新 | PASS | PASS，驗證程式另搬移網格快取 |
| 原生torchvision NMS | PASS | PASS |
| 評估前向與上游NMS呼叫 | PASS | PASS，驗證程式另搬移網格快取 |
| OTA全負例 | FAIL：寫死cuda:0 | FAIL：寫死cuda:0 |
| 正式train.py完整資料流程 | 尚未執行 | 尚未整合MPS，不能直接使用 |

選定基線：device=cpu、FP32、loss_ota=0。configs/yolov7_runtime.yaml保存裝置／權重／類別；configs/hyp.cpu.compat.yaml相較官方hyp.scratch.custom.yaml只有loss_ota由1改0，其餘值只是沿用供後續討論，不代表正式超參數已核准。

CPU另以640×640、batch 1驗收正例與全負例，所有梯度有限、參數確實更新、評估輸出1×25200×10；沒有資料增強、正式DataLoader或epoch流程。正式圖片尺寸、batch、輪數、學習率仍未定案。單次合成步驟時間不能外推完整訓練時長或CPU／MPS效能排名。

MPS已實際參與合成驗收計算，但尚未加入正式訓練入口。若要採MPS正式訓練，還需處理select_device、網格快取搬移、CUDA AMP假設、驗證與存檔等整體路徑；本次不宣稱已完成。CUDA不適用於本機Apple M4。

## 新版PyTorch的權重載入相容性

官方舊checkpoint包含模型物件，這次只對已核對官方來源及固定雜湊的檔案明確使用weights_only=False。未全域關閉PyTorch載入保護。關於新版行為見：https://docs.pytorch.org/docs/2.14/notes/serialization.html。

本專案YOLOv7副本有四處相容修正，保留三個檔案的修改前後雜湊與checkpoint_compat.patch：train.py的兩處官方／訓練checkpoint載入、models/experimental.py的attempt_load、utils/general.py的strip_optimizer。這些入口只應載入官方或本專案自行產生的可信權重。其餘105個上游檔案與原始ZIP保持一致。前一版環境紀錄的「108檔未修改」是修改前歷史狀態。

PASS：實際attempt_load載入、融合模型及64尺寸前向；strip_optimizer只在暫存副本測試，原預訓練權重未改。未改OTA程式或MPS訓練入口，以CPU標準損失作目前基線。完整資料集訓練、資料載入／增強、epoch、resume及最終評估仍待人工標註完成後另行驗收，不宣稱端到端正式訓練已通過。

## 稽核與後續

私密紀錄：reports/private/S4_2026-10-25_pretrained_device_v1/；包含weight_provenance.json、cpu320.json、mps320.json、cpu640_standard.json、checkpoint_compat.patch、compatibility_audit.json、checkpoint_compat_smoke.json及audit.json。保留失敗項目，不把PARTIAL改寫成全部通過。重測程式src/check_pretrained_device.py必須指定新output路徑，沒有下載或自動開始正式訓練的功能；MPS驗收需在GPU可見的本機環境執行。

下一步回到人工標框：先確認人員、三集合工作量與覆核，再另核准CVAT Tasks／Jobs及上傳。正式訓練仍待人工標註、YOLO匯出驗收及超參數確認。本次沒有新增審圖，資料切分、原圖、既有CVAT、Docker與舊YOLO_CVAT不變，未安裝新套件或Git暫存／提交／推送。
