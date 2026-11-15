# 第16頁圖表說明｜test CVAT40：五位皆未達展示門檻

## 圖表目的

固定門檻下沒有輸出框，五個主角都未匹配；可觀察畫面條件，但不武斷認定原因。

## 圖表本體

![圖16-01](P16_case_missed_F01_v1.png)

## 圖說與必要條件

CVAT40：五位皆未達conf.25展示門檻，不是只有Bart／Maggie；原圖條件不當已證實失敗原因。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。

## 可編修檔案與數據

- [P16_case_missed_F01_v1.png](P16_case_missed_F01_v1.png)
- [P16_case_missed_F01_v1.svg](P16_case_missed_F01_v1.svg)

## 來源與限制

- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)

指圖時明確數出五個真值；低信心Lisa只作補充，不另畫成達標框。
