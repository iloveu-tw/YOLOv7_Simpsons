# 第10頁圖表說明｜SE注意力：調整特徵通道的相對影響

## 圖表目的

SE根據目前輸入產生通道權重，再乘回特徵；它不是直接標出人物位置的遮罩。

## 圖表本體

![圖10-01](P10_se_principle_F01_v1.png)

## 圖說與必要條件

SE全域摘要與通道乘回；箭頭表示計算順序，通道不是人物身份，也不是空間遮罩。

## 讀圖方式

流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P10_se_principle_F01_v1.mmd](P10_se_principle_F01_v1.mmd)
- [P10_se_principle_F01_v1.png](P10_se_principle_F01_v1.png)
- [P10_se_principle_F01_v1.svg](P10_se_principle_F01_v1.svg)

## 來源與限制

- `literature`：[來源](../reference/reports/private/literature/2026-11-13_v1/SURVEY_%E6%91%98%E8%A6%81%E8%88%87%E5%AF%A6%E9%A9%97%E5%B0%8D%E7%85%A7.md)
- `se_code`：[來源](../reference/src/se_p3_runtime.py)

公式可作詳細補充，不必逐個念符號；主講保留摘要→產生權重→乘回三步。
