# A001｜30 epochs 基準實驗與紀錄規格

2026-10-30最新：A001已完整完成30輪並獨立核對PASS，最佳第30輪。完整結果見 reports/private/S4_2026-10-30_A001_review_v1/REPORT.md；總表已更新，B001僅提案。下方為當時啟動規格與歷史指令，不要重用既有A001目錄。

2026-10-29：新版device-check v4已完成並經獨立核對PASS，A001可由使用者開始，但尚未執行。訓練由使用者執行，Codex 檢查報告並提出下一組建議。舊 3 epochs 試跑保留，不續接其權重。

## 目的與固定設定

建立後續 B／C 組可比較的基準。使用 train560（890 框、60 空標註）與 val120（244 框、12 空標註），test 不參與調參。資料、類別順序及場景分組不變。

|項目|A001 設定|
|---|---|
|設定來源|`configs/A001.json`|
|開始權重|官方 `weights/pretrained/yolov7_training.pt`，非 smoke checkpoint|
|訓練|30 epochs，MPS／FP32，640，train batch1，val batch2，workers0|
|優化|SGD，lr0=0.01，lrf=0.1，loss_ota=0，seed20261029|
|超參數來源|`configs/hyp.cpu.compat.yaml`；檔名是相容設定，裝置仍由入口指定 MPS|
|anchors|保留原九組，停用自動重估；幾何適配 890／890 框通過，不代表模型召回率100%|
|結果目錄|`runs/experiments/A001/`，執行前不得預先建立或覆寫|

## 先驗收新版 GPU，再由使用者開始

本輪校正評估統計並增加紀錄，舊 device-check 雜湊不涵蓋新版。保留舊報告，不放寬版本核對。請在本專案終端先執行：

```bash
python3 src/run_mps_pilot.py --stage device-check --execute --run-dir runs/mps/device_check_2026-10-29_v4
```

預期輸出新目錄的 `report.json`、日誌、程式／資料版本快照及合成驗收 checkpoint。此步是合成資料 GPU 運算，不是正式圖片訓練。驗收須 PASS，包含 FP32 類別權重、GPU 更新、NMS、矩陣方向、記憶體讀值與存讀檢查；失敗先保留目錄並交 Codex 判讀，不執行下一條。

PASS 後才執行正式 A001：

```bash
python3 src/run_mps_pilot.py --stage baseline --execute --device-report runs/mps/device_check_2026-10-29_v4/report.json --run-dir runs/experiments/A001 --epochs 30
```

成功標準：完整30輪、MPS訓練批次及更新紀錄、有限梯度、best／last讀回檢查、逐輪指標及五類驗證結果保存。這是流程完成標準，並非預先承諾準確率。失敗保留 `failed.json` 與已產生成果；不自動 resume，也不覆寫 A001。

## 固定評估協定

- 使用 EMA（指數移動平均）模型驗證；最佳輪次依 YOLOv7 原 fitness 選取，總表取該輪結果，另保留每輪結果。
- AP 候選信心門檻0.001、NMS IoU0.6，`v5_metric=False`，沿用本版 YOLOv7 AP 計算。後續對照組維持一致。
- 混淆矩陣信心門檻0.25、匹配 IoU0.45；列為預測、欄為真值，含背景 FP／FN。另存原始計數 CSV。因門檻不同，矩陣比例不直接等同 AP 協定的 Recall。
- 原 smoke_v3 混淆矩陣存在方向及漏計問題，保留歷史圖，不用於期末報告；原 AP／P／R 走獨立計算，不因該圖問題撤銷。
- 小型 CPU 測試驗證錯類、未匹配、負例、漏檢、重複預測及零 TP 統計；不等於新版 MPS 實測已通過。

## 每次實驗保存內容

|檔案|用途|
|---|---|
|`command.json`、`experiment.json`|執行指令及 A001 規劃值|
|`preflight.json`、`code_snapshot/`|資料／權重 SHA-256、Python／套件、程式版本|
|`opt.yaml`、`hyp.yaml`、`hyp.effective.yaml`|實際選項、輸入超參數及程式縮放後參數|
|`anchors.effective.json`|訓練實際 anchors|
|`epoch_metrics.csv`|每輪 loss、P／R／mAP、學習率、耗時、累積更新數及 MPS 記憶體取樣|
|`validation_epochs/epoch_*.json`|每輪完整精度五類指標及固定評估門檻|
|`weights/best.pt`、`weights/last.pt`|最佳與最後權重，分別核對版本及可讀性|
|曲線、矩陣圖、`confusion_matrix_counts.csv`|圖表與可核對原始矩陣計數；最後一輪圖不冒充最佳輪圖|
|`report.json`／`failed.json`、日誌|成功驗收或失敗原因，不刪除失敗實驗|

MPS 記憶體數值是每10批及最後一批讀取的訓練期間取樣最高值，含 current／driver 兩欄；不是整個程式全程精確峰值，也不以舊 CUDA 的 0G 欄位判斷是否用了 Apple GPU。

## 集中總表與更新

固定入口：`reports/private/training/訓練實驗總表.xlsx`，四頁為「實驗總覽／各角色表現／變更與判讀／參數明細」。總表將成功、失敗、GPU驗收及未開始實驗分開列出；未量測指標留空，不填0假裝結果。B001／C001待依A001結果規劃，不建立空實驗。

資料源為同目錄 `training_registry.json`、`training_registry.csv`。執行結果不會自行改寫Excel；每次由使用者完成運算後，Codex核對原run，再彙整來源並重新產生總表，保留舊版於 `history/`。總表列開始日期、用途、狀態、主要變更、輪數、P／R／mAP、耗時、尺寸、batch、裝置、結果／報告相對路徑及判讀。各角色頁框數是實例數，不是圖片數。

維護入口：`python3 src/training_registry.py` 預設乾跑；加 `--write` 更新 JSON／CSV。Excel產生工具為 `reports/private/training/tools/build_workbook.mjs`，以已備妥 artifact-tool runtime 執行並指定新日期版本，再預覽與讀回驗收。不要直接改原run補成績。

總表路徑以固定入口所在目錄為基準（文字路徑，方便複製對照）；交組員時維持專案目錄層級。歷史 smoke 五類數字來自終端約3位有效數字，正式新實驗保存完整精度JSON。此表是訓練實驗總表，800張圖片明細總表仍另列待辦。

## 本輪界線

Codex只做程式準備、CPU單元測試、資料／anchor幾何檢查與文檔。未代跑GPU、未啟動A001、未新增審圖、未改人工框或原圖、未安裝套件、操作Docker／CVAT、上傳或提交Git。
