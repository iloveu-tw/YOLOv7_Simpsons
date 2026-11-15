# 第09頁圖表說明｜Focal Loss：動機、實作與初篩結果

## 圖表目的

降低容易樣本的損失影響是合理動機，但本機兩個Focal設定沒有改善結果。

## 圖表本體

![圖09-01](P09_focal_loss_F01_v1.png)

## 圖說與必要條件

同seed20261029、train v5、舊val244框與60輪預算；只支持本gamma1／2方案不採用，不外推Focal普遍無效。

## 讀圖方式

統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P09_focal_loss_F01_data_v1.csv](P09_focal_loss_F01_data_v1.csv)
- [P09_focal_loss_F01_v1.png](P09_focal_loss_F01_v1.png)
- [P09_focal_loss_F01_v1.svg](P09_focal_loss_F01_v1.svg)

## 來源與限制

- `focal`：[來源](../reference/reports/private/S4_2026-11-11_AJAK_review_v1/REPORT.md)
- `literature`：[來源](../reference/reports/private/literature/2026-11-13_v1/SURVEY_%E6%91%98%E8%A6%81%E8%88%87%E5%AF%A6%E9%A9%97%E5%B0%8D%E7%85%A7.md)
- `loss_code`：[來源](../reference/vendor/yolov7/utils/loss.py)

可刪減數學例子；若被追問則說明pₜ0.9／0.3與調節因子，避免把機率範例當本模型實測。
