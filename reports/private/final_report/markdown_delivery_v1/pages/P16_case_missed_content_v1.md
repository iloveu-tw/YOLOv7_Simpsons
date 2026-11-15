# 第16頁｜test CVAT40：五位皆未達展示門檻

版本：v1｜預計60秒｜累計21:30–22:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

固定門檻下沒有輸出框，五個主角都未匹配；可觀察畫面條件，但不武斷認定原因。

## 二、可直接放入投影片的內容

- test CVAT40／sample1836；五個人工真值
- conf>0.25下沒有任何模型框，五位皆未匹配
- 可觀察：背影、遠景、模糊；Maggie可見區域小
- Lisa有低信心候選，仍不符合固定展示門檻

## 三、圖片／圖表呈現區域

### 圖16-01｜test CVAT40：五位皆未達展示門檻

![第16頁圖F01：test CVAT40：五位皆未達展示門檻](../figures/P16_case_missed_F01_v1.png)

**圖說：**CVAT40：五位皆未達conf.25展示門檻，不是只有Bart／Maggie；原圖條件不當已證實失敗原因。

[完整圖表規格與數據](../figures/P16_case_missed_figures_v1.md)

## 四、詳細補充說明

人工真值包含Bart、Marge、Maggie、Homer、Lisa。圖中角色背對鏡頭走向夕陽，Maggie由Marge抱著、可見部分較小；這些是原圖目視可見條件，不是已證實的錯誤機制。

conf0.25下模型沒有任何預測框，所以此圖不是只漏Bart和Maggie，而是五位全部未匹配。AP流程保存的較低信心候選中，Lisa有conf約0.00283、IoU約0.8405的框；它與人工框位置接近，但信心遠低於展示門檻。

「有低信心候選」不等於可直接加回固定Recall，也不構成調低test conf的授權。若未來要研究這類場景，應另規劃新資料與開發／驗證協定，不在這批最後測試上反覆挑門檻。

不能從圖中失敗反推人工框應刪除，也不能為了避免分數下降把背影圖移出test。這次保留原來的任務定義和分組，失敗本身是報告應呈現的限制。

## 五、建議版面與圖表位置

保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。

## 六、證據來源

- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

CVAT40：五位皆未達conf.25展示門檻，不是只有Bart／Maggie；原圖條件不當已證實失敗原因。

指圖時明確數出五個真值；低信心Lisa只作補充，不另畫成達標框。

## 八、對應檔案

- [本頁圖表說明](../figures/P16_case_missed_figures_v1.md)
- [本頁口頭講稿](../speeches/P16_case_missed_speech_v1.md)
- [總索引](../README.md)
