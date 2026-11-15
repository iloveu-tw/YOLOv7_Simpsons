# 第14頁圖表說明｜固定模型的test與五角色成績

## 圖表目的

固定AA001在test v5的嚴格AP為68.69%，Bart本批表現良好，Maggie仍為限制。

## 圖表本體

![圖14-01](P14_test_results_F01_v1.png)

## 圖說與必要條件

固定AA001 EMA58、seed20261029、test v5。圖中Recall為AP操作點，與conf.25矩陣分開；全部四分數見同頁表。

## 讀圖方式

統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P14_test_results_F01_data_v1.csv](P14_test_results_F01_data_v1.csv)
- [P14_test_results_F01_v1.png](P14_test_results_F01_v1.png)
- [P14_test_results_F01_v1.svg](P14_test_results_F01_v1.svg)

## 來源與限制

- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)
- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)

完整原始6×6矩陣及計數資料另附；被問時再解釋P／R操作點，避免超時。

## CSV單位補充

本頁CSV的precision／recall／AP50／AP50_95保留0–1原值，作圖時乘100顯示百分比；truth_boxes為整數框數。
