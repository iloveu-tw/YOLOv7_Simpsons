# YOLOv7 論文導讀：研讀與報告索引

版本：2026-11-15_v1。狀態：第一版可審閱 Markdown 內容，未口頭彩排，未製作PPT。

## 已確認條件

- 課程：生成式AI概論與應用；題目只要求「與AI有關」。
- 主題：原論文導讀與批判性分析，不是實作或重現報告。
- 個人報告，聽眾已學過CNN（卷積神經網路）。
- 採五章整合版；20–30分鐘含問答。
- 標準路線：講述22分鐘＋問答6分鐘＝28分鐘；另備20分鐘壓縮路線。
- 先交付Markdown內容、圖表／圖片、獨立口頭講稿。
- YOLOv7是物件偵測模型，不稱生成式模型；題目要求不等於教師已個別核准本題。

## 閱讀入口

| 文件 | 用途 |
|---|---|
| [逐頁內容與時間](07_REPORT_OUTLINE_AND_PAGES.md) | 15頁主報告＋5頁備用內容，先看此檔 |
| [口頭講稿與問答](08_SPEAKER_NOTES_AND_QA.md) | 頁碼對應、指圖、轉場及預備答覆 |
| [圖表解說](figures/README.md) | 符號、箭頭、比較對象與適用配置 |
| [來源與主張定位](01_SOURCE_AND_CLAIMS.md) | PDF版本、段落規則、證據與commit |
| [背景與課程定位](02_BACKGROUND_AND_COURSE_FIT.md) | 偵測背景與選題說明 |
| [架構與縮放](03_ARCHITECTURE_AND_SCALING.md) | E-ELAN、梯度、變體與縮放 |
| [訓練技巧](04_TRAINABLE_FREEBIES.md) | 重參數化、雙頭、標籤分配 |
| [實驗與批判](05_EXPERIMENTS_AND_CRITIQUE.md) | 全8表逐項判讀、補充表與限制 |
| [名詞與公式](06_GLOSSARY_AND_FORMULAS.md) | 公式推導與符號 |

## 來源與隔離

本機連結採相對路徑；[主文](sources/YOLOv7_CVPR2023.pdf)為既有PDF的雜湊相同副本，[補充資料](sources/YOLOv7_CVPR2023_supplemental.pdf)為先查無本機副本後取得的CVF官方PDF。因此整份目錄可獨立移交。

官方程式片段由官方GitHub直接取得並固定commit；未拿工作目錄內其他配置代表論文，未執行或匯入模型程式。本報告未使用其他實作專案的資料、影像、標註、權重、配置或成績，也未修改其訓練報告、registry或既有交付目錄。

## 驗收、限制與後續

- 本版包含逐頁內容、圖片、講稿、公式、消融判讀與原文定位。
- 原圖、教學示意、原文、官方實作、分析推論均分開標示。
- 預估時間需實際彩排；未實測訓練、推論或部署速度。
- 來源未完整披露的精度、測時範圍與環境列為待查證，不自行填值。
- 待使用者審閱：內容深度及15頁主報告取捨；修訂另存日期_v2。
- 未安裝套件、訓練、推論、操作Docker／CVAT、提交Git或發布。
- 本輪文件與來源驗收見[sources/delivery_audit.json](sources/delivery_audit.json)；來源及圖片追溯見[sources/source_manifest.json](sources/source_manifest.json)、[sources/figure_manifest.json](sources/figure_manifest.json)。
