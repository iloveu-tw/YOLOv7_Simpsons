# 第15頁圖表說明｜test CVAT38：五位都抓到，仍有重複框

## 圖表目的

成功案例也應保留錯誤：五位主角都正確，但Maggie多了一個重複預測。

## 圖表本體

![圖15-01](P15_case_success_F01_v1.png)

## 圖說與必要條件

CVAT38：五位正確，但Maggie多一個conf.2545的重複框；不能稱完全零錯誤。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。

## 可編修檔案與數據

- [P15_case_success_F01_v1.png](P15_case_success_F01_v1.png)
- [P15_case_success_F01_v1.svg](P15_case_success_F01_v1.svg)

## 來源與限制

- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)

指圖順序：先說五個正確，再指出左側Maggie重複框，最後交代爺爺不是五類。
