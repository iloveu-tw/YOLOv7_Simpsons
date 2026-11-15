# 第07頁｜超參數研究總覽與比較方式

版本：v1｜預計90秒｜累計07:00–08:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

完整實驗留在總表，主報告挑能解釋決策的對照，並區分調參與架構修改。

## 二、可直接放入投影片的內容

- 比較方向：輪數／尺寸、學習率與最佳化、損失權重、資料增強與配對門檻
- 主講cls三seed、Focal初篩與SE三seed，不逐筆念61次正式訓練
- 每次記錄主動變更、固定條件、資料版本與最佳EMA
- 總表121筆不等於121次訓練；68個說明條目也不等於68個參數都已實測

## 三、圖片／圖表呈現區域

### 圖07-01｜超參數研究總覽與比較方式

![第07頁圖F01：超參數研究總覽與比較方式](../figures/P07_tuning_overview_F01_v1.png)

**圖說：**研究方向分類；不表示圖中每項都已單獨完整實測，狀態仍以registry為準。

[完整圖表規格與數據](../figures/P07_tuning_overview_figures_v1.md)

## 四、詳細補充說明

超參數決定模型怎麼學習，不是模型自己學出的權重。lr0是初始學習率、momentum控制更新的慣性、weight_decay對權重施加衰減；cls／obj／box調整分類、物件存在與位置損失的相對比重。尺寸改變輸入細節及運算成本，資料增強改變訓練時看到的樣本樣貌。

完整歷史包含多階段資料與設定，不適合把所有最高分直接排成單一公平排行榜。資料版本改變後，候選需要在同一份val上重評；而重評只固定權重測量，不代表重新訓練。

單項變更是指唯一主動修改的輸入設定，不代表訓練中的所有衍生量都不變。例如總epochs加倍也會改變cosine排程；gamma從0打開Focal包裝，也帶入既有alpha。比較時必須交代這些機制，避免把分數差簡化成單一因果。

目前61次正式訓練、121筆registry；角色觀測64次包含61次訓練與3次固定重評。test另存S5，不混進val選模排名。接下來選cls說明正向採用依據，再介紹Focal與SE的負結果。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `registry`：[來源](../reference/reports/private/training/training_registry.json)
- `hyperparameter_guide`：[來源](../reference/reports/private/training/hyperparameter_guide.json)
- `AA_repeats`：[來源](../reference/reports/private/S4_2026-11-08_AA_repeats_review_v1/REPORT.md)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

研究方向分類；不表示圖中每項都已單獨完整實測，狀態仍以registry為準。

完整參數解釋與所有成績在原有兩Excel；主頁不重複輸出所有68個說明條目。

## 八、對應檔案

- [本頁圖表說明](../figures/P07_tuning_overview_figures_v1.md)
- [本頁口頭講稿](../speeches/P07_tuning_overview_speech_v1.md)
- [總索引](../README.md)
