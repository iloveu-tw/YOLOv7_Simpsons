# 第05頁圖表說明｜實驗協定與評估標準

## 圖表目的

用train學習、val選模，再以固定權重評估test；每個分數都要附上資料版本與評估條件。

## 圖表本體

![圖05-01](P05_evaluation_protocol_F01_v1.png)

## 圖說與必要條件

train更新權重、val比較選模、test只評估；AP與矩陣的門檻用途不同。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P05_evaluation_protocol_F01_v1.mmd](P05_evaluation_protocol_F01_v1.mmd)
- [P05_evaluation_protocol_F01_v1.png](P05_evaluation_protocol_F01_v1.png)
- [P05_evaluation_protocol_F01_v1.svg](P05_evaluation_protocol_F01_v1.svg)

## 來源與限制

- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)
- `AA_preflight`：[來源](../reference/runs/experiments/AA001/preflight.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)

若時間不足，保留train／val／test用途、AP50:95與兩套門檻，其餘公式放問答。
