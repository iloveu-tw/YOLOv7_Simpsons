# 第17頁圖表說明｜test CVAT47：Bart的類別競爭

## 圖表目的

模型同時輸出Homer與Bart框；固定矩陣依IoU配對，不能說完全沒有Bart候選。

## 圖表本體

![圖17-01](P17_case_confusion_F01_v1.png)

## 圖說與必要條件

CVAT47：Homer與Bart框同時存在，矩陣按IoU配給Homer，另一Bart框未匹配。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。

## 可編修檔案與數據

- [P17_case_confusion_F01_v1.png](P17_case_confusion_F01_v1.png)
- [P17_case_confusion_F01_v1.svg](P17_case_confusion_F01_v1.svg)

## 來源與限制

- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)
- `records_code`：[來源](../reference/src/val_diagnostic_records.py)

不要把配對規則講成依信心排序；本例Homer的信心與IoU都較高，但矩陣使用IoU。
