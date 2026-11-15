# 第05頁｜實驗協定與評估標準

版本：v1｜預計90秒｜累計04:30–06:00｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

用train學習、val選模，再以固定權重評估test；每個分數都要附上資料版本與評估條件。

## 二、可直接放入投影片的內容

- train：計算損失並更新權重；val：評估、調參與依fitness選最佳EMA
- fitness＝0.1×mAP50＋0.9×mAP50:95
- AP：候選conf0.001、NMS IoU0.6；矩陣：conf0.25、匹配IoU0.45
- Precision看預測可靠度，Recall看找出完整度；AP同時看排序、漏抓與誤報

## 三、圖片／圖表呈現區域

### 圖05-01｜實驗協定與評估標準

![第05頁圖F01：實驗協定與評估標準](../figures/P05_evaluation_protocol_F01_v1.png)

**圖說：**train更新權重、val比較選模、test只評估；AP與矩陣的門檻用途不同。

[完整圖表規格與數據](../figures/P05_evaluation_protocol_figures_v1.md)

## 四、詳細補充說明

Precision＝TP／(TP＋FP)，Recall＝TP／(TP＋FN)。但套用到本專案時，必須說明採哪個評估操作點。正式成績中的P／R是AP流程使用的共同F1操作點，再對類別取平均；不是直接把conf0.25矩陣所有正確框加總除以193。

IoU是預測框與人工真值交集面積除以聯集面積；越高表示位置越貼近。AP50在IoU0.5下評估PR曲線面積；AP50:95平均多個IoU門檻，對框位置更嚴格。mAP是各類AP的平均，本次五類同等納入，不是按角色框數加權。

NMS IoU0.6用於刪減重複預測，矩陣匹配IoU0.45用於把預測配到真值，兩者用途不同。AP候選conf0.001保留較多候選以計算曲線；圖上展示與原始矩陣固定conf0.25。因此低信心候選可能參與AP，卻沒有畫在展示圖。

EMA是訓練中權重的移動平均，驗證與最後測試都使用它；最佳輪依既定fitness選，不能拿單項AP50最高輪取代。seed控制亂數起點，配對實驗用相同seed比較；相同seed不代表跨硬體或排程改動就保證逐位元完全相同。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)
- `AA_preflight`：[來源](../reference/runs/experiments/AA001/preflight.json)
- `test`：[來源](../reference/reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

train更新權重、val比較選模、test只評估；AP與矩陣的門檻用途不同。

若時間不足，保留train／val／test用途、AP50:95與兩套門檻，其餘公式放問答。

## 八、對應檔案

- [本頁圖表說明](../figures/P05_evaluation_protocol_figures_v1.md)
- [本頁口頭講稿](../speeches/P05_evaluation_protocol_speech_v1.md)
- [總索引](../README.md)
