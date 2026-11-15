# 第06頁｜YOLOv7與本機執行設定

版本：v1｜預計60秒｜累計06:00–07:00｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

我們使用YOLOv7官方預訓練起點進行五類遷移學習，並在本機MPS／FP32執行。

## 二、可直接放入投影片的內容

- YOLOv7：單階段物件偵測；特徵抽取、融合與多尺度預測
- 起點：官方yolov7_training.pt，不接前一實驗best／last續訓
- 平台：Apple Silicon Mac mini M4；Python3.13.7、MPS／FP32
- 先做CPU乾跑與合成GPU驗收；資料／程式變動重新檢查指紋

## 三、圖片／圖表呈現區域

### 圖06-01｜YOLOv7與本機執行設定

![第06頁圖F01：YOLOv7與本機執行設定](../figures/P06_yolov7_platform_F01_v1.png)

**圖說：**簡化YOLOv7使用流程與本機執行條件，非原論文所有模型變體的完整架構圖。

[完整圖表規格與數據](../figures/P06_yolov7_platform_figures_v1.md)

## 四、詳細補充說明

YOLOv7原論文研究架構與訓練設計，包括E-ELAN與其他bag-of-freebies方法。本專案沿用官方模型與權重進行遷移學習，沒有從零重現論文所有變體或訓練方法。標準訓練使用loss_ota=0，也不能因此宣稱原文全部標籤分配方法均啟用。

簡化看，模型先抽取影像特徵，再融合不同尺度訊息，最後預測各位置的框、物件存在與類別。多尺度輸出有助於處理不同大小目標，但單一P3輸出與小目標的關聯，不能直接當成本次SE必然改善Maggie的證明。

MPS讓Apple Silicon GPU執行張量運算，FP32是本專案固定精度。正式入口不自動退CPU；GPU驗收以合成正／空例核對裝置、數值、EMA與存讀，PASS只適用於當時指紋，不是模型準確率證據。

官方COCO分數、論文V100速度與本地Simpsons成績的資料、硬體及量測範圍不同，不直接排名。本次test約22.58秒包含載入與輸出，不換算為純模型FPS。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `literature`：[來源](../reference/reports/private/literature/2026-11-13_v1/SURVEY_%E6%91%98%E8%A6%81%E8%88%87%E5%AF%A6%E9%A9%97%E5%B0%8D%E7%85%A7.md)
- `AA_preflight`：[來源](../reference/runs/experiments/AA001/preflight.json)
- `test_config`：[來源](../reference/configs/AA001_FINAL_TEST_V5.json)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

簡化YOLOv7使用流程與本機執行條件，非原論文所有模型變體的完整架構圖。

YOLOv7論文以CVPR2023會議版引用；本組修改集中於後面SE頁，不把既有架構當原創。

## 八、對應檔案

- [本頁圖表說明](../figures/P06_yolov7_platform_figures_v1.md)
- [本頁口頭講稿](../speeches/P06_yolov7_platform_speech_v1.md)
- [總索引](../README.md)
