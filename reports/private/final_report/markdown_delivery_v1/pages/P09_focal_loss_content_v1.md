# 第09頁｜Focal Loss：動機、實作與初篩結果

版本：v1｜預計120秒｜累計10:30–12:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

降低容易樣本的損失影響是合理動機，但本機兩個Focal設定沒有改善結果。

## 二、可直接放入投影片的內容

- 動機：密集偵測中，容易的背景候選可能主導損失
- 公式：FL＝−αₜ(1−pₜ)^γ log(pₜ)
- gamma0／1／2：嚴格AP68.33／43.75／40.26%
- 同seed初篩後保留gamma0；不推論所有Focal Loss皆無效

## 三、圖片／圖表呈現區域

### 圖09-01｜Focal Loss：動機、實作與初篩結果

![第09頁圖F01：Focal Loss：動機、實作與初篩結果](../figures/P09_focal_loss_F01_v1.png)

**圖說：**同seed20261029、train v5、舊val244框與60輪預算；只支持本gamma1／2方案不採用，不外推Focal普遍無效。

[完整圖表規格與數據](../figures/P09_focal_loss_figures_v1.md)

## 四、詳細補充說明

pₜ是模型給正確答案的機率，γ決定容易樣本被降權的程度。只看調節因子，γ2時pₜ0.9得到0.01，而pₜ0.3得到0.49；容易題的影響降得更多，難題相對重要。αₜ是正負樣本平衡權重，不是直接增加Maggie樣本數，也不會自動修復漏標。

| 實驗 | gamma | 最佳EMA | 嚴格AP |
| --- | --- | --- | --- |
| AA001 | 0 | 58 | 68.33% |
| AJ001 | 1 | 60 | 43.75% |
| AK001 | 2 | 58 | 40.26% |

三組皆seed20261029、train v5、舊val120／244框、60輪預算、官方權重重新開始。AJ001最佳EMA60，AK001最佳EMA58，不能把AK最後60輪的分數替換最佳輪。

本機YOLOv7標準ComputeLoss在gamma>0時，對分類BCE和物件存在BCE兩路包裝FocalLoss，既有預設alpha0.25也啟用。gamma0則不進這個包裝。因此雖然唯一主動輸入變更是fl_gamma，開關前後不只是公式中的一個冪次；實際損失尺度與權重一起受到影響。

這組結果支持在既定方案下保留gamma0。可能涉及學習強度、信心分布與類別區分，但沒有額外對照就不能證明唯一原因。加權後的loss較小也不能解讀成能力變好。原論文主要在RetinaNet研究，本專案不是原文全部條件的重現。

這屬於調整YOLOv7既有損失設定，不算新增偵測層或SE架構修改；報告中分開列出。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `focal`：[來源](../reference/reports/private/S4_2026-11-11_AJAK_review_v1/REPORT.md)
- `literature`：[來源](../reference/reports/private/literature/2026-11-13_v1/SURVEY_%E6%91%98%E8%A6%81%E8%88%87%E5%AF%A6%E9%A9%97%E5%B0%8D%E7%85%A7.md)
- `loss_code`：[來源](../reference/vendor/yolov7/utils/loss.py)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

同seed20261029、train v5、舊val244框與60輪預算；只支持本gamma1／2方案不採用，不外推Focal普遍無效。

可刪減數學例子；若被追問則說明pₜ0.9／0.3與調節因子，避免把機率範例當本模型實測。

## 八、對應檔案

- [本頁圖表說明](../figures/P09_focal_loss_figures_v1.md)
- [本頁口頭講稿](../speeches/P09_focal_loss_speech_v1.md)
- [總索引](../README.md)
