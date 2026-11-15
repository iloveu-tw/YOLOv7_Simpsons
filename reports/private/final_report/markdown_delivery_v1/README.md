# 30分鐘期末報告｜20頁Markdown、獨立圖表與講稿 v1

本套初稿已完成來源、結構與連結驗收，供使用者逐頁審閱；不是已排練定稿，不含PPT。原20頁順序與內容保留，每頁加入直接可見的圖片／圖表區域。

受眾：廖宏源教授、張翃碩助教、碩一同學。27分鐘主講＋3分鐘問答／緩衝。

| 頁 | 主題 | 預算 | 累計 | 內容 | 圖表 | 講稿 |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | YOLOv7辛普森家庭五角色偵測 | 30秒 | 00:00–00:30 | [內容](pages/P01_cover_content_v1.md) | [圖表](figures/P01_cover_figures_v1.md) | [講稿](speeches/P01_cover_speech_v1.md) |
| 02 | 任務目標與辨識挑戰 | 60秒 | 00:30–01:30 | [內容](pages/P02_task_goals_content_v1.md) | [圖表](figures/P02_task_goals_figures_v1.md) | [講稿](speeches/P02_task_goals_speech_v1.md) |
| 03 | 資料來源、切分與標註版本 | 90秒 | 01:30–03:00 | [內容](pages/P03_dataset_split_content_v1.md) | [圖表](figures/P03_dataset_split_figures_v1.md) | [講稿](speeches/P03_dataset_split_speech_v1.md) |
| 04 | 人工標註、覆核與修正 | 90秒 | 03:00–04:30 | [內容](pages/P04_annotation_review_content_v1.md) | [圖表](figures/P04_annotation_review_figures_v1.md) | [講稿](speeches/P04_annotation_review_speech_v1.md) |
| 05 | 實驗協定與評估標準 | 90秒 | 04:30–06:00 | [內容](pages/P05_evaluation_protocol_content_v1.md) | [圖表](figures/P05_evaluation_protocol_figures_v1.md) | [講稿](speeches/P05_evaluation_protocol_speech_v1.md) |
| 06 | YOLOv7與本機執行設定 | 60秒 | 06:00–07:00 | [內容](pages/P06_yolov7_platform_content_v1.md) | [圖表](figures/P06_yolov7_platform_figures_v1.md) | [講稿](speeches/P06_yolov7_platform_speech_v1.md) |
| 07 | 超參數研究總覽與比較方式 | 90秒 | 07:00–08:30 | [內容](pages/P07_tuning_overview_content_v1.md) | [圖表](figures/P07_tuning_overview_figures_v1.md) | [講稿](speeches/P07_tuning_overview_speech_v1.md) |
| 08 | cls三seed：為何採用0.375 | 120秒 | 08:30–10:30 | [內容](pages/P08_cls_decision_content_v1.md) | [圖表](figures/P08_cls_decision_figures_v1.md) | [講稿](speeches/P08_cls_decision_speech_v1.md) |
| 09 | Focal Loss：動機、實作與初篩結果 | 120秒 | 10:30–12:30 | [內容](pages/P09_focal_loss_content_v1.md) | [圖表](figures/P09_focal_loss_figures_v1.md) | [講稿](speeches/P09_focal_loss_speech_v1.md) |
| 10 | SE注意力：調整特徵通道的相對影響 | 90秒 | 12:30–14:00 | [內容](pages/P10_se_principle_content_v1.md) | [圖表](figures/P10_se_principle_figures_v1.md) | [講稿](speeches/P10_se_principle_speech_v1.md) |
| 11 | 實際架構修改與公平對照 | 90秒 | 14:00–15:30 | [內容](pages/P11_se_implementation_content_v1.md) | [圖表](figures/P11_se_implementation_figures_v1.md) | [講稿](speeches/P11_se_implementation_speech_v1.md) |
| 12 | SE三seed結果：本設定不採用 | 120秒 | 15:30–17:30 | [內容](pages/P12_se_results_content_v1.md) | [圖表](figures/P12_se_results_figures_v1.md) | [講稿](speeches/P12_se_results_speech_v1.md) |
| 13 | 固定AA001 EMA58的選模理由 | 90秒 | 17:30–19:00 | [內容](pages/P13_candidate_selection_content_v1.md) | [圖表](figures/P13_candidate_selection_figures_v1.md) | [講稿](speeches/P13_candidate_selection_speech_v1.md) |
| 14 | 固定模型的test與五角色成績 | 90秒 | 19:00–20:30 | [內容](pages/P14_test_results_content_v1.md) | [圖表](figures/P14_test_results_figures_v1.md) | [講稿](speeches/P14_test_results_speech_v1.md) |
| 15 | test CVAT38：五位都抓到，仍有重複框 | 60秒 | 20:30–21:30 | [內容](pages/P15_case_success_content_v1.md) | [圖表](figures/P15_case_success_figures_v1.md) | [講稿](speeches/P15_case_success_speech_v1.md) |
| 16 | test CVAT40：五位皆未達展示門檻 | 60秒 | 21:30–22:30 | [內容](pages/P16_case_missed_content_v1.md) | [圖表](figures/P16_case_missed_figures_v1.md) | [講稿](speeches/P16_case_missed_speech_v1.md) |
| 17 | test CVAT47：Bart的類別競爭 | 60秒 | 22:30–23:30 | [內容](pages/P17_case_confusion_content_v1.md) | [圖表](figures/P17_case_confusion_figures_v1.md) | [講稿](speeches/P17_case_confusion_speech_v1.md) |
| 18 | 實作心得與研究限制 | 90秒 | 23:30–25:00 | [內容](pages/P18_experience_limits_content_v1.md) | [圖表](figures/P18_experience_limits_figures_v1.md) | [講稿](speeches/P18_experience_limits_speech_v1.md) |
| 19 | 結論與後續研究方向 | 90秒 | 25:00–26:30 | [內容](pages/P19_conclusion_content_v1.md) | [圖表](figures/P19_conclusion_figures_v1.md) | [講稿](speeches/P19_conclusion_speech_v1.md) |
| 20 | 參考文獻與資料追溯 | 30秒 | 26:30–27:00 | [內容](pages/P20_references_content_v1.md) | [圖表](figures/P20_references_figures_v1.md) | [講稿](speeches/P20_references_speech_v1.md) |

## 交付與讀取方式

- pages：20份完整內容，統一八節；正文保留、圖區新增，不以圖取代詳細說明。
- figures：20份圖表規格，統計／流程圖另有PNG、可編修SVG；流程圖另附Mermaid，統計圖另有CSV。P02為原圖，P15–17保留已核對SVG。
- speeches：20份講稿，含時間、指圖、轉場、可刪補充與問答。
- [來源索引](SOURCE_INDEX.md)、MANIFEST.json保存版本與來源SHA；checks保存驗收，tools保存可重現來源與建置程式。
- 每頁圖片用相對路徑；換電腦請整個markdown_delivery_v1目錄一起複製。本機來源已隨附於reference/或重用既有副本；閱讀連結不再依賴原專案位置。
- 共超過10個檔案，以總索引交付，不自行打包ZIP。

## 命名

P頁碼_主題_content_v1.md／figures_v1.md／speech_v1.md；圖為P頁碼_主題_F01_v1，數據以F01_data_v1結尾。資料來源不變，後續修訂另版保存。

## 待補與限制

四位組員姓名學號、實際分工、親身心得仍待提供；報告者分配未指定。時間安排未實際排練，不能當已測語速。流程圖是明確標示的示意，不是新實驗。測試暴露歷史與資料版本差異均保留；沒有新訓練、推論、GPU、標註修改或成績表更新。

## 可攜式引用資料

[引用資料與原始目錄對照](reference/INDEX.md)｜[整理後來源清單](reference/MANIFEST.json)。

直接引用35份，其中P02原圖重用figures既有副本；複製其餘34份，另補1份被標註說明連結到的舊結案文件。總新增35檔約10.50MB，不含歷史權重及完整資料集。所有可點擊本機連結均為交付目錄內相對路徑；官方網站等網路連結保留。

換電腦請複製整個markdown_delivery_v1，保持pages／figures／speeches／reference相對位置。直接閱讀不需原專案或Python環境；tools原有建置程式是來源記錄，不代表附帶完整可訓練環境。

2026-11-14相對連結整理的歷史稽核為checks/portability_audit_v1.json；原checks/delivery_audit_v1.json是整理前的歷史版本，不應用其舊檔雜湊驗證修改後文字。


## YOLOv7主架構文獻深讀｜2026-11-15

[研究索引](supplements/YOLOv7_architecture_2026-11-15_v1/README.md)｜[完整分析](supplements/YOLOv7_architecture_2026-11-15_v1/REPORT.md)｜[原論文頁段定位](supplements/YOLOv7_architecture_2026-11-15_v1/CITATION_MAP.md)｜[三張架構圖](supplements/YOLOv7_architecture_2026-11-15_v1/FIGURES.md)。

保留原20頁；新增獨立補充、公式、逐層資料、簡報問答。引用同時列PDF頁／印刷頁、章節、段落或圖表。新增11份文字／程式來源副本共9,722,259 bytes，既有來源重用；不含權重或新模型運算。最新整份目錄驗收為[portability_audit_v2.json](checks/portability_audit_v2.json)，v1留存歷史。所有閱讀連結維持目錄內相對路徑；程式副本不代表完整可訓練環境。

## 架構圖F01 v2修正｜2026-11-15

[新版架構圖](supplements/YOLOv7_architecture_2026-11-15_v1/F01_standard_architecture_v2.png)已補Neck範圍、105獨立方塊及102／103／104三條連線。原圖v1與舊稽核留存；目前整份目錄的最新雜湊驗證為[portability_audit_v3.json](checks/portability_audit_v3.json)，上方v2為修圖前歷史版本。
