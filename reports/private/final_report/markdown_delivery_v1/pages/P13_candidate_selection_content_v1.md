# 第13頁｜固定AA001 EMA58的選模理由

版本：v1｜預計90秒｜累計17:30–19:00｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

依同版val的整體嚴格AP與誤報取捨固定AA001，不用test再挑候選。

## 二、可直接放入投影片的內容

- 同seed、同val v4：AA001 EMA58嚴格AP67.54%，AQ001 EMA47為65.89%
- AQ在固定矩陣淨多3個Bart正確框，但背景FP29→36、Lisa↔Maggie4→7
- 依整體AP優先目標，使用者確認AA001 EMA58
- 模型、權重SHA及評估門檻在最後test之前固定

## 三、圖片／圖表呈現區域

### 圖13-01｜固定AA001 EMA58的選模理由

![第13頁圖F01：固定AA001 EMA58的選模理由](../figures/P13_candidate_selection_F01_v1.png)

**圖說：**同val v4既有候選比較：AP與矩陣計數分面呈現。兩候選歷史選輪版本不同，非純架構因果。

[完整圖表規格與數據](../figures/P13_candidate_selection_figures_v1.md)

## 四、詳細補充說明

| 候選 | EMA | P | R | AP50 | AP50:95 |
| --- | --- | --- | --- | --- | --- |
| AA001 | 58 | 86.02% | 76.50% | 81.75% | 67.54% |
| AQ001 | 47 | 83.03% | 76.79% | 82.54% | 65.89% |

AA001在原舊val上選出EMA58，之後固定此權重在val v4重評；AQ001則在val v4訓練過程選EMA47。因此表格比較是同版val的既有候選表現，不是完全消除歷史選輪差異的架構因果實驗。AA和AQ本身都是原架構，不能把這張表當SE效果。

逐個Bart真值框對齊後，兩者共同正確38，AQ獨有正確5、AA獨有正確2，共同未正確21；淨多3是框層級匹配變化，不表示新增3張成功圖。CVAT30淨＋2、106淨＋1，48和105各有得失、淨差0。

候選選擇先看整體嚴格AP與誤報，再檢查Bart與Maggie代價。採用AA001不代表它在所有角色、門檻或seed上都優於AQ。經使用者確認後，固定權重SHA與展示conf0.25，再準備test v5。

凍結表示把模型ID、seed、EMA輪次、權重雜湊、資料版本與協定記錄清楚；不是把模型重新訓練，也不是從test分數挑最高。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `candidate`：[來源](../reference/reports/private/S4_2026-11-14_AAAQ_val_comparison_v1/summary.json)
- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)
- `AA_val`：[來源](../reference/runs/diagnostics/AA001_val_v4_reeval_2026-11-12_v1/AA001/validation_metrics.json)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

同val v4既有候選比較：AP與矩陣計數分面呈現。兩候選歷史選輪版本不同，非純架構因果。

可刪減逐框清單，但保留候選歷史選輪規則差異。

## 八、對應檔案

- [本頁圖表說明](../figures/P13_candidate_selection_figures_v1.md)
- [本頁口頭講稿](../speeches/P13_candidate_selection_speech_v1.md)
- [總索引](../README.md)
