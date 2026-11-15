# 第11頁圖表說明｜實際架構修改與公平對照

## 圖表目的

我們在RepConv102輸出後接單一SE，新增8192參數；其他尺度與共同起點保持。

## 圖表本體

![圖11-01](P11_se_implementation_F01_v1.png)

## 圖說與必要條件

本組SE接入的前後路徑與驗收要點。原架構AQ直接入P3；AR多一個SE；P4/P5保持。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P11_se_implementation_F01_v1.mmd](P11_se_implementation_F01_v1.mmd)
- [P11_se_implementation_F01_v1.png](P11_se_implementation_F01_v1.png)
- [P11_se_implementation_F01_v1.svg](P11_se_implementation_F01_v1.svg)

## 來源與限制

- `se_code`：[來源](../reference/src/se_p3_runtime.py)
- `SE`：[來源](../reference/reports/private/S4_2026-11-14_SE_third_seed_review_v1/REPORT.md)
- `SE_integration`：[來源](../reference/reports/private/S4_2026-11-14_SE_third_seed_integration_review_v1/REPORT.md)

可在問答補充hook只是接線方式，真正的SE線性層是可訓練參數，不是單純觀察輸出。
