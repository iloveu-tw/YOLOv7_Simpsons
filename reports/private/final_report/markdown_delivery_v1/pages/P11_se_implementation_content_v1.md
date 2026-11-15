# 第11頁｜實際架構修改與公平對照

版本：v1｜預計90秒｜累計14:00–15:30｜受眾：廖宏源教授／張翃碩助教／碩一同學

## 一、本頁核心訊息

我們在RepConv102輸出後接單一SE，新增8192參數；其他尺度與共同起點保持。

## 二、可直接放入投影片的內容

- 位置：RepConv102輸出→SE→P3偵測輸入
- SE：256→16→256，兩線性層無bias，共8192參數
- P4／P5與anchors保持，原架構AQ對照SE架構AR
- 同seed、同資料、同超參數、60輪；保存共同起點與新增模組驗收

## 三、圖片／圖表呈現區域

### 圖11-01｜實際架構修改與公平對照

![第11頁圖F01：實際架構修改與公平對照](../figures/P11_se_implementation_F01_v1.png)

**圖說：**本組SE接入的前後路徑與驗收要點。原架構AQ直接入P3；AR多一個SE；P4/P5保持。

[完整圖表規格與數據](../figures/P11_se_implementation_figures_v1.md)

## 四、詳細補充說明

程式以具名模組與forward hook接入既有RepConv102輸出，讓既有層名與共同預訓練權重對應維持。它實際改變前向計算路徑，因此是架構修改；不只是把超參數檔加一行註解。偵測頭仍使用三個尺度，沒有宣稱新增P2或新的偵測頭。

無bias兩層參數為256×16＋16×256＝8192。新增模組的亂數初始化另外隔離，避免消耗原本後續增強的CPU亂數序列。原架構與SE線都從同一官方權重重新開始，不用AA001或先前SE權重續訓。

GPU機械驗收先確認裝置與數值，再做整合驗收，核對SE有有限非零梯度、權重實際更新、位於正確SGD衰減群、EMA以及best／last存讀。這些是模組確實參與訓練的證據，不能取代完整訓練結果。

即使配對條件相同，兩組最後的最佳EMA輪次也可以不同，因為依同一fitness各自選最佳輪；不強制選相同輪，也不只挑最高seed。比較將固定為原架構AQ與SE AR三組，不用AA與AR差距冒充純SE效果。

## 五、建議版面與圖表位置

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 六、證據來源

- `se_code`：[來源](../reference/src/se_p3_runtime.py)
- `SE`：[來源](../reference/reports/private/S4_2026-11-14_SE_third_seed_review_v1/REPORT.md)
- `SE_integration`：[來源](../reference/reports/private/S4_2026-11-14_SE_third_seed_integration_review_v1/REPORT.md)

完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。

## 七、判讀限制

本組SE接入的前後路徑與驗收要點。原架構AQ直接入P3；AR多一個SE；P4/P5保持。

可在問答補充hook只是接線方式，真正的SE線性層是可訓練參數，不是單純觀察輸出。

## 八、對應檔案

- [本頁圖表說明](../figures/P11_se_implementation_figures_v1.md)
- [本頁口頭講稿](../speeches/P11_se_implementation_speech_v1.md)
- [總索引](../README.md)
