# 第三seed SE配對：整合核對與正式訓練交付

## 第三seed整合驗收核對PASS，可正式連跑｜2026-11-14

使用者完成SE_PAIR_S20261103_integration_2026-11-14_v1，Codex核對同版指紋5fe70688939e73a4c1bb19b31de74394eff97040efb02017b4b75676c31fcd2c、70父程式快照／140子快照／74輸出SHA／72合成資料檔、四best／last ZIP CRC皆PASS。兩組566共同初始化與首批增強相同，555可載官方參數一致；各16合成batch／12次optimizer更新，SE衰減群、非零有限梯度及更新、EMA與具名hook權重存讀通過。正式影像更新0，程式32.01秒／鐘錶32.00秒，不是正式辨識成績。

使用者現在可執行reports/private/S4_2026-11-14_SE_third_seed_integration_review_v1/training_command.txt，自動依序AQ001_S20261103原架構→AR001_S20261103單P3 SE，各60輪、640、seed20261103、train v5／val v4、MPS FP32／fallback0，其他設定保持。每組從同官方權重重啟，沒有讀舊best／last或合成權重；估約5小時非保證。交付時兩正式run與批次目錄未建立，任一run存在整批拒絕、失敗停止、不覆寫／隱含續訓／退CPU。此版已驗收，不須重跑整合。

總表新增兩筆「可開始，尚未執行」，121筆／正式完成仍59次，完成輪／最佳輪／分數／時間空白；原119筆及歷史參數／逐輪／矩陣精確保持，27項registry CPU測試PASS。報表程式不在70檔GPU指紋內，訓練入口與指紋保持。總表版本2026-11-14_v2，四舊檔history逐位元保存、124069舊格讀回，僅三個摘要統計公式／範圍延伸，原生表格／凍結／欄寬保持；受影響視圖版面另驗收。角色Excel六頁各62筆及310筆歷史Markdown、超參數說明保持SHA，沒有把合成結果填入正式表。

完成後一次分析第三seed與三seed逐對／平均、五角色四分數與Bart／Maggie代價、矩陣及時間，更新三類表格與兩Excel；不挑最高seed代替平均，不自動宣布最終模型或啟動test。報告雙軌持續：docs/FINAL_REPORT_OUTLINE.md、reports/private/final_report/2026-11-14_v1/證據／候選／Bart紀錄已具備；第三seed結果頁待補。SE缺完整最佳逐圖旁錄的診斷另準備，不能由總矩陣推論圖片原因。

1480原圖／正式TXT SHA保持，無新增審圖。Codex未載模型／GPU／推論／optimizer／訓練、安裝、CVAT／Docker或Git提交。test v5套用與新test評估仍另確認。完整本輪REPORT.md、audit.json、workbook_readback_audit.json與delivery_audit.json由LATEST_SE_PAIR_THIRD_SEED定位。

## 執行方式

由使用者只執行同目錄training_command.txt，入口強制本版整合報告與雜湊保護。舊training_command_DRAFT.txt為準備時歷史，不改寫。兩組完成後回覆，由Codex分析三seed與整理報告。
