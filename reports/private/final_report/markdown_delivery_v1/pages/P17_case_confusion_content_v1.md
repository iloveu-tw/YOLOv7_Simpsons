# 第17頁｜test CVAT47：Bart的類別競爭

版本：v1｜預計60秒｜累計22:30–23:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

模型同時輸出Homer與Bart框；固定矩陣依IoU配對，不能說完全沒有Bart候選。

## 二、可直接放入投影片的內容

- test CVAT47／sample456；一個Bart人工真值
- Homer預測：conf0.9225、IoU0.9776
- Bart預測：conf0.3205、IoU0.9326
- 矩陣配對為Bart→Homer錯類；另一Bart框為未匹配預測

## 三、圖片／圖表呈現區域

### 圖17-01｜test CVAT47：Bart的類別競爭

![第17頁圖F01：test CVAT47：Bart的類別競爭](../figures/P17_case_confusion_F01_v1.png)

**圖說：**CVAT47：Homer與Bart框同時存在，矩陣按IoU配給Homer，另一Bart框未匹配。

[完整圖表規格與數據](../figures/P17_case_confusion_figures_v1.md)

## 四、詳細補充說明

原圖中Bart位於前景，尖髮可辨識；畫面偏灰、昏暗，臉部表情變形。左側另有人物，不屬五位主角。這些是目視描述，不直接當作錯認的已證實原因。

兩個不同類別的框都通過conf0.25。既有class-aware NMS可保留不同類別的重疊框；此處不是單純沒框，也不是模型完全沒有Bart候選。原始矩陣先依幾何IoU一對一配對，Homer框IoU更高，因此配給Bart真值並記為錯類。

Bart框雖然也有很高重疊，因為真值已被配對，成為未匹配預測。它在矩陣背景欄計入FP，但不是指這個框真的落在空白背景。矩陣規則、AP評估與圖上可見候選應分開說明。

本圖不刪除錯類框、不只顯示較好看的Bart框，也不在test上改成跨類NMS。若未來研究類別競爭，要先定義新的驗證方案與對照，不能看本圖就修改最後評估。

## 五、建議版面與圖表位置

保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。

## 六、證據來源

- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)
- `records_code`：[來源](../reference/src/val_diagnostic_records.py)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

CVAT47：Homer與Bart框同時存在，矩陣按IoU配給Homer，另一Bart框未匹配。

不要把配對規則講成依信心排序；本例Homer的信心與IoU都較高，但矩陣使用IoU。

## 八、對應檔案

- [本頁圖表說明](../figures/P17_case_confusion_figures_v1.md)
- [本頁口頭講稿](../speeches/P17_case_confusion_speech_v1.md)
- [總索引](../README.md)
