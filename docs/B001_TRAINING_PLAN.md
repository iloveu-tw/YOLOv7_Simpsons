# B001｜60輪比較實驗操作與驗收

## B001完成結案與Bart既有證據分析｜2026-10-30（目前有效）

B001完整完成60輪，33,600個MPS訓練batch／625次更新，最佳第58輪EMA。P87.86%／R72.81%／mAP50 79.29%／mAP50:95 63.32%，較A001最佳30輪嚴格mAP增加6.70個百分點。Maggie改善、Lisa↔Maggie錯類由14降至3；Bart Recall仍57.58%，其他三類Recall下降，不能宣稱全面改善。第60輪為77.80%／62.62%，不拿最後輪代替最佳輪。

36份程式／快照、11套件、680組資料與歸檔、60輪CSV／JSON／244真值矩陣、best／last雜湊與CRC核對通過，輸入hyp、effective hyp及anchors與A001一致。權重MPS讀回沿用使用者執行時PASS，Codex沒有重跑模型。B001程式176.02分／鐘錶250.50分（16:32:55～20:43:25），兩種時間差距原因未確認，不宣稱防休眠已排除或60輪更省時。

固定總表reports/private/training/訓練實驗總表.xlsx更新六頁，10筆紀錄／15筆角色成績／606筆參數／90筆逐輪／12列矩陣，正式完成數2；5,231個來源儲存格讀回、公式與版面驗收通過。舊版保留history，新版本2026-10-30_v4。總表矩陣取A001第30輪與B001最佳第58輪。configs/A001.json與B001.json保留原規劃狀態快照，完成狀態以實際run及總表為準，不改動受GPU驗收追蹤的設定。

完整結案reports/private/S4_2026-10-30_B001_review_v1/REPORT.md，summary.json／audit.json／delivery_audit.json與可重跑analyze_b001.py。Bart證據BART_EVIDENCE.md：val66真值中39同類匹配、25未匹配、2判Lisa；現有全val逐框預測未保存，無法定位最佳輪漏抓的sample_id。既有框尺寸統計顯示Bart的val框面積中位數較train小，僅是待查線索，不當原因。本輪沒有新增審圖、身份或框位稽核。

下一步先準備B001最佳58輪EMA的val120逐圖診斷方案與程式，由使用者執行，Codex再分析漏抓／錯類／背景誤報，之後討論是否C001或固定模型做最終評估。此診斷入口尚未實作；C001尚未提案／建立／啟動。目前不用執行新GPU命令，不重跑B001或v5。test不參與調參，正式labels/test匯入另確認；800張圖片明細仍待辦。

原圖、人工框、原權重、A001／B001／v5舊run、訓練入口與YOLO_CVAT維持不動，未安裝、建立虛擬環境、操作CVAT／Docker、上傳或提交Git。以下「B001執行中／尚未開始」為歷史，已由本節取代。

2026-10-30後續現場：使用者已啟動B001，日誌觀察到第1輪（0/59）至少64/560批，尚無完成／失敗報告。請讓現有訓練繼續，不再執行啟動命令。總表v3為此次啟動前快照，B001成績保持空白，待完成後分析。

## B001新版GPU v5已通過，可由使用者開始60輪｜2026-10-30（目前有效）

使用者的device_check_2026-10-30_v5已於16:26:12至16:26:41完成PASS，約29秒；MPS FP32／fallback0，2次合成更新、正式圖片0次，新增逐輪矩陣輸出及存讀通過。Codex唯讀核對36份程式／設定與快照、11套件、Python環境、680組資料及官方權重一致，未重跑模型。再次執行同一GPU驗收命令遭「禁止覆寫」擋下是既有目錄保護，不代表原v5失敗；不刪除、不重跑、不需v6。

目前可直接由使用者依docs/B001_TRAINING_PLAN.md執行B001 60輪，device-report使用v5/report.json；不需等待總表／文書更新。訓練入口、vendor、hyp及B001設定沒有改動。總表10筆紀錄／10筆角色成績／539筆參數，六頁結構保留；B001未量測成績留空，交付時狀態為可開始。新版本2026-10-30_v3保留history。B001若已由使用者啟動，以run實際日誌為準，不重複執行。

核對報告reports/private/S4_2026-10-30_device_v5_review_v1/REPORT.md及audit.json。完成或失敗後Codex再核對B001報告，更新最佳EMA比較與總表。未使用test、未新增審圖、未代跑GPU或optimizer、未改原圖／人工框／舊run／原權重／YOLO_CVAT，未安裝、操作CVAT／Docker、上傳或提交Git。下方「待新版GPU驗收」為歷史內容。

2026-10-30：使用者已確認實作。程式與獨立設定已備妥；新版GPU驗收、B001訓練均尚未執行。由使用者運算，Codex核對報告與判讀。下列命令在專案根目錄執行，使用既有Python，不安裝套件或建立虛擬環境。

## 固定方案

相對已完成的A001，唯一主動訓練變更是總epochs30→60。從相同官方`weights/pretrained/yolov7_training.pt`重新開始，`resume=False`。60輪會拉長cosine學習率排程，因此不保證前30輪與A001相同，也不保證改善。

維持train560／890框／60空TXT、val120／244框／12空TXT，類別0–4為Homer／Marge／Bart／Lisa／Maggie。場景分組及1194／2393同集合不變，test封存且不匯入labels/test。

維持MPS／FP32、640、train batch1／val batch2、workers0、SGD、lr0=0.01、lrf=0.1、warmup_epochs=3、loss_ota=0、seed=20261029、原anchors及停用自動重估。增強與其餘輸入hyp全部沿用A001。**輸入為`configs/hyp.cpu.compat.yaml`，不能改用`hyp.effective.yaml`。** A001輸入cls=0.3，程式縮放後cls=0.01875；重複縮放會改變實驗。

## 1. 不啟動模型的資料乾跑

目的：確認B001固定60輪、A001實際選項與輸入hyp、官方權重與680組train／val資料版本一致。此命令沒有`--execute`，不載入torch或模型，不建立run。

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment B001 --epochs 60
```

預期終端顯示`PASS_PREFLIGHT_ONLY`、`planned_epochs: 60`、`training_started: false`及上述資料筆數。Codex已完成此項；如本機有改動，可在GPU驗收前再查一次。資料乾跑核對檔案結構及版本，不是重新審圖或重做標註稽核。

## 2. 新版GPU合成驗收（v5已完成，下列指令僅保留紀錄）

目的：實測新版入口與逐輪矩陣保存路徑。修改了受追蹤入口、驗證紀錄程式並新增B001設定，歷史v4雜湊已不符合；不得修改v4或放寬檢查。

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage device-check --experiment B001 --execute --run-dir runs/mps/device_check_2026-10-30_v5
```

預期新目錄含`preflight.json`、`code_snapshot/`、`command.json`、`console.log`、`synthetic_validation.json`、合成checkpoint及`report.json`。包含2次合成optimizer更新，正式圖片更新0次；合成分數不當辨識成績，合成checkpoint不作訓練起點。

驗收須`status=PASS`、MPS／FP32、fallback=0，正負例更新、有限梯度、類別權重、原生NMS、矩陣方向與逐輪原始計數輸出、存讀皆通過。**先將此目錄的report.json與console.log交Codex核對，再執行第3步。** 若出現failed.json或錯誤，保留全部目錄並停止，不重用／刪除目錄，不自動改CPU。

## 3. GPU報告經Codex核對後，由使用者執行B001

目的：完成獨立的60輪完整方案。入口會比對GPU報告的程式／設定雜湊、套件、Python環境、權重及資料；不同即停止。

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_mps_pilot.py --stage baseline --experiment B001 --epochs 60 --execute --device-report runs/mps/device_check_2026-10-30_v5/report.json --run-dir runs/experiments/B001
```

不要預先建立`runs/experiments/B001`。已有目錄、路徑不符、符號連結、輪數不符均拒絕，不會隱含續訓。中斷或失敗保留failed.json及已有產物，由Codex判讀後再另議新版本；不要反覆執行同一命令。

## 產物與完成標準

- 完整60輪，last內epoch=59、33,600個MPS訓練batch、實際optimizer更新數大於0，有限梯度、骨幹參數相對起始權重改變、best／last的EMA讀回MPS通過。不預填或倍增推算optimizer更新數。
- `experiment.json`、`command.json`、`preflight.json`與36份程式／設定快照，保留資料、官方權重與程式SHA-256、Python與套件版本。
- `opt.yaml`、輸入`hyp.yaml`、縮放後`hyp.effective.yaml`、`anchors.effective.json`。B001結束時再比對兩份hyp及實際anchors與A001相同。
- `epoch_metrics.csv`的60輪loss、P／R／mAP、學習率、程式秒數、累計更新與MPS取樣記憶體；`validation_epochs/epoch_000.json`至`epoch_059.json`保存五類完整精度成績及每輪原始矩陣。
- `weights/best.pt`／`last.pt`、訓練曲線與最後輪矩陣。`best_validation/metrics.json`、`confusion_matrix_counts.csv`、`confusion_matrix.png`明確屬於最佳輪。最佳矩陣從既有該輪計數繪出，不額外推論；原始矩陣列為預測、欄為真值，五類真值總數244。
- `report.json`或`failed.json`與`console.log`。成功報告並列程式`seconds`、台灣時區開始／結束時間及`wall_seconds`，不假設兩種計時相同。取樣記憶體不當全程精確峰值。

完成標準不含分數必須提升。MPS不可用或算子不支援即停止，不自動退回CPU，不重估anchors或修改學習率、batch、尺寸、loss與增強。

## 完成後由Codex分析

提供`runs/experiments/B001/report.json`與`console.log`的位置即可；檔案留在本專案，不必壓縮或上傳。失敗則提供failed.json與日誌。

同一val120與EMA、AP候選conf=0.001／NMS IoU=0.6／v5_metric=False，依原fitness=0.1×mAP50+0.9×mAP50:95選各組最佳權重。主要比較mAP50:95，兼看mAP50、Bart Recall、Maggie AP／Recall、Lisa↔Maggie混淆與時間成本。矩陣conf=0.25／匹配IoU=0.45，不能與AP協定Recall直接混算。

Codex核對逐輪資料、最佳輪、原始矩陣、程式／資料／權重版本與日誌，再更新六頁固定總表及JSON／CSV，保留history、新版本並讀回與預覽。B001尚未執行的成績留空；test不參與調參或選模型。單一seed的小幅差異僅作初步證據。
