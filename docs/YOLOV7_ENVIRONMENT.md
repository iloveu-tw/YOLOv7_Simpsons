# YOLOv7本機環境與安裝驗收｜2026-10-25

## MPS相容程式準備完成，等待使用者GPU驗收｜2026-10-29

使用者已同意優先準備Apple GPU整合。新增src/run_mps_pilot.py及docs/MPS_PILOT.md，預設只讀預檢；帶--execute才由使用者啟動合成device-check或1～3 epochs真實資料smoke。Codex沒有啟動任何GPU模型運算、optimizer更新或正式訓練。

上游必要修改4檔：utils/torch_utils.py加入明確MPS選擇與計時同步；models/yolo.py搬移非buffer grid／stride；train.py區分CUDA與MPS、MPS FP32標準損失、CPU FP32模型存檔、保留optimizer／epoch及真實MPS批次／更新證據；test.py的半精度只限CUDA。保留修改前快照、SHA-256與差異，沒有改原權重或loss_ota算法。configs/yolov7_runtime.yaml仍是歷史CPU基線，未假稱MPS已驗收；MPS入口明確指定mps，不讀該CPU裝置選項。

train560／890框／60空TXT、val120／244框／12空TXT預檢通過。5項CPU／meta不訓練單元測試及6檔Python語法通過；測試只用小型模組，不用原圖或預訓練模型前向，不做optimizer更新。這些不等同真實MPS可用或完整訓練已通過。沒有新增審圖，資料統計、集合與標註未變。

下一步請使用者先執行文件中的device-check，提供runs/mps/device_check_2026-10-29_v1/report.json或failed.json及console.log，Codex判讀後才進真實3 epochs smoke。合成驗收產生的synthetic_roundtrip.pt不能作正式起始權重。smoke須通過同版本device-check報告，從官方原權重重新開始，使用640／batch1／workers0／FP32／loss_ota0／SGD與lr0=0.01、seed20261029，仍屬試跑設定，不是30輪正式A組參數核准；autoanchor在smoke停用，正式方案待確認。

所有run須新目錄；清單、cache與日誌留在run，禁止隱含續跑或覆寫。啟動torch前關閉MPS算子自動fallback，不可用或不支援就停止保留錯誤；資料讀取、增強、繪圖與NumPy指標仍用CPU。無W&B上傳、不下載或安裝、不動CVAT／Docker、原圖、正式標註、舊YOLO_CVAT或Git提交。訓練仍由使用者執行，Codex提供程式及報告判讀。

稽核reports/private/S4_2026-10-29_mps_preparation_v1/，最新入口reports/private/LATEST_MPS_PREPARATION.json。測試集5筆及800張總表後續待辦不變。

## 最新權重與裝置｜2026-10-25，官方訓練權重已驗收，CPU為目前基線

使用者授權完成預訓練權重及裝置確認。weights/pretrained/yolov7_training.pt已由官方v0.1下載，75,628,875 bytes，SHA-256為54c0651ef2d866584f9dcdcbd2a60c9f8fb0ee9e444af3dfd67b8c1e023f75f4；API未提供digest，這是本機完整性基準，不是獨立簽章驗證。80類模型成功轉移555／566項到五類，輸出層新初始化，未訓練成五主角模型。

CPU／MPS均通過320合成正、負例的標準損失、反向、參數更新及原生NMS；MPS需驗證程式搬移快取，尚未整合正式入口。兩者OTA全負例均因寫死cuda:0失敗。選定CPU、FP32、loss_ota=0作目前基線；CPU另通過640／batch 1合成驗收。configs/yolov7_runtime.yaml及hyp.cpu.compat.yaml保存設定；正式學習率、輪數、batch等仍未定案，不宣稱正式訓練流程或效能已驗收。

新版PyTorch載入官方舊checkpoint需明確weights_only=False；本專案YOLOv7副本修正train.py兩處、models/experimental.py與utils/general.py各一處，共3檔4處。來源與修改前後雜湊、差異檔保留，另105檔上游不變。實際官方載入／融合／前向與暫存副本strip_optimizer通過；此類入口只載入可信權重，未設定全域停用保護。原權重不變。

重點：人工標框尚未開始！本次僅用程式生成的數字張量、虛構測試座標及空目標，沒有讀取800張圖片、沒有產生正式標註，記憶體模型做單步更新後丟棄，沒有保存訓練成果。Apple GPU確實參與驗收，但尚未加入正式train.py入口；完整MPS訓練不適用目前基線。

完整說明docs/YOLOV7_PRETRAINED_DEVICE.md，稽核reports/private/S4_2026-10-25_pretrained_device_v1/，重測src/check_pretrained_device.py。下一步回到人工標框安排，先確認三位人員、工作量與覆核，再另核准CVAT任務／上傳；標框及匯出驗收、超參數確認後才正式訓練。未安裝新套件、修改資料／原圖／舊專案／Docker／CVAT或Git提交。下方「未下載權重」「108檔未修改」「僅MPS前向通過」為歷史狀態。

已下載官方主程式、補齊缺少依賴並完成基礎驗收。依使用者選擇沿用既有Python，不建立虛擬環境。這是訓練環境準備，尚未開始正式訓練。

| 項目 | 實際設定 |
|---|---|
| 作業系統／硬體 | macOS 27.0、Apple M4、arm64、24 GiB |
| Python | 3.13.7，既有pyenv環境 |
| 主程式位置 | vendor/yolov7/ |
| 官方來源 | https://github.com/WongKinYiu/yolov7 |
| 固定commit | a207844b1ce82d204ab36d87d496728d3d2348e7 |
| 上游檔案 | 108個逐檔比對官方ZIP一致，未修改；GPL-3.0授權檔保留 |
| PyTorch／torchvision | 2.14.0／0.29.0，原已安裝 |
| NumPy／OpenCV | 2.3.5／5.0.0.93，原已安裝 |
| 新增主要依賴 | TensorBoard 2.20.0、IPython 9.17.1及其缺少依賴，共19個套件 |
| 既有套件版本變更 | 0；protobuf保留5.29.6 |

上游requirements.txt含numpy<1.24及protobuf<4.21.3，不適合直接套用本機Python 3.13；本次沒有執行該舊依賴清單，也沒有降版既有套件。初版pip乾跑會升級protobuf，因此未採用；改採TensorBoard 2.20.0的保留版本方案。此次安裝來源均核對為files.pythonhosted.org。新增套件位於共用Python環境，未建立venv；既有套件快照與新增明細見私密紀錄。

## 驗收結果

- PASS：detect.py、train.py、test.py的--help入口與依賴匯入。
- PASS：官方cfg/training/yolov7.yaml建構五類隨機模型，CPU輸入1×3×64×64，輸出1×252×10且有限值。
- PASS：torchvision CPU NMS；合成目標的ComputeLoss與反向傳播，loss約0.447189、optimizer更新0次。
- PASS：pip check沒有套件依賴衝突；既有套件無版本變更。
- PASS（有限範圍）：沙箱外MPS可用，先通過矩陣運算，再於驗證程式明確搬移head.grid與head.stride後完成相同五類模型的MPS前向。
- 已發現限制：原始模型直接CPU→MPS會因非buffer網格快取留在CPU而報裝置不一致；搬移只在驗證程式處理，未改上游原始碼。官方select_device僅有CPU/CUDA路徑，不能直接將--device mps當成完整可用訓練設定。
- 未驗證：MPS損失／反向／NMS與完整訓練、正式800張資料訓練、完整OTA訓練流程、640尺寸效能與記憶體、預訓練checkpoint載入及YOLO匯出。
- 未下載預訓練權重；新版torch.load對舊式完整物件checkpoint的預設限制仍需在實際使用前驗證。不得將此次隨機模型測試當成已完成權重相容性驗收。

驗證程式src/check_yolov7_environment.py只用合成張量，不讀資料集、不下載權重、不執行optimizer步驟。保留上游torch.meshgrid未指定indexing的棄用警告，不影響本次數值驗收。沙箱內MPS回報False、沙箱外True，已區分環境限制。

## 日常使用

在專案根目錄，可執行以下唯讀入口檢查：

```sh
python3 --version
python3 vendor/yolov7/detect.py --help
python3 vendor/yolov7/train.py --help
python3 vendor/yolov7/test.py --help
python3 -m pip check
```

合成環境重測（輸出名稱需為尚不存在的新檔）：

```sh
PYTHONDONTWRITEBYTECODE=1 python3 src/check_yolov7_environment.py --output reports/private/yolov7_check_new.json
```

加--mps可驗證手動搬移快取後的MPS前向，需在GPU可見的本機終端執行。不要直接使用上游--device mps訓練。

本機相容套件版本記錄為configs/requirements-macos-py313.txt；這是本次實測版本清單，不代表跨平台保證，完整環境快照另存私密紀錄。主程式以下載快照保存，無內嵌Git倉庫，.gitignore已加入/vendor/yolov7/避免大量上游檔案誤納入；未暫存、提交或推送Git。

## 稽核與下一步

私密目錄reports/private/S4_2026-10-25_environment_v1/保存pip乾跑與安裝報告、packages_before.json／packages_after.json、source_provenance.json及smoke_cpu.json／smoke_mps.json。原始ZIP SHA-256為0cd33a78bdecab65dbf2686b5db8f6c2d70439c78ff91773907e1899ca00e38e；逐檔來源雜湊見source_provenance.json。

目前CPU基礎執行環境已驗收，MPS完整訓練尚未驗收。正式訓練前先完成自行標框及匯出驗收，再決定CPU、本機MPS相容性調整或其他GPU環境，並驗證預訓練權重。這次未建立CVAT任務、未上傳或更動Docker、舊YOLO_CVAT、原圖與切分；沒有新增審圖或模型訓練結果。
