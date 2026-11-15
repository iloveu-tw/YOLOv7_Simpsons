# 第13頁圖表說明｜固定AA001 EMA58的選模理由

## 圖表目的

依同版val的整體嚴格AP與誤報取捨固定AA001，不用test再挑候選。

## 圖表本體

![圖13-01](P13_candidate_selection_F01_v1.png)

## 圖說與必要條件

同val v4既有候選比較：AP與矩陣計數分面呈現。兩候選歷史選輪版本不同，非純架構因果。

## 讀圖方式

統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P13_candidate_selection_F01_data_v1.csv](P13_candidate_selection_F01_data_v1.csv)
- [P13_candidate_selection_F01_v1.png](P13_candidate_selection_F01_v1.png)
- [P13_candidate_selection_F01_v1.svg](P13_candidate_selection_F01_v1.svg)

## 來源與限制

- `candidate`：[來源](../reference/reports/private/S4_2026-11-14_AAAQ_val_comparison_v1/summary.json)
- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)
- `AA_val`：[來源](../reference/runs/diagnostics/AA001_val_v4_reeval_2026-11-12_v1/AA001/validation_metrics.json)

可刪減逐框清單，但保留候選歷史選輪規則差異。
