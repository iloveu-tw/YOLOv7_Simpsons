# 第03頁圖表說明｜資料來源、切分與標註版本

## 圖表目的

切分固定，標註採版本保存；圖片數、框數與空標註數是三種不同統計。

## 圖表本體

![圖03-01](P03_dataset_split_F01_v1.png)

## 圖說與必要條件

圖片數、框數、空TXT分圖呈現，各自單位不同；採最新train v5／val v4／test v5。

## 讀圖方式

統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P03_dataset_split_F01_data_v1.csv](P03_dataset_split_F01_data_v1.csv)
- [P03_dataset_split_F01_v1.png](P03_dataset_split_F01_v1.png)
- [P03_dataset_split_F01_v1.svg](P03_dataset_split_F01_v1.svg)

## 來源與限制

- `identity`：[來源](../reference/reports/private/S3_2026-10-29_test_audit_v2/split800_corrected.csv)
- `test_manifest`：[來源](../reference/annotations/exports/test120_yolo_2026-11-14_v5/manifest.json)
- `AA_preflight`：[來源](../reference/runs/experiments/AA001/preflight.json)

雜湊只能核對內容是否相同，不能判斷標註語意一定正確；這部分仍靠人工覆核。
