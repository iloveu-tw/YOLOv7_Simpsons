# B001最佳第58輪：val120逐圖診斷

## B001最佳58輪val120診斷完成與判讀｜2026-10-30（目前有效）

使用者完成val120診斷，21.96秒，MPS FP32／fallback0、optimizer0。120圖／244真值／2733個NMS後候選核對通過；成績與B001最佳58輪逐值相同，矩陣差異全0。Codex唯讀核對39份程式／設定與快照、680組資料，並以NumPy獨立重建120圖匹配與244個來源真值列，沒有重跑模型。

新發現：Bart66真值中39正確、25未匹配、2錯類；25個未匹配中22個（88%）集中801／180兩張，同屬既定SG_0180／LG_0180且都在val。兩圖多實例、小尺寸與遮擋並存，不是22張獨立漏抓圖片；其餘漏抓2299／1368／1374，錯類617／2326皆判成Lisa。17個未匹配沒有IoU>0.45的Bart候選，8個只有低信心候選（最高約0.16%～5.75%），不能只靠調低顯示門檻解釋或改善。

固定矩陣下Lisa正確23→28、未匹配4→3，與AP程序操作點Recall下降不矛盾；P／R取平均F1最高操作點，不等於conf0.25。Homer／Marge在固定門檻下有取捨。沒有A001逐圖預測，不能直接判定每個錯誤的前後轉移。

本批／本診斷累計目視去重7／7張，Homer／Marge／Bart／Lisa／Maggie圖片數5／4／7／3／2，任一7、至少兩類6、五類1，身份／同框待確認0／0；角色統計沿用已確認身份與人工框。val既有去重累計仍120，65／38／45／32／18，任一108、至少兩類49、五類6，待確認0／0，重看不加總。其餘113張只核對數值，未宣稱全val目視重驗。

完整REPORT.md、summary.json、audit.json、bart_cases.csv與分析程式位於reports/private/S4_2026-10-30_val_diagnostic_review_v1/。另記錄既有原尺寸座標還原取整比例的小差異（最大約3.109像素），按原流程重建來源列後殘差<0.000137；不改座標／評估程式或重算正式分數。

下一步先討論針對小尺寸／遮擋／局部外觀的單一變更C001提案，或決定固定B001候選；尚未決定C001參數、實作或啟動，不直接再加輪數。原診斷與訓練run、權重、人工框、切分、原圖、六頁總表與YOLO_CVAT不變；診斷不新增訓練成績。test未使用，正式labels/test匯入與最終評估另確認，800張圖片明細仍待辦。此輪未安裝、操作CVAT／Docker、上傳或Git提交；下方待診斷為歷史。

## 逐圖診斷GPU驗收已核對PASS，可執行val120｜2026-10-30（目前有效）

使用者完成B001_val_device_2026-10-30_v1，14.03秒、MPS FP32／fallback0、2張64×64合成圖片、1個真值，optimizer0／正式圖片0。Codex唯讀核對39份程式／設定與快照、診斷指紋、680組資料、權重與逐圖JSONL／CSV／矩陣一致。合成mAP0不是B001成績；完整val120重現尚未執行。

下一步由使用者執行docs/B001_VAL_DIAGNOSTIC.md第3步，輸出runs/diagnostics/B001_val_best58_2026-10-30_v1；不需重跑合成驗收，不需等待文書更新。完成／失敗後Codex核對重現、Bart漏抓與其他類別退步。新舊程式與設定未改，總表仍B001結案版；test／C001不使用。驗收報告reports/private/S4_2026-10-30_val_diagnostic_device_review_v1/REPORT.md及audit.json。下方新GPU待驗收為歷史。

2026-10-30：獨立程式與不啟動模型測試已準備。新入口的GPU合成驗收與完整val推論尚未執行，均由使用者操作。這是既有權重的驗證診斷，不是C001，不做訓練或optimizer更新。

## 目的與固定條件

找出Bart漏抓在哪張圖片、哪個真值框，並記錄錯類、背景誤報及低信心候選線索，兼看其他三類Recall下降。既有類別總表與矩陣不能定位全部漏抓。

固定B001第58輪`weights/best.pt`中的EMA，權重SHA-256為`669c037c461b1662ddf7ecf95bf7dcc59bd6065e3643fefa3c031cabb5ddf991`。使用val120／244真值／12空TXT、640、batch2、workers0、rect=True、pad0.5、MPS FP32／fallback0。AP候選conf0.001、NMS IoU0.6、v5_metric=False；矩陣conf0.25／匹配IoU0.45，列預測、欄真值。

入口`src/diagnose_b001_val.py`、紀錄模組`src/val_diagnostic_records.py`、固定設定`configs/B001_VAL_DIAGNOSTIC.json`。不改既有訓練入口、vendor或A001／B001設定；不融合模型、不拿last取代best、不修改框或切分、不匯入labels/test、不使用test。

## 1. 不啟動模型乾跑

在專案根目錄執行：

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_b001_val.py --stage diagnose
```

預期`PASS_PREFLIGHT_ONLY`、`model_loaded=false`，固定val120／244框及第58輪EMA。沒有`--execute`就不import torch、不建立run或cache。Codex已完成實際乾跑，並執行12項CPU固定假框／假輸出測試，不載入YOLO或checkpoint。

## 2. 先由使用者驗收新紀錄流程

歷史v5仍是原核心版本的GPU證據，但不涵蓋新入口／紀錄模組。因此使用獨立合成推論驗收；本次沒有optimizer或權重更新，不需重跑訓練用v5。

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_b001_val.py --stage device-check --execute --run-dir runs/diagnostics/B001_val_device_2026-10-30_v1
```

這一步會載入已固定的B001最佳EMA，用2張64×64合成圖片（1張含合成真值、1張空真值）驗收GPU前向、原NMS、旁錄、座標還原、矩陣及CSV存檔。正式圖片推論0張、optimizer更新0次。合成分數不是辨識品質。

預期新目錄有`report.json`且status=PASS、MPS／FP32／fallback0、`formal_images_evaluated=0`、`optimizer_updates=0`，並有日誌、39份核心與新程式／設定快照、指紋、合成逐圖JSONL及CSV。

**完成後先告訴Codex，由Codex核對report.json與console.log；確認通過後再執行第3步。** 出錯則保留failed.json與整個目錄，不刪除或重用，不改CPU、不放寬版本檢查。

## 3. val120診斷已完成（以下保留原指令，勿重跑）

```bash
/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/diagnose_b001_val.py --stage diagnose --execute --device-report runs/diagnostics/B001_val_device_2026-10-30_v1/report.json --run-dir runs/diagnostics/B001_val_best58_2026-10-30_v1
```

必須用全新目錄。入口嚴格比對新診斷指紋，涵蓋核心36份程式／設定、新增3份程式／設定、環境、套件、資料、來源報告及權重雜湊。不能提供歷史v5冒充新版驗收；任一受核對內容變更需重新驗收。

資料清單與新cache只寫入本次run；不讀舊pickle cache，不寫原圖／人工框／舊run。沒有增強、梯度回傳、模型存檔或optimizer。AP與匹配使用相同NMS輸出，旁錄不改動原預測或AP流程；不計算新的驗證loss，不能把未計算的loss當0改善。

## 預期產物

|檔案|用途|
|---|---|
|`preflight.json`／`code_snapshot/`／`command.json`|資料、環境、權重與版本追溯|
|`data.yaml`／`val_images.txt`／新cache|本次val讀取清單；不含test|
|`per_image.jsonl`|每張sample_id、原圖相對路徑、尺寸、真值／預測、匹配索引與原始矩陣，逐張flush，失敗仍保留已寫資料|
|`truth_matches.csv`|每個真值的label_row、類別、原尺寸xyxy、匹配／錯類／未匹配與候選線索|
|`predictions.csv`|AP候選conf0.001經NMS後的預測、信心、框位；另標記是否低於矩陣門檻或背景誤報|
|`bart_truth_errors.csv`|Bart未匹配與錯類真值，成功重現時預期25個未匹配＋2個錯類|
|`background_false_positives.csv`|固定矩陣門檻下未匹配預測，成功重現時預期26筆|
|`validation_metrics.json`|本次完整精度五類成績與原始矩陣|
|`report.json`或`failed.json`／`console.log`|成功、差異或失敗原因，以及兩種時間|

這些CSV／JSON是診斷紀錄，不是新人工標註，也不輸出可直接匯入訓練的YOLO TXT。本階段先保存資料，沒有自動新增人工作答或覆寫標註。

## 驗收與判讀限制

- 120張唯一sample_id、244真值，旁錄加總的6×6矩陣必須與原驗證函式完全相同。
- 再與B001最佳第58輪比較：矩陣逐格相同；整體與五類P／R／AP絕對誤差均不超過1e-6。只有兩者通過才為PASS。
- 若不同，仍保存完整成果，status為`REPRODUCTION_MISMATCH`且結束碼2；不冒充PASS、不調門檻消除差異，由Codex先查版本、批次或數值條件。
- `candidate_hint`只描述既有NMS候選：低信心、重疊不足或一對一競爭等，不是已確認的漏抓原因。門檻低於0.001或NMS前被抑制的候選不在紀錄中，不能說模型完全沒有看到人物。
- 需由後續人工檢視判斷遮擋、姿態、照片人物等情境；本輪準備沒有新增審圖，不預先標注原因。
- 正式矩陣conf0.25與AP操作點不同，不能直接混算Recall。診斷結果不新增成訓練實驗成績、不覆寫B001總表原成績。

完成或失敗後告訴Codex即可，檔案留在本機，不需壓縮或上傳。Codex核對後再按錯誤類型與框尺寸分析Bart及其他角色，再討論C001或固定模型；test保持封存。
