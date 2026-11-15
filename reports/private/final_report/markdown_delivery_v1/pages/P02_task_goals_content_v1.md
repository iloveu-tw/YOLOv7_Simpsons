# 第02頁｜任務目標與辨識挑戰

版本：v1｜預計60秒｜累計00:30–01:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

偵測任務同時要求角色身份正確、位置框得合理，不能只看是否有輸出框。

## 二、可直接放入投影片的內容

- 五類：0 Homer、1 Marge、2 Bart、3 Lisa、4 Maggie
- 輸出：角色類別、外接框與信心分數
- 挑戰：多人、局部遮擋、背影、模糊與角色外觀變化
- 目標：以同條件驗證比較選模，並誠實呈現各角色取捨

## 三、圖片／圖表呈現區域

### 圖02-01｜任務目標與辨識挑戰

![第02頁圖F01：任務目標與辨識挑戰](../figures/P02_task_goals_F01_v1.jpg)

**圖說：**訓練集sample2188人物示例，非模型預測：中央Homer0、左側高藍髮Marge1、右側尖髮Bart2、最右Lisa3、左下嬰兒Maggie4。

[完整圖表規格與數據](../figures/P02_task_goals_figures_v1.md)

## 四、詳細補充說明

影像分類通常回答「這張圖是什麼」，物件偵測還要回答「有哪些目標、各自在哪裡」。一張圖可能同時有數位主角，也可能同一角色重複出現；模型需要輸出多個框，不能以整張圖片只給一個類別。

本專案不把所有黃色人物都標成五類，也不把主角以外的人物視為必須偵測的目標。例如測試展示CVAT38有爺爺，但爺爺不屬於本次五類。類別定義必須先清楚，才談得到漏標或誤報。

我們同時關心整體嚴格AP、Bart的漏抓，以及Maggie的AP與Recall。整體平均提升不代表五位角色一起進步；這也是後續每次保留角色成績表的原因。課程沒有在現有要求中訂最低mAP，不把自行討論的研究目標冒充老師的及格標準。

畫面條件可以被觀察，但不能只因失敗圖是背影，就宣稱背影是經對照證實的唯一原因。

人物位置：左下嬰兒Maggie（ID4）、其後高藍髮Marge（ID1）、中央Homer（ID0）、右側尖髮Bart（ID2）、最右Lisa（ID3）。圖片來自已存在train v5對應原圖sample2188，作角色介紹，不是模型推論成果。原圖原樣複製、SHA一致，沒有裁切、改畫或新推論。


## 五、建議版面與圖表位置

左側保留本頁文字，右側放人物示例與類別對照；圖片不裁掉人物。

## 六、證據來源

- `outline`：[來源](../reference/reports/private/final_report/2026-11-14_outline_review_v1/OUTLINE.md)
- `visual`：[來源](../reference/reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json)
- `AA_preflight`：[來源](../reference/runs/experiments/AA001/preflight.json)
- `characters_image`：[來源](../figures/P02_task_goals_F01_v1.jpg)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

訓練集sample2188人物示例，非模型預測：中央Homer0、左側高藍髮Marge1、右側尖髮Bart2、最右Lisa3、左下嬰兒Maggie4。

若被追問任務邊界，可用爺爺不是五類的例子；不用另外開啟新圖片。

## 八、對應檔案

- [本頁圖表說明](../figures/P02_task_goals_figures_v1.md)
- [本頁口頭講稿](../speeches/P02_task_goals_speech_v1.md)
- [總索引](../README.md)
