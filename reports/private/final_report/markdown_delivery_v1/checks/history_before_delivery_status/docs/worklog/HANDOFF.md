# HANDOFF｜Codex Desktop 接手

## 期末報告先供完整大綱確認，暫不展開全文｜2026-11-14

使用者最新指示「你先規劃整個報告的大綱讓我檢視一次」優先。新reports/private/final_report/2026-11-14_outline_review_v1/OUTLINE.md規劃19頁主內容＋1頁參考文獻，附錄保存完整61次訓練、五角色、設定及稽核。主線為資料／人工覆核→實驗協定→cls／Focal／SE研究→AA001選模→test與三案例→心得／限制／結論。每頁列目的與證據；課程必備與加分證據另有對照。

現在等待大綱審閱，不展開逐頁全文／講稿，不建立新圖表或PPTX。組員姓名學號、實際分工與心得、報告時長待補，不代填。原docs/FINAL_REPORT_OUTLINE.md保留作前版，LATEST_FINAL_REPORT_PLAN指向新審閱稿。未新增訓練／模型推論／GPU／審圖，未修改標註、權重、總表或registry。

## test三個展示案例已目視確認並整理圖說｜2026-11-14

reports/private/S5_2026-11-14_test_case_visual_review_v1/保存CAPTIONS.md、reviewed_cases.html、三份CVAT38／40／47獨立SVG、review.json與REPORT。CVAT38五主角都配對正確但Maggie多一個重複框，不稱零錯誤；40五主角皆未達conf.25，Lisa有低信心重疊候選，不簡化成只漏Bart／Maggie；47同一Bart有Homer .9225與Bart .3205兩框，固定矩陣按IoU配給Homer，另一框算未匹配，不能說完全沒有Bart候選。三原圖已目視，配對數值／框位置與既有旁錄核對，圖說保留觀察與因果區別；HTML及SVG均內嵌原圖，可攜，瀏覽器版面未實機驗收。

本批重看3、去重新增0、累計120；本批Homer／Marge／Bart／Lisa／Maggie為2／2／3／2／2圖，任一3／至少兩位2／全五位2、身份與同框待確認0／0；累計64／37／43／33／15圖、任一107／至少兩位44／全五位8、待確認0／0。各角色圖片數可重疊、非框數。

AA001模型與門檻保持，test成績不改；沒有新推論／GPU／optimizer／訓練或標註變動，兩Excel／registry等正式訓練檔保持。下一步整合期末報告內容初稿：資料與人工覆核、cls／Focal／SE三seed、選模取捨、test五角色表與本輪案例；實際組員姓名／分工／心得及上台時長待使用者提供，不虛構。

## AA001 EMA58／test v5評估完成並分析結案｜2026-11-14

使用者已完成固定AA001最佳EMA58／seed20261029／train v5的test v5最後評估。120張／193框／13空，MPS FP32／fallback0、optimizer0。Precision91.61%、Recall81.41%、mAP50 88.52%、mAP50:95 68.69%；Homer四項95.15／90.49／94.38／77.09%，Marge91.42／86.36／89.60／72.41%，Bart97.44／88.37／94.23／69.97%，Lisa93.74／81.82／90.37／78.34%，Maggie80.29／60.00／74.00／45.66%。四項順序P／R／AP50／AP50:95，AP操作點與固定矩陣不可混算。Maggie仍為主要限制，僅15真值框，不因test弱項回頭調參。

同版指紋f4952566796832482ed32f7dce86479f52ac654d6c53bb63271931278f6bab97、35當前／正式／合成GPU快照、preflight／權重／report／console／五輸出SHA、240資料副本、193個真值TXT列與原始矩陣核對PASS。固定矩陣正確171、錯類2、未匹配20、背景FP28（只有1個來自空圖）；Bart→Homer1、Homer→Marge1，Lisa↔Maggie0。本批無直接混淆不保證其他情境也無。程式22.5842秒／鐘錶22.5837秒，包含載入、複製與輸出，不當純推論FPS或訓練時間。

報告reports/private/S5_2026-11-14_AA001_test_v5_review_v1/REPORT.md，另有summary／source_audit／delivery_audit、五角色character_metrics.csv、193真值truth_results.csv、120圖per_image_summary.csv與可攜式test_cases.html。預覽依已存旁錄展示CVAT38五角色正確、40 Bart／Maggie未匹配、47 Bart錯類；僅自動生成、尚未新增目視覆核，不擅自判定遮擋／小物件或標註錯誤。沒有新審圖，test去重人工覆核累計120保持。

val v4嚴格AP67.54%與test68.69%相差約+1.16點，圖片組成不同，不稱權重繼續學習或證明無過擬合；模型與門檻保持固定。歷史L001有test評估，不能稱本批從未使用過。正式labels/test仍未寫入，實際評估已確認讀取新run的test v5圖／TXT副本。

本次是測試而非訓練，兩Excel／registry／角色歷史等7正式檔保持SHA，121紀錄／61正式訓練／64角色觀測／320角色列不變；test五角色另外獨立保存，不混入val選模排名。1480原資料與固定權重SHA保持，舊run不改，Codex未載模型／torch、未執行GPU／推論／optimizer／訓練，未安裝、CVAT／Docker或Git提交。

下一步改為期末報告收斂：核對三個推論展示案例並完成圖說、整合cls／Focal Loss／SE三seed與test結論、補四人實際分工與心得及上台講稿。LATEST_FINAL_TEST已結案，舊命令不重跑，不自動以test安排新調參。

## AA001 test v5新版GPU驗收已核對PASS，可執行最後評估｜2026-11-14

使用者完成runs/evaluations/AA001_test_v5_device_2026-11-14_v1。固定AA001 EMA58／seed20261029／train v5與權重SHA32221a2909d79968830feae2a074f133c2b10ed335dad0e28c3b9051e5776d6b；指紋f4952566796832482ed32f7dce86479f52ac654d6c53bb63271931278f6bab97、35來源快照／目前程式／preflight、報告／console／四輸出SHA、兩圖逐圖矩陣與上游6×6 CSV核對一致。MPS FP32／fallback0、optimizer0，合成正／空2圖、1個Bart真值；缺席四類分數None，合成指標0不代表模型test成績。程式13.84秒／鐘錶13.84秒，正式test評估0。

使用者下一步執行reports/private/S5_2026-11-14_AA001_test_v5_device_review_v1/evaluate_command.txt。固定新目錄runs/evaluations/AA001_test_v5_final_2026-11-14_v1交付時不存在；入口與設定沒有修改，不必再次驗收。既定640／batch2／workers0、MPS FP32／fallback0、EMA；AP conf.001／NMS.6／v5_metric=False，矩陣conf.25／IoU.45、列預測欄真值。獨立test v5 120圖／193框／13空，五類框65／37／43／33／15；在新run複製圖／TXT隔離cache，正式labels/test仍不寫入。此次只評已固定AA001，不改權重、不比較test候選或掃門檻。

完成後Codex核對來源、完整筆數、五角色P／R／AP50／AP50:95、原始矩陣／逐圖旁錄、權重不變及時間，另存S5結果與期末報告案例，不把test分數混回val選模表。歷史L001有test評估，不宣稱本批全新未用過。1480原資料與兩Excel／registry等7正式檔保持SHA；未增加訓練或成績列，原GPU報告／舊run／權重保持。無新目視審圖，test人工覆核去重120累計不變；本輪只機械核對合成旁錄。

本輪REPORT.md／summary.json／audit.json／delivery_audit.json與命令由LATEST_FINAL_TEST.json定位。Codex未載模型／torch、未執行推論／GPU／optimizer／訓練，未安裝、操作CVAT／Docker或Git提交。舊版交接與指標更新前已備份。

## AA001 EMA58已確認固定；test v5評估入口就緒，待新GPU驗收｜2026-11-14

使用者同意AA／AQ決策，固定AA001最佳EMA58／seed20261029／train v5，權重SHA32221a2909d79968830feae2a074f133c2b10ed335dad0e28c3b9051e5776d6b。val v4嚴格AP67.54%作決策依據；不再用test選模型。固定640／batch2／workers0／MPS FP32／fallback0、EMA、AP conf.001／NMS.6／v5_metric=False；矩陣conf.25／IoU.45、列預測欄真值，展示conf.25。configs/AA001_FINAL_TEST_V5.json保存決策、環境、套件及來源SHA。

test v5已從驗收ZIP轉為獨立annotations/exports/test120_yolo_2026-11-14_v5/labels/test/，120TXT／193框／13空，五類框數65／37／43／33／15，逐框像素讀回容差0.011通過。未寫正式labels/test；新run將用複製圖／TXT隔離cache。新src/prepare_test120_v5.py預設乾跑，新src/evaluate_aa001_test_v5.py預設僅CPU preflight，15項保護測試、資料乾跑與人工矩陣fixture出圖PASS，均不代表GPU實測。原vendor／舊GPU報告不改。

下一步只由使用者執行reports/private/S5_2026-11-14_AA001_test_v5_preparation_v1/device_command.txt：新runs/evaluations/AA001_test_v5_device_2026-11-14_v1、合成2圖1Bart真值、正式test0、optimizer0。Codex核對PASS後才交付正式test命令；固定formal目錄runs/evaluations/AA001_test_v5_final_2026-11-14_v1目前不存在，受同版device-report／preflight／快照／console／輸出SHA保護，禁止覆寫或換目錄試分。GPU由使用者執行、test不是訓練，不掃參數或門檻。

本次沒有新增審圖；累計test人工覆核去重120張，Homer64／Marge37／Bart43／Lisa33／Maggie15圖、任一107／至少兩位44／全五位8、身份／同框待確認0／0，僅重算既有紀錄，不是框數。1480原資料與兩Excel／registry等7檔SHA保持；121紀錄／61正式訓練／64角色觀測／320角色列不變。沒有新訓練成績，沒有預填test。歷史L001已有test評估、零optimizer，不稱本批全新未用過測試集。

完整docs/AA001_FINAL_TEST_V5_PLAN.md及本輪REPORT.md、preflight／cpu_tests／delivery_audit.json；LATEST_FINAL_TEST.json追蹤。Codex未載模型／torch或執行GPU／推論／optimizer／訓練，未安裝／CVAT／Docker或Git提交。正式test評估後獨立S5報告，再同步期末簡報與案例，不改val選模表分數。

## AQ完整val診斷與AA／AQ候選比較完成，待模型決策｜2026-11-14

最新狀態優先，下方保留歷史。使用者已完成AQ001固定EMA47的val v4診斷；完整120圖／246框／12空、seed20261029、train v5，MPS FP32／fallback0、零optimizer，程式／鐘錶約22.12秒。原AQ最佳整體、五角色與矩陣完全重現，34來源快照、preflight／權重／console／輸出SHA及240份資料副本核對PASS。完成命令勿重跑既有目錄。

CPU新入口src/compare_aa_aq_val_v4.py（預設乾跑）對齊AA001 EMA58與AQ001 EMA47的120圖及246個TXT真值列。Bart共同正確38、AQ獨有正確5、AA獨有正確2、共同未正確21；CVAT30淨+2、106淨+1，48與105各有得失淨0。共同未正確與AA三seed穩定錯誤是不同清單，不混用；本輪未新增目視審圖，既有val去重覆核累計120張保持，未修改標註。

AA／AQ整體P86.02／83.03%、R76.50／76.79%、AP50 81.75／82.54%、AP50:95 67.54／65.89%；固定矩陣正確185／189、錯類10／13、未匹配51／44、背景誤報29／36、Lisa↔Maggie4／7。AP操作點與conf.25／IoU.45矩陣分開；AA舊val選輪後固定v4重評與AQ在v4選輪的歷史差異仍保留，不把差距全歸因架構。

比較報告與可審閱決策表：reports/private/S4_2026-11-14_AAAQ_val_comparison_v1/REPORT.md；完整summary／audit、246列truth_comparison.csv、7列Bart_changed_truths.csv、背景FP清單與四圖內嵌Bart_cases.html一起保存。預覽只生成未目視驗收，不代表新身份決議。建議AA001最佳EMA58列為整體AP與誤報優先候選，AQ作Bart漏抓優先的備選；模型／權重／門檻尚待使用者確認，不自動啟動test。

本次補既有同權重／同val證據，沒有新訓練或新成績列；七頁總表、六頁角色Excel、registry／CSV／角色歷史等7個正式檔保持SHA，121紀錄／61正式訓練／64角色觀測／320角色列不變。1480原始受保護檔保持SHA。Codex未載入模型、推論、GPU或optimizer，未安裝／CVAT／Docker／Git提交；歷史文件與指標定位檔修改前已備份於本輪history。

待辦：使用者確認候選決策 → 固定模型／權重SHA及評估、展示門檻 → 另行準備test v5與最終評估；報告同步加入Bart錯誤與取捨。新test評估尚未執行。

## AQ001 EMA47 GPU驗收核對PASS，可執行完整val120診斷｜2026-11-14

AQ001_val_v4_device_2026-11-14_v1已核對PASS，同版指紋5e4589792d620b498d6a9136a0841105b880ff782dc9c62c73831bb69d7ca4be、34來源快照／preflight／權重／console／四輸出SHA一致；AQ原架構EMA47、MPS FP32／fallback0、零optimizer。合成正／空2圖、1個Bart真值，缺席四類成績None；逐圖矩陣、上游矩陣與6×6 CSV一致。程式14.33秒／鐘錶14.33秒；正式圖片評估0，不能當val或test成績。

現在使用者可執行reports/private/S4_2026-11-14_AQ001_val_v4_device_review_v1/evaluate_command.txt，只補AQ001固定最佳EMA47在val v4完整120圖／246框／12空的逐圖旁錄，train v5、640／batch2／workers0、既定AP與矩陣門檻保持，零更新、不重選輪。預定runs/diagnostics/AQ001_val_v4_diagnostic_2026-11-14_v1交付時不存在，禁止覆寫／續跑／退CPU；使用新run資料副本隔離cache，來源不改。此指紋未改，不須再次GPU驗收。

完成後核對完整性、來源、原AQ最佳評估的重現程度，若差異先查協定／尺寸／排序與重現性，不改舊分數或放寬雜湊。再以sample_id／TXT列對齊AA既有EMA58旁錄，列CVAT Frame ID、Bart共同錯誤與各自多抓／漏抓、背景FP及Lisa／Maggie取捨，形成可審閱候選決策表，之後才確認模型／權重／門檻。AA與AQ歷史選輪規則差異保留；目前未固定最終模型、不執行test。

原資料1480檔、權重與兩Excel／registry／角色歷史保持SHA；合成結果不填正式表。Codex只讀核對，未載模型／GPU／推論／optimizer／訓練；無新審圖、標註修改、安裝、CVAT／Docker或Git提交。AA舊metrics與AQ版本三行存圖close差異已於準備報告保留，兩流程plots=False，未改舊程式或GPU PASS。

完整本輪REPORT.md／audit.json／delivery_audit.json，由LATEST_AQ001_VAL_DIAGNOSTIC定位。Bart與候選步驟仍在進行：AA既有分析完成，AQ完整val逐圖評估待使用者執行，未宣稱候選決策完成。

## AQ001 EMA47逐圖val診斷已準備，待使用者GPU驗收｜2026-11-14

使用者同意先補Bart與候選決策缺口，沒有同意直接固定模型或test。新src/diagnose_aq001_val_v4.py、configs/AQ001_VAL_V4_DIAGNOSTIC.json與20項CPU保護測試／資料乾跑PASS。固定AQ001最佳EMA47／seed20261029／train v5，val v4 120圖246框12空、五類87／39／66／34／20、640／batch2／workers0、MPS FP32／fallback0；既定AP與矩陣門檻保持，零optimizer，不重訓或重選輪。

綁定AQ權重與實際來源SHA、AA001 EMA58既有逐圖旁錄及驗收audit SHA；舊AA入口／val_diagnostic_records／vendor不改。新版指紋5e4589792d620b498d6a9136a0841105b880ff782dc9c62c73831bb69d7ca4be，34程式／設定檔；不能用舊AA／SE GPU PASS冒充新版已驗。AA舊metrics與AQ版本僅三行存圖後close差異，已另存逐字稽核，兩流程plots=False，AP／配對碼未變，不宣稱整份AA runtime相同。來源1480檔與兩Excel／registry／角色歷史保持SHA，無新成績不改表，沒有載模型／GPU／推論、安裝、CVAT／Docker或Git提交；無新增審圖。

現在只先由使用者執行reports/private/S4_2026-11-14_AQ001_val_v4_diagnostic_preparation_v1/device_command.txt：合成正／空兩圖64輸入、1個Bart真值，缺席類別指標None，正式圖片評估0、optimizer0。驗收MPS／EMA47／原架構、有限輸出／NMS／旁錄矩陣一致與權重不變。Codex核對同版receipt／preflight／快照／console／輸出SHA通過，才交付完整val120命令；evaluate_command_DRAFT.txt現階段不執行。預定device與完整run皆未建立，禁止覆寫或續跑、不退CPU。

完整val使用新run資料副本隔離cache，保存逐圖sample_id／CVAT Frame ID、真值／預測框與confidence、候選提示、每圖矩陣與總矩陣CSV；與原AQ最佳結果核對再和AA依圖片／TXT列比對。若數值有差先查重現性，不改舊結果或放寬雜湊，不由低信心候選數直接推定Recall提升。不用test選模型或門檻。

完整docs/AQ001_VAL_V4_DIAGNOSTIC_PLAN.md、PLAN.md／preflight.json／cpu_tests.json／audit.json及LATEST_AQ001_VAL_DIAGNOSTIC.json。Bart與候選步驟狀態為「AA既有分析完成，AQ逐圖診斷待GPU及比較」，不是全部完成；下一步依實際逐圖差異形成候選決策，再確認模型／權重／門檻，之後才另確認test v5套用與最後評估。

## SE三seed完整分析完成：單P3 SE方案不採用｜2026-11-14

AQ001_S20261103原架構／AR001_S20261103單SE各60輪、33600batch、625次optimizer更新；seed20261103、train v5 560圖913框60空／val v4 120圖246框12空、640、MPS FP32／fallback0。最佳EMA60／58，P92.02／82.11%、R69.42／74.18%、mAP50 79.41／78.16%、mAP50:95 65.60／62.24%，本seed SE−3.35點。程式／鐘錶各146.53／146.53與146.81／146.81分，批次293.46分約4時53分；不是純推論速度。

三seed配對差−0.39／+0.76／−3.35點，平均原架構65.31%、SE64.32%，SE低0.99點。Bart Recall三次皆下降、平均−4.05點，Bart AP50:95平均−4.32點。Maggie AP第三seed下降1.89點、平均仍+2.69點，前兩次改善未三次重現，不再稱一致提升。本單P3 SE方案不採用；不宣稱所有SE無效或統計顯著，不自動延長／換模組，也尚未選定最終模型。同val三次平均不當360張獨立圖。本seed固定矩陣錯類13→7、FP37→28，但未匹配48→56、正確185→183；AP與矩陣門檻分開。

本批70父快照／140子快照／本seed整合指紋／共同566初始化與首批增強／1360份共同資料／實際opt-hyp-effective及anchors／120輪fitness與600角色輪紀錄／最佳EMA／四權重SHA與ZIP CRC核對PASS。SE衰減群、有限非零梯度與更新通過。Codex未載模型／GPU／推論／optimizer／訓練，1480原圖／正式TXT保持；無新增審圖、標註修改、安裝、CVAT／Docker或Git提交。

完整reports/private/S4_2026-11-14_SE_third_seed_review_v1/REPORT.md、summary.json、paired_summary.json、source_audit.json、pipeline_audit.json與delivery_audit.json；報告列本次五角色四分數及三seed角色平均。三類表格已同步：總表七頁121筆／正式完成61次，角色Excel六頁各64筆（61訓練＋3固定重評）、角色歷史320列。總表2026-11-14_v3、角色表2026-11-14_v2，六舊檔history逐位元保存、131069舊格及128新增分數格讀回，原生表格／欄寬／凍結與受影響頁版面PASS；其他實驗精確保持，27項registry CPU測試PASS，超參數說明68項保持。

期末報告已補reports/private/final_report/2026-11-14_v2/SE_CONCLUSION.md、CANDIDATE_COMPARISON.md、EVIDENCE_CHECKLIST.md與candidate_sources.json（9筆AA／AQ／AR），docs/FINAL_REPORT_OUTLINE.md頁12改為三seed結果，不再留空；原版備份與前兩seed分析／Survey保持。下一步以原架構AA／AQ候選確認選模協定與val展示，AA舊val選EMA後固定v4重評與AQ在v4選輪不同，不直接把平均差當架構因果。SE逐圖旁錄缺口依需求另準備固定權重val診斷，不從矩陣推論圖片原因。test v5轉換／套用與新模型test評估另確認；不自動test或用test調參。

LATEST_TRAINING_RECORDS／LATEST_SE_PAIR_THIRD_SEED與研究／報告指標已更新；完成的第三seed批次不再執行舊命令。此為本SE研究結案，不等於專案全部優化被取消或已進入最終測試。

## 第三seed整合驗收核對PASS，可正式連跑｜2026-11-14

使用者完成SE_PAIR_S20261103_integration_2026-11-14_v1，Codex核對同版指紋5fe70688939e73a4c1bb19b31de74394eff97040efb02017b4b75676c31fcd2c、70父程式快照／140子快照／74輸出SHA／72合成資料檔、四best／last ZIP CRC皆PASS。兩組566共同初始化與首批增強相同，555可載官方參數一致；各16合成batch／12次optimizer更新，SE衰減群、非零有限梯度及更新、EMA與具名hook權重存讀通過。正式影像更新0，程式32.01秒／鐘錶32.00秒，不是正式辨識成績。

使用者現在可執行reports/private/S4_2026-11-14_SE_third_seed_integration_review_v1/training_command.txt，自動依序AQ001_S20261103原架構→AR001_S20261103單P3 SE，各60輪、640、seed20261103、train v5／val v4、MPS FP32／fallback0，其他設定保持。每組從同官方權重重啟，沒有讀舊best／last或合成權重；估約5小時非保證。交付時兩正式run與批次目錄未建立，任一run存在整批拒絕、失敗停止、不覆寫／隱含續訓／退CPU。此版已驗收，不須重跑整合。

總表新增兩筆「可開始，尚未執行」，121筆／正式完成仍59次，完成輪／最佳輪／分數／時間空白；原119筆及歷史參數／逐輪／矩陣精確保持，27項registry CPU測試PASS。報表程式不在70檔GPU指紋內，訓練入口與指紋保持。總表版本2026-11-14_v2，四舊檔history逐位元保存、124069舊格讀回，僅三個摘要統計公式／範圍延伸，原生表格／凍結／欄寬保持；受影響視圖版面另驗收。角色Excel六頁各62筆及310筆歷史Markdown、超參數說明保持SHA，沒有把合成結果填入正式表。

完成後一次分析第三seed與三seed逐對／平均、五角色四分數與Bart／Maggie代價、矩陣及時間，更新三類表格與兩Excel；不挑最高seed代替平均，不自動宣布最終模型或啟動test。報告雙軌持續：docs/FINAL_REPORT_OUTLINE.md、reports/private/final_report/2026-11-14_v1/證據／候選／Bart紀錄已具備；第三seed結果頁待補。SE缺完整最佳逐圖旁錄的診斷另準備，不能由總矩陣推論圖片原因。

1480原圖／正式TXT SHA保持，無新增審圖。Codex未載模型／GPU／推論／optimizer／訓練、安裝、CVAT／Docker或Git提交。test v5套用與新test評估仍另確認。完整本輪REPORT.md、audit.json、workbook_readback_audit.json與delivery_audit.json由LATEST_SE_PAIR_THIRD_SEED定位。

## 第三seed已準備，報告骨架與Bart既有資料整理完成｜2026-11-14

使用者同意補強計畫：新增AQ001_S20261103原架構→AR001_S20261103單P3 SE，各60輪、seed20261103、640、train v5／val v4、MPS FP32／fallback0，其他條件沿用前兩seed，SE初始化seed+102=20261205。兩組內僅SE架構差異，各從同官方權重重啟，不接舊run或合成權重。預估正式合計約5小時非保證。

獨立src/run_se_pair_s20261103.py、三設定、29項CPU保護測試與資料乾跑PASS；原兩版與GPU指紋不改。新指紋5fe70688939e73a4c1bb19b31de74394eff97040efb02017b4b75676c31fcd2c、70執行來源檔。新seed／head及SE初始化需要本版短合成整合，不沿用前seed PASS。使用者現在只先執行reports/private/S4_2026-11-14_SE_third_seed_preparation_v1/integration_command.txt。Codex核對PASS後才建立總表待執行列與交付正式連跑；training_command_DRAFT.txt現階段不執行，程式強制同版指紋／console／輸出SHA。預定整合、批次與兩run皆未建立；任一正式run已存在即整批拒絕，禁止覆寫／續訓，失敗停止、不退CPU。完整docs/SE_PAIR_THIRD_SEED_PLAN.md、preflight.json、cpu_tests.json、audit.json及LATEST_SE_PAIR_THIRD_SEED.json。

報告雙軌已實際啟動：docs/FINAL_REPORT_OUTLINE.md約16頁Part 2骨架；reports/private/final_report/2026-11-14_v1/EVIDENCE_CHECKLIST.md、CANDIDATE_COMPARISON.md與candidate_sources.json整理課程要求、缺件與7筆AA／AQ／AR候選。AA舊val選輪後固定v4重評，AQ／AR在v4選輪；seed數及規則不同，不把平均直接當架構因果排名。第三seed結果留空，組員名單／分工／真實心得、上台時長與提早認定待確認，未製作正式PPT／PDF或提交。

src/summarize_bart_existing_val.py預設乾跑／--write另版輸出，本輪皆PASS。僅重算已驗收AA三seed既有旁錄，198筆為66個Bart框的3次觀察、21框三次均未正確；每seed未匹配23／22／23，低信心高IoU候選8／9／6。提示不等於降conf就一定救回，需同看FP與一對一匹配；無符合提示不代表完全沒有Bart候選。18個穩定Bart框在180／801同場景，不能當18個獨立場景。報告bart/REPORT.md、summary.json、CSV與audit.json保存CVAT Frame ID／TXT列／狀態，沿用既有15圖目視與身份決議，沒有新審圖。

四個已完成SE run未找到完整最佳逐圖旁錄，只有指標／矩陣；SE逐圖定位原因及門檻研究列缺口，需另準備固定最佳EMA val診斷由使用者執行，零optimizer，不由總矩陣推論具體圖片原因。本輪不新推論／選門檻。LATEST_FINAL_REPORT_PLAN及LATEST_VAL_ERROR_ANALYSIS已更新，舊報告保留。

目前總表119筆／正式完成59次、角色六頁各62筆／歷史310列與兩Excel保持SHA，沒有準備／合成成績灌入正式表。1480原圖／正式TXT SHA保持，Codex未載模型／GPU／optimizer／推論／訓練、安裝、操作CVAT／Docker或Git提交。無新增資料審圖，val累計去重120保持。test v5套用與新test評估另確認，人工覆核與歷史L001零optimizer評估／訓練分開敘述，不用test調參。

## SE第二seed分析與兩seed結案：整體未穩定勝出｜2026-11-14

AQ001_S20261102／AR001_S20261102各60輪、33600batch、625次optimizer更新；seed20261102、train v5 560圖913框60空／val v4 120圖246框12空、640、MPS FP32／fallback0。最佳EMA55／54，P86.12／88.86%、R73.75／76.68%、mAP50 79.29／79.95%、mAP50:95 64.45／65.21%，本seed SE+0.76點。依各最佳EMA非最後輪，最後嚴格AP63.09／63.37%。程式／鐘錶各146.38／146.38與146.97／146.97分，批次293.46分約4時53分。

與前seed20261029配對：原架構65.89／SE65.50（−0.39點），本seed為64.45／65.21（+0.76點）；兩seed平均65.17／65.36，僅+0.19點，不宣稱穩定／顯著勝出，不直接採用SE取代原架構。Maggie AP50:95兩seed改善、平均+4.98點；Bart Recall兩seed皆下降、平均−4.09點，Bart嚴格AP平均−2.58點。P／R為各模型AP流程操作點；同一val兩次平均不當240張獨立圖。本seed矩陣正確183→187、未匹配54→51、FP25→22、Lisa↔Maggie4→3，Bart↔Lisa1→2，與AP門檻分開。

來源／70父快照與140子快照／本seed整合指紋／共同566起點與首批增強／1360份共同資料SHA／所有opt-hyp-effective／原anchors／120輪fitness與600角色輪紀錄／最佳EMA／四權重SHA與ZIP CRC核對PASS。SE梯度有限非零且更新、SGD衰減群正確。1480原圖／正式TXT保持；Codex未載模型／GPU／推論／optimizer／訓練，未安裝、操作CVAT／Docker或Git提交，無新增審圖。

完整reports/private/S4_2026-11-14_SE_seed_repeat_review_v1/REPORT.md、summary.json、paired_summary.json、source_audit.json、pipeline_audit.json及delivery_audit.json。報告逐列本次五角色四項與兩seed平均。三類表格已同步：總表七頁119筆／正式完成59次；角色Excel六頁各62筆（59訓練＋3固定重評），角色歷史310列。兩Excel版本2026-11-14_v1，六舊檔history逐位元保存、127083舊格及128新成績格讀回、原生表格／欄寬／凍結與受影響頁版面PASS；其他實驗紀錄精確保持，25項registry CPU測試PASS，超參數說明68項保持。

LATEST_TRAINING_RECORDS／LATEST_SE_PAIR_REPEAT／LATEST_SE_PAIR已更新，完成批次不再執行舊命令；不自動選最終模型或啟動test。若需採用SE的較穩定證據，另提第三seed原架構／SE複驗供確認，未核准新實驗。今日報告雙軌先做Part 2骨架、課程要求→證據清單、SE架構與兩seed取捨、既有val展示；三篇官方原論文及Survey已完成並保留於reports/private/literature/2026-11-13_v1/，不覆寫原摘要／舊分析。test v5套用與新模型test評估另確認，人工覆核與歷史L001零optimizer模型評估／訓練分開敘述。

## 三篇官方原論文已歸檔，Survey初稿完成｜2026-11-13

使用者明確授權現在下載；未據此推定兩組正式訓練的啟動或完成。已從CVF官方網站取得YOLOv7 CVPR2023（12頁）、Focal Loss ICCV2017（9頁）、SE CVPR2018（10頁），各PDF題名／作者、全頁解析、首頁與方法頁目視、來源／大小／SHA-256與讀回核對PASS。位置reports/private/literature/2026-11-13_v1/；sources.json、SHA256SUMS.txt、兩份下載紀錄與audit.json保存追溯。原vendor/yolov7/paper/yolov7.pdf（17頁）保持，不混用版本；SE採三作者會議版，非五作者期刊版。初次沙盒DNS失敗已保留紀錄，正式下載經已授權網路成功，無套件安裝。

摘要reports/private/literature/2026-11-13_v1/SURVEY_摘要與實驗對照.md已完成，包含研究問題、白話原理／公式、原文章節、與本機實作差異、既有Focal／SE對照結果、報告引用與頁面用途。資料版本分開，沒有預填第二seed SE結果；YOLOv7整套論文方法不等於本機全部啟用，Focal gamma開關伴隨alpha及cls／obj兩路損失改變，SE通道不是角色專屬或直接空間遮罩。來源與程式／分析SHA見reports/private/literature/2026-11-13_v1/sources.json，LATEST_LITERATURE.json定位。

2026-11-14報告與訓練結果分析繼續雙軌；下一步建立Part 2骨架、課程要求→證據清單、架構圖與既有val推論展示，再補完成後的配對分析。文獻準備已完成，不等於簡報與全部研究完成。兩Excel／registry／角色歷史保持，未碰GPU／optimizer／推論／訓練或修改訓練程式／資料／舊run；未操作CVAT／Docker或提交Git。test新評估與v5套用仍另確認。無新增資料審圖，本次僅檢視文獻頁面。

## SE第二seed整合核對PASS，可由使用者正式連跑；報告雙軌｜2026-11-13

SE_PAIR_S20261102_integration_2026-11-13_v1已核對PASS，同版指紋7de0dc7d30c52ce1fff9b852f29ab936ae6e6933de66e7289d35cf4b20984e1a、70程式／140子快照、74輸出SHA與72合成資料檔、四best／last ZIP CRC保持。兩組共同566初始化state與首批增強輸入一致，555可載官方參數逐一一致；各16合成batch／12次optimizer更新，SE衰減群、有限非零梯度及更新、EMA與具名hook權重存讀皆PASS。正式影像更新0。程式32.89秒／鐘錶32.89秒，非正式辨識成績。

現在使用者可執行reports/private/S4_2026-11-13_SE_seed_repeat_integration_review_v1/training_command.txt：依序AQ001_S20261102原架構→AR001_S20261102單P3 SE，各60輪、640、seed20261102、train v5／val v4，其他設定保持前批，合計估約5小時非保證。各從同官方權重重啟，不讀舊best／last或合成權重。正式run與批次交付時皆不存在；失敗停止、存在拒絕整批、不覆寫／續訓／退CPU。本次已驗同版入口，不需再GPU驗收。

總表新增兩筆「可開始，尚未執行」，119筆、正式完成仍57次，分數／完成輪／最佳輪／時間空白。原117筆及其成績／參數／逐輪／矩陣精確保持，25項registry測試PASS；報表程式不在70檔訓練指紋內，未改GPU入口。總表版本2026-11-13_v7，120271舊格讀回、原生表格／欄寬／凍結與受影響版面核對，舊檔history保存。角色Excel六頁各60筆與300筆歷史Markdown保持SHA；沒有合成分數灌入正式表。完整本輪REPORT.md、audit.json與delivery_audit.json，LATEST_SE_PAIR_REPEAT定位。

2026-11-14報告與結果分析雙軌；依使用者授權，一旦確認兩組正式訓練已開始，Codex同步下載YOLOv7、Focal Loss與SE原論文PDF、記錄來源SHA並整理Survey，不用等訓練完成。目前仍未開始下載，整合完成不等於正式訓練開始。test v5套用與新test評估另確認；人工覆核／歷史L001零optimizer模型評估／訓練分開記述。1480原圖／正式TXT SHA保持，Codex沒有載模型／GPU／推論／optimizer／訓練、安裝、CVAT／Docker或Git提交；無新增審圖。

## 今晚SE第二seed配對已準備；明日報告雙軌｜2026-11-13

使用者同意今晚兩組原架構／單P3 SE（seed20261102）完整60輪，依序AQ001_S20261102→AR001_S20261102，估約5小時。新入口src/run_se_pair_s20261102.py、三新設定、27項CPU保護測試與資料乾跑PASS；舊入口／配置／GPU指紋保持。新指紋7de0dc7d30c52ce1fff9b852f29ab936ae6e6933de66e7289d35cf4b20984e1a；因換seed、新head起點與SE初始化及新入口需要新短合成整合驗收，不可直接把舊PASS或CPU PASS當新版GPU實測。

現在只先由使用者執行reports/private/S4_2026-11-13_SE_seed_repeat_preparation_v1/integration_command.txt，正式訓練未開始。Codex核對新整合PASS後再建立總表待執行列並交付正式兩組連跑指令；預定整合／批次／正式run未建，兩Excel與成績維持。27測試與1480原圖／正式TXT SHA保持；未由Codex載模型／GPU／optimizer／訓練或推論，未安裝／操作CVAT／Docker或Git提交。完整docs/SE_PAIR_SEED_REPEAT_PLAN.md、PLAN.md／audit.json與LATEST_SE_PAIR_REPEAT.json。

使用者另外授權：一旦確認兩組正式訓練已開始，可同步下載YOLOv7、Focal Loss、SE原始論文PDF、記錄來源與SHA並整理摘要，不用等待訓練結束。現在先不下載；整合驗收完成不是正式訓練開始。明天2026-11-14同時進行訓練結果分析與報告骨架／證據／Survey整理，SE頁保留更新空間。新test評估與test v5套用另確認，不因雙軌而自動啟動test。

## 期末報告明日啟動｜2026-11-13確認

使用者要求將期末報告規劃列入待辦，預定2026-11-14開始。完整可勾選清單見docs/worklog/TODO.md最上方「期末報告啟動待辦」；明日依序建立Part 2約16頁骨架、課程要求／證據對照清單、整理cls三seed／Focal／SE三條實驗主線、三篇原論文Survey。後續準備資料標註案例、SE架構圖、既有val成功與失敗推論展示、組員心得與分工。優先交可審閱初稿，不等待追加訓練完成。

SE兩額外seed的四次配對訓練只是待確認建議，未核准新入口／GPU／預算；新test評估與test v5套用亦另確認。AQ／AR已結案，SE未勝過對照；不宣告最終模型。各實驗標明seed、最佳EMA及train／val版本，舊版val結果不與新版混排。

test用語釐清：近期120張人工覆核未用模型分數，與訓練無關；本地runs/diagnostics/L001_test_final_2026-11-04_v1/report.json及command.json顯示歷史L001曾執行test120評估，PASS、optimizer更新0。這是模型評估而非拿test訓練，報告須分開表達，不能單因人工覆核便稱test失去用途。

課程PDF第7–11頁：報告與上台只需Part 2，包含自行標註、修改／結果／資料及推論圖／心得；調參、Survey與修改網路為可呈現項目，不保證加分或設定PDF沒有的最低mAP。12-04／12-18上台、12-17報告截止；上台長度／分組日期、提早完成認定與四人ZIP命名待使用者向助教確認。預備12-04前有完整可講版本；沒有設定自動排程。

## AQ／AR正式訓練分析完成：單P3 SE本輪不採用｜2026-11-13

AQ001原架構／AR001單P3 SE各完成60輪、33600 batch、625次optimizer更新；seed20261029、train v5（560圖／913框／60空）與val v4（120圖／246框／12空）、640、MPS FP32／fallback0。最佳EMA47／60，P83.03／85.04%、R76.79／74.82%、mAP50 82.54／81.23%、mAP50:95 65.89／65.50%。依既定fitness比較各最佳，不拿AQ最後輪65.18%誤判SE改善。SE較同步對照嚴格AP−0.39點；Maggie+5.09點、Bart−6.63點且整體Recall下降，本輪不直接採用。單seed不代表SE普遍無效，不保證加輪有效，尚未選最終模型。

正式來源、opt／輸入hyp／effective／anchors、共同566初始化state與首批增強輸入SHA、每輪fitness／最佳EMA／原始矩陣、四權重SHA與ZIP CRC均核對PASS。SE增加8192參數，正式SGD衰減群有限非零梯度且更新；未改官方權重或舊run。矩陣Lisa↔Maggie7→3、錯類13→8，但未匹配44→50，AP與矩陣門檻不同不混算Recall。兩組程式146.65／146.88分、鐘錶146.65／146.87分；批次293.64分（約4小時54分），未測純推論延遲。

完整報告reports/private/S4_2026-11-13_AQAR_review_v1/REPORT.md、summary.json、source_audit.json、pipeline_audit.json與delivery_audit.json。報告逐列五角色四項成績。三類表格同步：總表七頁117筆、正式完成57次；角色Excel六頁各60筆（57訓練＋3固定重評）、歷史300角色列；超參數說明新增獨立「模型架構／SE_P3」，共68項。七舊檔history逐位元保存，123084舊格與128新增成績格讀回、原生表格／凍結／欄寬及受影響視圖版面PASS；23項registry CPU測試PASS。總表2026-11-13_v5、角色表2026-11-13_v3。其他實驗成績保持。

LATEST_SE_PAIR／LATEST_TRAINING_RECORDS定位本輪結案，完成批次不再執行舊命令。後續若繼續研究，先提出配對seed複驗或單一SE位置／reduction變更，確認後才準備；不自動續訓、延長或進入test。test v5轉換與乾跑仍為獨立待辦。1480原圖／正式TXT SHA保持，實際train v5／val v4保持；本輪無新增審圖、標註修改、模型載入／GPU／推論／optimizer／訓練、安裝套件、CVAT／Docker或Git提交。

## AQ／AR整合驗收核對PASS，總表已列待執行，可正式連跑｜2026-11-13

使用者完成SE_PAIR_integration_2026-11-13_v1。純CPU核對同版7a552bf6499f8da63f2300f464131dc7115332b9e4822029c01b91cc8613cdea、66程式檔／132子快照／82輸出SHA、566共同初始化與首批增強圖片／target SHA、合成資料一致皆PASS。每組16合成batch／12次optimizer更新、正式影像更新0；SE兩權重各位於衰減群一次、weight_decay0.0005、非零有限梯度且實際更新。SGD初值momentum0.937、第一步warmup0.8符合原流程；672batch2 EMA與固定評估、四best／last ZIP CRC及CPU FP32／SE hook存讀通過。程式32.17秒／鐘錶32.17秒不是辨識分數或正式耗時。報告reports/private/S4_2026-11-13_SE_PAIR_integration_review_v1/REPORT.md與audit.json。

正式AQ001原架構新對照→AR001單P3 SE，各60輪／640／train1 val2／workers0／seed20261029／train v5 560-913-60與val v4 120-246-12／anchor_t4／原anchors與AL/AA輸入hyp保持。兩組各從同一官方權重重啟，不讀合成權重或舊run續訓，不用test。使用者現在只執行本輪training_command.txt；訓練入口強制同版integration-report／console／輸出SHA，任一正式run存在就整批停止，任一組失敗不跑下一組，不覆寫／續訓／退CPU。預定runs/batches/AQAR_training_2026-11-13_v1與runs/experiments/AQ001、AR001交付時皆不存在；預留5–6小時只是依歷史估計，SE實際時間待測。

總表已新增兩筆「可開始，尚未執行」，117筆、正式完成55次不變，完成輪／最佳輪／分數／時間空白。registry JSON/CSV與review_notes版本化；總表2026-11-13_v4七頁讀回116460舊格，僅B3/E3/H3統計範圍延伸，其他舊值／公式／原生表格／凍結與樣式保持，四個受影響視圖版面PASS。角色Excel六頁各58筆與角色歷史維持原SHA，沒有合成成績灌入正式表。

src/training_registry.py僅新增AQ/AR未來架構比較分類、參數紀錄與整合PASS的待執行狀態，23項CPU紀錄測試PASS；報表程式不在訓練指紋內，實際訓練程式與配置完全未改，指紋仍同上，不須再GPU驗收。configs／preflight的PREPARED文字為封存快照，不改寫它；目前狀態依LATEST_SE_PAIR／整合報告與總表。LATEST_TRAINING_RECORDS保留AOAP為最近正式訓練分析，另列AQAR待執行；尚無AQAR正式結果。

1480原圖／正式TXT及實際v5／v4來源SHA保持；無新增審圖，未載模型或GPU／optimizer／推論／訓練，未操作CVAT／Docker或提交Git。兩組完成後依最佳EMA列整體與五角色P/R/AP50/AP50:95、原始矩陣、Bart/Maggie與Lisa↔Maggie取捨及時間成本，再同步三類表格與兩Excel並保留history。test v5轉換與乾跑仍獨立待辦。


## SE機械GPU核對PASS，AQ／AR正式入口已準備，待短整合驗收｜2026-11-13

使用者回覆SE GPU驗收完成。Codex純CPU核對SE_P3_device_2026-11-13_v1／原指紋e5f246…、62程式快照、8輸出SHA、共同566個state與合成輸入一致、8192新參數、P3實際接入、兩次SE非零有限梯度／更新、EMA兩次、NMS、672batch2合成驗證、權重具名hook存讀與兩ZIP CRC皆PASS；程式19.27秒／鐘錶19.15秒。報告reports/private/S4_2026-11-13_SE_P3_device_review_v1/REPORT.md與audit.json。此為合成，不是模型分數。

AQ001原架構新對照／AR001單P3 SE（reduction16）兩組入口src/run_se_pair.py與configs/SE_PAIR_V1.json、AQ001.json／AR001.json準備；各60輪、640、seed20261029、train v5／val v4、anchor_t4、AL／AA輸入hyp與原anchors保持，從同官方權重重啟，不續訓。21項不載模型CPU測試與資料乾跑PASS；新指紋7a552bf6499f8da63f2300f464131dc7115332b9e4822029c01b91cc8613cdea。

新入口使用實際train.train工廠／三SGD參數群／warmup／dataloader及存檔，原機械GPU尚未驗這些新路徑，因此需要另做短integration-check，不放寬或改寫舊PASS。每組僅16張合成train／2張合成val的一輪、正式影像更新0；核對首批增強輸入與target SHA、566共同起點、SE權重位於衰減群、非零有限梯度與實際變動、EMA／best／last存讀。第一步動量是warmup0.8，不誤當0.937。無新GPU／模型運算由Codex執行。

完整reports/private/S4_2026-11-13_SE_PAIR_preparation_v1/PLAN.md、preflight.json、cpu_tests.json、integration_command.txt與docs/SE_PAIR_TRAINING_PLAN.md，LATEST_SE_PAIR.json追蹤。使用者只先執行短整合；PASS核對後才建立總表待執行列並交付正式兩組連跑。正式命令內部DRAFT受同指紋integration-report強制保護，現在不執行。預定整合／正式批次及AQ／AR run皆未建立，沒有新成績；兩Excel／registry保持前次AOAP結案狀態115筆／正式55次／角色58次。

1480原圖／正式TXT SHA保持，實際train v5與val v4逐檔核對；未修改原vendor／pilot／舊GPU程式、舊run／權重、CVAT／Docker、Git或test標註。無新增審圖。test v5轉換與乾跑仍為獨立待辦。


## AO／AP完整分析與三類表格更新完成，可執行SE合成GPU驗收｜2026-11-13

AO001／AP001皆60輪、33600訓練batch、625次optimizer更新，train v5 560／913／60與val v4 120／246／12、MPS FP32／fallback0；來源／所有opt-hyp-effective／原anchors／GPU指紋／120輪fitness／600角色輪紀錄／最佳矩陣／四權重SHA與ZIP CRC核對PASS。最佳EMA為AO49／AP56，嚴格AP65.17%／64.72%，對照AL64.72%。AO較AL+0.45點，Bart AP流程Recall61.51→65.15、Maggie AP50:95 46.66→52.46，Marge／Lisa AP下降；固定矩陣背景FP49→24，Lisa↔Maggie6→2。AP幾乎持平且Bart Recall57.58，不採用5。單seed不宣稱顯著／穩定勝出；AO3保留候選待另提配對複驗。

報告reports/private/S4_2026-11-13_AOAP_review_v1/REPORT.md、summary.json、source_audit.json，聊天與報告均列五角色P／R／AP50／AP50:95；程式／鐘錶各AO148.30／148.30分、AP149.14／149.14分，批次297.45／297.45分並列。AP與矩陣不同門檻，不混算Recall；沒有新模型推論／GPU或test。

三類表格同步：總表七頁115筆／正式完成55次；角色Excel六頁各58筆（55訓練＋3固定重評）、角色歷史290筆。registry JSON／CSV、review_notes、超參數anchor_t歷史實測3／4／5已更新；總表版本2026-11-13_v3、角色表_v2，七舊檔history逐位元驗證。119108舊格與128成績格讀回、原有表格／凍結／欄寬與五獨立頁版面核對PASS，其他實驗registry列精確保持；21項registry測試PASS。

SE維持原anchor_t4與AL輸入設定，只比較架構，不同時換新配對門檻。新SE指紋仍e5f2468937d319bdbba84c83b0d3dc4523117658e414981a190dd7c806fd1369；AOAP完成檢查PASS、預定SE run不存在，原SE合成GPU命令可再次提供，見本輪SE_device_command.txt與SE_recheck.json。CPU核對不等於SE GPU實測；使用者現在執行src/check_se_p3_mps.py --execute後回覆，Codex核對結果才準備正式兩組入口。原SE20項測試不重複冒稱新模型PASS。

LATEST_TRAINING_RECORDS／LATEST_ANCHOR_THRESHOLD_V4／LATEST_SE_P3_PREPARATION已更新並保留before。原圖、正式標註、舊run／官方權重、CVAT／Docker與Git保持；無新增審圖。test v5轉換與乾跑仍為獨立待辦。


## 單SE P3獨立驗收入口已準備，CPU20項PASS，待使用者新GPU驗收｜2026-11-13

使用者「OK，你來規劃進行」已授權準備；AP仍未完整結束，因此先完成合成架構驗收入口，不鎖定正式訓練設定／run。新src/se_p3_runtime.py、src/check_se_p3_mps.py、configs/se_p3_architecture.yaml與SE_P3_DEVICE_V1.json，以及20項不載模型測試與資料乾跑PASS。AL實際opt／輸入hyp／effective／anchors與快照核對；train v5 560／913／60，val v4 120／246／12。指紋e5f2468937d319bdbba84c83b0d3dc4523117658e414981a190dd7c806fd1369；GPU未執行，不能以舊PASS替代。

train v5來源annotations/exports/train560_yolo_2026-11-03_v5/labels/train/；圖片data/datasets/simpsons800_split_v1/images/train/。正式labels/train仍是舊版，不是v5訓練來源，不自行置換；各正式run用圖片與指定標註的獨立副本。使用者詢問路徑已回覆。

只在RepConv102輸出接具名SE子模組／局部forward hook，256→16→256無bias、預期新增8192參數；既有層名與IDetect[102,103,104]保持。共同官方權重先載，SE後接且隔離CPU初始化亂數。GPU須實測共同state／合成輸入SHA相同、SE輸出確實送P3、非零梯度與更新、MPS FP32／fallback0、EMA與checkpoint存讀及固定評估；目前不宣稱實測通過或提升成績。

完整reports/private/S4_2026-11-13_SE_P3_preparation_v1/PLAN.md、cpu_tests.json、preflight.json、device_command.txt，docs/SE_P3_PREPARATION.md與LATEST_SE_P3_PREPARATION.json。GPU只用合成正空，control／se_p3各2次更新，正式影像更新0。入口先檢查AOAP完整批次／console與各60輪；未完成就停止，不建run／載模型。正式兩組訓練入口待AOAP結果分析與新GPU核對後準備，未預填新成績。

無新增審圖；800原圖＋680正式TXT共1480資料檔SHA保持，Finder .DS_Store不當資料內容，未更動任何舊GPU指紋。原vendor／pilot／AOAP入口保持，新SE檔不影響既有批次。未載模型／GPU／optimizer／推論／訓練，未安裝套件、操作CVAT／Docker或提交Git；兩Excel／registry與角色歷史無新增正式列。test v5轉換與乾跑仍是獨立待辦。


## val穩定錯誤15張三批目視完成，單一SE草案待確認｜2026-11-13

使用者同意建議後，src/review_val_v4_errors.py完成CPU乾跑與--write；三批各5張、39個穩定未正確真值框，人工框與三seed既有預測及局部圖均已目視。reports/private/S4_2026-11-13_val_v4_error_visual_review_v1/REPORT.md、review_v1.json、batch_01／02／03_reviewed_v1.html（內嵌圖片，可跨機）與NEXT_EXPERIMENT_OPTIONS.md保存。preparation.json為準備時快照，最終狀態以review_v1.json及LATEST_VAL_ERROR_ANALYSIS.json為準。

本輪15張role圖片數Homer12／Marge9／Bart10／Lisa8／Maggie7，任一15／至少兩位13／全五位4，身份／同框待確認0／0；每批及本輪累計見報告。新增全域去重0，val總累計仍120，66／38／45／32／18，任一108／至少兩位49／全五位6。三批CVAT編號依序[3,30,15,37,105]／[4,114,61,29,40]／[109,20,111,71,98]。未新增需修標註事項，不重開既有身份決議；模型預測不得取代人工真值。

可見難例包含遠近尺寸、遮擋與邊緣局部、非典型服裝／背向／倒立姿勢、重複角色及競爭類別；不能推論SE或P2必定有效。180／801同場景佔20框（Bart18、Homer2）；91／1093亦同場景。CVAT29相框Maggie有同類候選但三次配為Bart，不能說完全沒找到；CVAT37局部Bart三次判Lisa。此為挑錯子集，不能推估全val／test錯誤原因比例。

草案建議只在P3 RepConv102與IDetect間加一個SE，擬reduction16，P4／P5與anchors保持；先做原架構新對照／SE同seed兩組，後續視證據配對複驗。正式對照超參數須AO／AP結案與實際輸入／effective／snapshot核對後鎖定；新實驗編號／run未建、未批准實作。共同官方權重映射與不相容head一致性、新模組初始化及新GPU驗收是必要驗證，不能沿用舊PASS。下一步等待使用者確認提案範圍。

1482保護原圖／正式資料SHA不變，未載模型或GPU／新推論／optimizer／訓練；未改正式labels、舊run／權重、test、CVAT／Docker或Git。無新訓練結果，兩Excel／registry與角色歷史保持；test v5轉換與乾跑仍是獨立待辦。


## 新版val既有錯誤分析完成，尚未決定架構修改｜2026-11-13

使用者同意先核對最新候選並分析既有逐圖預測。src/analyze_val_v4_errors.py預設CPU乾跑／--write另版輸出，未載入torch或模型；三seed各120圖／246框／12空，738真值觀察及36格原始矩陣、來源SHA、正式TXT與既有resize回轉核對PASS。1482原圖／正式資料檔SHA不變。沒有新訓練、推論／GPU、test或CVAT操作，兩Excel／registry／舊run及權重保持。

報告reports/private/S4_2026-11-13_val_v4_error_analysis_v1/REPORT.md、CANDIDATES.md、summary.json、truth_errors.csv、cases_explained_v2.html。AA三seed新版嚴格AP67.54／66.46／63.29%；39固定真值框三次均未正確，Bart21／Lisa5／Marge5／Homer4／Maggie4。39框在15圖，其中原圖180／801同場景20框，不當20獨立場景；尺寸探索small3／medium22／large14，small全體僅5，不直接支持新增P2必能提升。

本輪重看CVAT8／30／45既有對照3張，新增去重0；Homer3／Marge1／Bart2／Lisa1／Maggie0，任一3／至少兩位2／全五位0。累計去重120，66／38／45／32／18，任一108／至少兩位49／全五位6，身份／同框待確認0／0。未目視全120錯誤原因。CVAT45同時Bart0.527與Homer0.319，既定一對一配對計錯類，不能稱沒有Homer候選。

盤點AO001有60輪與report，尚未本輪分析結案；AP001讀取時無report、33輪，不中斷／改寫。先保留AA已驗收候選，不宣告最終模型；下一步可分批檢視15張穩定出錯圖並準備單一架構可行性提案，SE／P2尚未確認實作。test v5轉換與乾跑仍是獨立待辦，未寫labels/test。


## test v5新匯出驗收通過，已封存未套用｜2026-11-13

使用者回報25已調整完畢、48／89再次確認OK。正常Save保存使用者既有標註後，重新匯出／下載Task6 CVAT for images 1.1含圖片，另版annotations/cvat/test120_manual_2026-11-13_review_v5/test120_review_2026-11-13_v5.zip；SHA516b4bf9f3c06f293df924b6f8bad05832de294096a91d1189857c78a03460dc。ZIP CRC、安全路徑、Task／Frame／尺寸／120圖SHA、五類框座標皆PASS，193框／13空。

v4→v5全120張只有25 Marge左緣419.92→328.30，手掌已入框；其餘119張保持。48／89與已接受v4相同；原六項修改及額外微調皆結案，待確認／待匯出核對0。相對v3共8張變更，其他112張保持。最新reports/private/S3_2026-11-13_test120_export_v5_review_v1/REPORT.md、acceptance_v1.json、v4_to_v5_changes.json及comparison.html；待確認清單_v8.md、LATEST_TEST_REVIEW.json與LATEST_TEST_AUDIT.json更新，歷史版本保留。

本次目視重點25共1張（Marge1、Maggie1，其餘0；任一1、至少兩位1、全五位0），新增去重0，累計仍120。累計Homer64／Marge37／Bart43／Lisa33／Maggie15，任一107／至少兩位44／全五位8，身份／同框待確認0／0。角色圖數可重疊非框數，全120角色集合重算一致。

僅人工標註驗收，680正式標註SHA維持，labels/test仍0；未改原圖／切分／舊run／權重、未執行模型／GPU或讀測試分數。後續若需正式YOLO test標註，另提轉換與乾跑／讀回方案，確認後套用，不自動匯入。AO／AP狀態不推定。

## test新版ZIP已下載歸檔，結構PASS，CVAT25／48／89待確認｜2026-11-13

使用者授權下載後，透過本機CVAT Task6新建匯出並下載test120_review_2026-11-13_v4.zip（CVAT for images 1.1含圖片），另版annotations/cvat/test120_manual_2026-11-13_review_v4/。SHA ce08e4b35ca203deb343e3f9ed0831b3deb4bc1bf75afb5ae09cafe04bc3d089；ZIP CRC／安全路徑、Task與Frame／120圖檔名尺寸SHA／類別座標合法核對PASS。190→193框，13空圖。

實質變更8張1／15／25／47／48／69／89／114，112張保持。預期六張中1／15／47／69／114對照通過；25新增Marge框左緣419.92仍未包到約330像素處的手掌，建議擴左緣。額外48 Homer上緣下移7.6像素、89 Marge左緣右移4像素，先前使用者說原框無問題，需確認保留，不擅自還原或接受。資料reports/private/S3_2026-11-13_test120_export_review_v1/REPORT.md、audit.json、semantic_review_v1.json、comparison.html與全120差異表，待確認清單_v7.md及LATEST_TEST_REVIEW.json同步。

本次新舊對照8張均屬本輪120張內，新增去重0、累計120。8張Homer5／Marge5／Bart4／Lisa2／Maggie3，任一8／至少兩位4／全五位2；累計64／37／43／33／15，任一107／至少兩位44／全五位8，身份／同框待確認0／0，內容待確認3。只人工覆核，未讀模型結果／分數或GPU；680份正式標註SHA保持，labels/test仍0。未套用新版或改寫舊run／權重；AO／AP狀態不推定。

## test120人工覆核決議全部收齊，6張待新匯出核對｜2026-11-13

使用者確認89／99無問題，另存batch_05/review_v2.json，撤回調整建議。最後一批CVAT100–119共20張已目視，114 Homer右側可見手掌／黑靴框界列疑點後，使用者即回覆「調整OK」，另存batch_06/review_v1.json與review_v2.json。全120張人工覆核與決議已收齊，身份／同框／框界待確認皆0；不等於新匯出已驗收。

已回報修正待匯出6張：1相框Bart、15 Homer下與左下緣、25 Marge、47 Bart手臂、69 Marge、114 Homer右框界。6／29維持不補，48／89／99維持原框，94沿用既有人物與框位決議。完整reports/private/S3_2026-11-13_test120_review_v1/CLOSEOUT_v1.md、待確認清單_v6.md、closeout_audit_v1.json，LATEST_TEST_REVIEW.json更新為ALL_120_USER_DECISIONS_COMPLETE_PENDING_EXPORT。

本批20／累計去重120／剩0。本批Homer13、Marge4、Bart4、Lisa6、Maggie2，任一19、至少兩位7、全五位0；累計64／37／43／33／15，任一107、至少兩位44、全五位8，無主角13。身份／同框待確認0／0。角色圖片數可重疊非框數，含使用者確認漏框角色；全120集合獨立重算一致。同角色多次出現不增加角色種類。舊來源190框不當修後框數，歷史120張不重加。

下一步Task6存檔並匯出最新完整標註，新ZIP另版歸檔後核對120圖SHA／Frame／類別／框座標、6張修改及其他114張額外差異，再討論正式套用；不先寫labels/test。680份正式標註與120原圖／舊匯出來源SHA維持，labels/test仍0。僅人工覆核，未操作CVAT／Docker、未讀模型結果／測試分數、未載模型／GPU，AO／AP安排保持且不推定狀態。

## test第4批決議已收、第五批80–99完成待CVAT89／99｜2026-11-13

使用者回報69已補Marge，另存batch_04/review_v2.json；第四批Marge6、全五位1，累計Marge24、全五位5，身份／同框待確認0。待新匯出核對增為1／15／25／47／69共5張，不稱本地正式標註已更新。

自動接第五批CVAT80–99，20張目視完成。89前方往右伸出的手臂／手掌疑屬Marge並在右框界外，需確認部位歸屬後決定擴框；99 Lisa右／下緣疑漏可見頭部與身體，建議核對。其餘18張暫無明顯問題。94（原圖270）查既有v3人工決議：左Hugo不標、右Bart身體向左延伸，原單框維持，不重開疑義。詳reports/private/S3_2026-11-13_test120_review_v1/batch_05/review_v1.json、review_with_notes_cvat.html、audit_v1.json及待確認清單_v5.md，LATEST_TEST_REVIEW.json已更新。

本批20／累計去重100／剩20。本批Homer11、Marge9、Bart11、Lisa5、Maggie4，任一19、至少兩位8、全五位3；累計51／33／39／27／13，任一88、至少兩位37、全五位8，身份／同框待確認0／0，框界待確認2。角色圖片數可重疊非框數；原匯出本批40／累計160框，不當新版已修框數；歷史120張不重加。

680份正式標註與120原圖／匯出來源SHA保持，labels/test仍0；僅人工覆核，未操作CVAT／Docker，未改資料／切分，未讀模型結果或測試分數、未載模型／GPU。AO／AP安排保持，不推定狀態。收到89／99決議後自動接最後一批CVAT100–119。

## test第3批決議已收、第四批60–79完成待CVAT69｜2026-11-13

使用者回報47已調整，48確認沒有問題。另存batch_03/review_v2.json；47待新匯出核對，48撤回擴框建議並維持原框。累計待匯出4張：1／15／25／47，未視為本地標註已更新。

第四批CVAT60–79共20張目視完成；中途問答後接續完成記錄，沒有重複加算。僅69左側少量藍髮／眼部／身體疑Marge漏標，待身份與部位歸屬確認，再決定是否另補；Maggie原框暫維持，避免混入另一角色。其餘19張暫無明顯問題。預覽reports/private/S3_2026-11-13_test120_review_v1/batch_04/review_with_notes_cvat.html、review_v1.json、audit_v1.json，待確認清單_v4.md及LATEST_TEST_REVIEW.json更新。

本批20／本輪累計去重80／剩40。本批Homer7、Marge5、Bart9、Lisa10、Maggie3，任一18、至少兩位10、全五位0；累計40／23／28／22／9，任一69、至少兩位29、全五位4，身份／同框待確認1／1（69是否五位同框）。疑Marge不計確認數，角色圖片數可重疊非框數，原匯出累計120框與回報修正後框數分開；歷史120張不重加。

使用者已澄清本次僅人工覆核，沒有拿測試集做模型檢查；本輪確實未讀模型預測／分數、未載模型／GPU。680份正式標註與120原圖／匯出來源核對不變，labels/test仍0，未操作CVAT／Docker或改資料／集合。AO／AP安排保持，不推定訓練狀態。69決議後自動接CVAT80–99。

## test第2批決議已收、第三批40–59完成待CVAT47／48｜2026-11-13

使用者回報25已補Marge、29同意維持不補，另存batch_02/review_v2.json；第二批Marge5、至少兩位同框4，身份／同框待確認0。CVAT1／15／25共3張待新匯出核對，不能當本地標註已更新。

自動接第三批CVAT40–59，20張已目視，待確認47 Bart向左伸出的手臂／手掌未完整入框、48 Homer框疑漏下方上衣與手臂，皆建議核對可見身體後擴框。其餘18張暫無明顯問題，未新增身份疑點。資料reports/private/S3_2026-11-13_test120_review_v1/batch_03/review_with_notes_cvat.html、review_v1.json、audit_v1.json；待確認清單_v3.md與LATEST_TEST_REVIEW.json更新。

本批20／累計去重60／剩60。本批Homer15、Marge9、Bart8、Lisa6、Maggie3，任一20、至少兩位10、五位全同框3；累計33／18／19／12／6，任一51、至少兩位19、全五位4，身份與同框待確認0／0，框界待確認2。原匯出本批41框／累計86框，與回報修改後框數分開。角色圖片數可重疊非框數，歷史120張不重加。

680份正式標註及120原圖／匯出來源重新核對不變，labels/test仍0。未操作CVAT／Docker、未改資料或集合、未讀模型預測／test分數、未載模型或GPU；AO／AP安排保持，不推定訓練狀態。收到47／48決議後自動接CVAT60–79。

## test第1批決議已收、第二批20–39完成待CVAT25／29｜2026-11-13

使用者回報CVAT1已補Bart、6同意維持不補、15已調整Homer下方與左下緣。另存batch_01/review_v2.json，Bart確認圖片數6→7，第一批身份／同框待確認歸0；1與15屬回報完成待新匯出驗收，不稱本地正式標註已更新。

依使用者既定偏好自動接第二批CVAT20–39，20張已目視，待確認25截斷綠裙／手臂疑Marge漏標，建議確認後補可見部分；29車內人物低解析度，建議維持不補。其餘18張暫無明顯問題。預覽reports/private/S3_2026-11-13_test120_review_v1/batch_02/review_with_notes_cvat.html與review_v1.json、audit_v1.json，待確認清單_v2.md與LATEST_TEST_REVIEW.json更新。

本批20／累計去重40，剩80。批次Homer8／Marge4／Bart4／Lisa3／Maggie2，任一15／至少兩位3／全五位1；累計18／8／11／6／3，任一31／至少兩位8／全五位1，身份與同框待確認皆2。25與29疑似身份不計確認數；含第一批使用者確認相框Bart。原匯出本批21框、累計45框，與回報修改後框數分開。歷史120張不重加。

680份正式標註及120原圖／匯出標註來源重新核對不變，labels/test仍0；不操作CVAT／Docker、不改資料與集合、未讀模型預測或test分數、未載模型或GPU。AO／AP安排維持，不推定訓練狀態。兩項決議收到後自動記錄並接CVAT40–59。

## test人工覆核第1批完成，待CVAT1／6／15決議｜2026-11-13

使用者要求先檢視測試集圖片。沿用已驗收Task6／Job6 Frame對照與test v3 120圖／190框／13空，固定按Frame順序六批各20張。本批0–19已看原圖及既有框，CVAT1右側相框疑Bart漏標、6車窗人物低解析度建議不補、15 Homer可見白色上衣疑未完整入框，待使用者確認後逐筆決定修正者，不自行操作CVAT／改標註。其他17張暫無明顯問題，非逐像素保證。

新入口src/prepare_test_review_batch.py先乾跑再--write，預覽圖片內嵌；reports/private/S3_2026-11-13_test120_review_v1/batch_01/review_with_notes_cvat.html、review_v1.json與audit_v1.json，待確認清單_v1.md及LATEST_TEST_REVIEW.json已保存。沒有建立正式labels/test，不改原圖／既有匯出／切分；未載模型或GPU，未讀歷史測試分數及逐圖預測，不把本輪疑點用於AO／AP調參。AO／AP訓練安排保留，不推定已開始或完成。

本批及本輪累計去重20張，剩100；Homer10、Marge4、Bart6、Lisa3、Maggie1，任一16、至少兩位5、五位全同框0，身份待確認2、同框待確認1。身份疑點不計確認角色，角色數可重疊不是框數；24框另列。歷史120張稽核不加進本輪20張。CVAT1／6／15決議收到後記錄並接下一批20–39。既有L001曾用test評估之歷史事實保留，此次只獨立人工標註覆核，不作新模型的未使用保留測試聲明。

## AO／AP新版GPU驗收核對PASS，可由使用者正式連跑｜2026-11-13

使用者完成AO001／AP001 device-check，Codex純CPU核對當前／封存指紋af5a84791de60fda502b92a2c88f623407f8866140ae1ccdcc014c8817ff41ef、116份程式快照、16份輸出SHA、官方權重及資料、兩組有效hyp與anchor配對數[15,15,20]／[15,25,35]、空例0、3種圖表釋放、640正空有限梯度與參數更新、SGD動量／衰減、672batch2 EMA2、NMS與原始矩陣、FP32存讀及兩合成權重ZIP CRC全部通過。MPS FP32／fallback0，每組2次合成更新、正式影像更新0。程式19.4106秒／鐘錶19.4078秒，合成0分不是模型品質成績。

AO001／AP001正式目錄及批次目錄確認不存在，30GiB空間門檻通過。使用者現在執行reports/private/S4_2026-11-13_AOAP_device_review_v1/training_command.txt即可依序兩組各60輪；anchor_t為3／5，沿用AL001（4）歷史對照，同seed20261029／640／平滑0／train v5 560圖913框60空／val v4 120圖246框12空，其餘設定固定。每組獨立從官方權重開始，不接合成／AL／前組權重；失敗停止，不覆寫、不隱含續訓、不轉CPU，不用test。預估合計約5小時，非保證。

驗收報告同目錄REPORT.md與audit.json；LATEST_ANCHOR_THRESHOLD_V4.json、LATEST_TRAINING_RECORDS.json與計畫已更新。正式成績目前仍空白，兩組完成後一次分析五角色與時間、更新兩Excel內三類表格。未新增審圖，Codex未import torch／執行模型或GPU，原run／資料／權重未變。

## AO／AP兩組anchor_t已準備，待新版GPU驗收｜2026-11-13

使用者選定兩組3／5、沿用AL001（4）對照，約5小時。新入口src/run_anchor_threshold_v4.py，configs/ANCHOR_THRESHOLD_VAL_V4.json及AO001／AP001.json、hyp.AO001／AP001.yaml；唯一訓練參數變更anchor_t，其他固定AL的seed20261029／60輪／640／train v5與val v4／平滑0，原anchors不變、停用重估，兩組獨立從官方權重開始，不接續AL或前組。AL是歷史單seed對照，不是本批重跑對照，小差距須複驗。

AA／AL純CPU追查：train／val清單與loader排序一致、前10批訓練預覽SHA一致、輸入／有效hyp與60輪lr／更新數一致，但第1輪訓練loss已小幅不同；原因未定，不能只歸因val選輪或斷言MPS。train913框尺寸檢查3／4／5平均配對2.83／3.90／4.69；3有2個Homer框無匹配，此為無增強幾何統計，不是模型Recall。詳細reports/private/S4_2026-11-13_anchor_threshold_proposal_v1/audit.json。

本次metrics.py只3處存圖後close，逐字核對差異，原檔另存before及舊run快照；共用批次入口新增指定流程派送，pilot新增合成anchor配對探針。舊GPU指紋不適用，舊AL入口仍拒用新版vendor；未改寫舊PASS或放寬歷史雜湊。

23項新CPU測試、21項registry回歸、680組完整資料副本／1360檔SHA與無symlink乾跑通過，沒有import torch／載模型／GPU。準備證據reports/private/S4_2026-11-13_AOAP_preparation_v1/、計畫docs/AOAP_TRAINING_PLAN.md；使用者下一步只執行同目錄device_command.txt，依序驗收兩組640正空合成、SGD動量／衰減、672batch2 EMA、FP32存讀、anchor正空配對與3種圖表釋放。GPU目錄runs/diagnostics/AOAP_device_2026-11-13_v1，待Codex核對後才提供正式連跑，預定runs/batches/AOAP_training_2026-11-13_v1及兩個獨立正式run。任一失敗即停止；不覆寫、不續訓、不轉CPU。

總表7頁115筆，新增2待GPU驗收、成績空白；正式完成53與固定重評3不變，角色表6頁56筆及角色歷史280筆保持原雜湊。registry／超參數說明同步，112682舊格、歷史列及新空值、版面驗收PASS，總表2026-11-13_v2及history保留。沒有新增審圖；train／val／test標註及原圖、舊run／權重、CVAT／Docker／Git維持。本批正式GPU尚未執行。

## AL／AM／AN訓練完成、分析與表格驗收PASS｜2026-11-13

三組均60輪／33600 batch／625次optimizer更新，同seed20261029、train v5（560圖／913框／60空）與val v4（120圖／246框／12空），各自從官方權重新開始。標籤平滑0／0.05／0.10，最佳EMA56／58／58，嚴格mAP64.72%／62.61%／64.51%；AM比AL低2.11點、AN低0.22點，後者Bart／Lisa／Maggie Recall下降，本輪不採用平滑、維持0。單seed三設定不可平均當複驗。

AA001既有EMA在val v4重評67.54%，高於AL新版同步對照64.72%；相同seed／輸入hyp／官方起始權重／train資料與vendor依賴已核對，差異原因未定，不把AL自動升為最佳，也不全歸因val或MPS。下一步建議先做不載模型的AA／AL資料與逐輪差異追查，再另提調參方案；不直接啟動新訓練／test。Matplotlib圖形累積警告未使本批失敗；未證明完全無資源影響，未來存圖後close修正須保留舊快照並重新判定驗收，不只隱藏警告。

來源／180輪與900角色列／矩陣／4080資料副本檔案SHA／162程式快照／6權重SHA與ZIP CRC驗收PASS。程式與鐘錶均約441.13分鐘（7小時21分）。完整reports/private/S4_2026-11-13_ALAMAN_review_v1/REPORT.md、summary.json、source_audit.json與delivery_audit.json。

總表7頁113筆，其中正式訓練53、固定重評3；角色Excel6頁56筆／角色，角色歷史280筆，registry JSON／CSV／判讀與超參數說明已同步。112467個舊格讀回、新增192成績格與版面驗收PASS，歷史列逐筆保持，history及兩Excel 2026-11-13_v1保留。維持依val版本分開比較。本次沒有新增審圖，未執行torch／模型／GPU；未更動資料、舊run、權重、test、Docker／CVAT或Git。

## AL／AM／AN三組新版GPU驗收核對PASS，可由使用者正式連跑｜2026-11-12

使用者已完成三組device-check，Codex純CPU核對當前／封存指紋、全部程式與輸出SHA、官方權重／資料、有效hyp、平滑cp／cn=1／0、.975／.025、.95／.05、640正空有限梯度及各2次合成更新、SGD動量／衰減FP32緩衝、672batch2 EMA2、NMS／矩陣、FP32存讀及三合成權重ZIP CRC全部通過。MPS FP32／fallback0，正式影像更新0；程式26.8848秒／鐘錶26.8810秒，非辨識成績。

AL001／AM001／AN001與批次目錄核對皆不存在，空間30GiB門檻通過。使用者現在可執行reports/private/S4_2026-11-12_ALAMAN_device_review_v1/training_command.txt，單一命令依序三組各60輪／同seed20261029／640／train v5與val v4，唯一組間變更label_smoothing；每組從官方權重重啟，失敗即停止、不覆寫、不續訓、不轉CPU。完成後一次分析及更新表格。報告同目錄REPORT.md與audit.json，LATEST_LABEL_SMOOTHING_V4.json已更新；Codex本輪未執行模型／GPU或test，正式成績未產生。

## AL／AM／AN三組標籤平滑正式訓練準備完成，待新GPU驗收｜2026-11-12

使用者交由Codex統一規劃並指定三組正式訓練；選定AL001對照epsilon0、AM001 0.05、AN001 0.10，唯一組間輸入變更為label_smoothing，非重跑已敗舊參數。三組同seed20261029／60輪／640／AA其餘輸入與官方原權重新開始，train v5 560／913／60、val v4 120／246／12。AL對照用新版val全程選最佳EMA，不把舊v3選輪的AA重評當完全相同對照。估7.5小時，非保證。

新入口src/run_label_smoothing_v4.py及configs/LABEL_SMOOTHING_VAL_V4.json，舊pilot僅3項相容擴充，不改vendor或放寬舊preflight。14項新CPU測試＋21項registry回歸、真實680組資料副本乾跑及SHA／無symlink檢查通過，未import torch／載模型／GPU。驗收需分別cp／cn=1／0、.975／.025、.95／.05，MPS FP32／fallback0、640正空合成2更新、672batch2 EMA與存讀。舊GPU PASS不得替代本批新指紋。

使用者下一步只執行docs/ALAMAN_TRAINING_PLAN.md第一段device-check，一次依序三組；Codex核對後才執行第二段正式連跑。新GPU根目錄runs/diagnostics/ALAMAN_device_2026-11-12_v1，訓練批次metadata根runs/batches/ALAMAN_training_2026-11-12_v1；AL／AM／AN正式各新run。預檢全部新路徑及30GiB緩衝，失敗即停、不覆寫、不續訓、不轉CPU，不接合成或前組權重。完整證據reports/private/S4_2026-11-12_ALAMAN_preparation_v1/，最新指標LATEST_LABEL_SMOOTHING_V4.json。完成後一次分析與更新兩Excel三類表格，新結果未預填，test不動。

## AA001三seed val v4重評完成、報告與三類表格更新｜2026-11-12

三組皆完整val120／246框／12空，原EMA58／60／50輪、train v5，MPS FP32／fallback0、零optimizer；固定權重重評非新訓練。來源／輸出SHA與全部逐圖、矩陣核對PASS。嚴格AP67.54%／66.46%／63.29%，平均65.76%（舊v3平均66.57%，−0.81點）；Bart平均Recall61.62%、Maggie68.33%。第一seed為AA家族本次較高分，不等於最終定稿。程式43.058秒、鐘錶43.058秒並列。完整報告reports/private/S4_2026-11-12_AA001_val_v4_review_v1/REPORT.md、summary.json與source_audit.json。無新增審圖、未操作test或新GPU。

使用者已同意後續統一val v4，依標註正確性而非挑高分版本；其他候選須同v4重評，不能跨v3／v4排名。原總表7頁110筆（正式訓練50筆不變，新增3重評）、角色表6頁53筆，角色歷史265筆，registry JSON／CSV與review_notes同步；history與兩Excel 2026-11-12_v1保留。110778舊格核對與192新增成績格、版面／公式錯誤掃描通過，未新增逐輪訓練列。統計與詳細驗收同目錄workbook_readback_audit.json、layout_audit.json。

下一步保留AA三seed新版基準，另提下一輪單一參數調整；尚未批准新數值或開始新訓練／test。LATEST_VAL_V4_REEVALUATION.json與LATEST_TRAINING_RECORDS.json已更新。

## AA001三seed val v4新GPU驗收核對PASS，可由使用者依序重評｜2026-11-12

使用者完成device-check，Codex純CPU核對preflight／當前指紋、所有封存程式、三權重／seed／EMA58／60／50輪、報告／console與每組輸出SHA、合成2圖1框／缺席None／原始矩陣重算全部通過。MPS FP32／fallback0／零optimizer／零正式影像，合計22.90秒。三組實際輸入hyp.yaml完全相同，僅原訓練seed不同；這次只固定權重重評。

可由使用者執行reports/private/S4_2026-11-12_AA001_val_v4_device_review_v1/evaluate_command.txt，單一命令依序三組val v4 120／246／12，失敗停止；新目錄AA001_val_v4_reeval_2026-11-12_v1核對不存在、空間足夠。三組完成後統一分析、保留v3歷史並更新表格，不預填v4成績。最新狀態LATEST_VAL_V4_REEVALUATION.json；此輪Codex未執行模型／GPU或test。

## AA001三seed的val v4重評已備妥，待使用者GPU驗收｜2026-11-12

使用者已澄清本次安排三組既有模型重評，不是新訓練。新入口src/reevaluate_aa001_val_v4.py與configs/AA001_VAL_V4_REEVAL.json固定AA001／S20261102／S20261103原最佳EMA58／60／50輪，train v5不變、同val v4 120／246／12，640／batch2／workers0／MPS FP32／fallback0及既定AP／矩陣協定。自動依序三組、失敗停止、零optimizer更新、不重新選輪次、不碰test，新run隔離副本與cache。12項CPU測試與真實資料／權重乾跑通過，未import torch／載模型／GPU。

使用者下一步只執行docs/AA001_VAL_V4_REEVALUATION.md的device-check單一命令，會依序驗三權重各2張64合成正／空例。Codex核對新版GPU report／SHA後才提供正式三組串接重評。舊驗收不替代新入口，沒有放寬舊雜湊。準備證據reports/private/S4_2026-11-12_AA001_val_v4_preparation_v1/PLAN.md、audit.json與preflight.json，最新指標LATEST_VAL_V4_REEVALUATION.json。GPU目錄runs/diagnostics/AA001_val_v4_device_2026-11-12_v1與正式AA001_val_v4_reeval_2026-11-12_v1交付時皆不存在。

三組完成後統一分析五角色、原始矩陣與平均，更新兩個Excel內三類表格，新列註明固定權重重評val v4，舊val v3歷史成績保持。現在不預填新分數，不新增訓練紀錄。

## val v4已正式置換，讀回PASS｜2026-11-12

使用者授權置換後，src/apply_val120_v4.py完成預設乾跑、--apply及重跑只讀驗證。正式data/datasets/simpsons800_split_v1/labels/val/現在是v4：120 TXT／246框／12空；新版annotations/exports/val120_yolo_2026-11-12_v4/labels/val/，舊120 TXT完整備份reports/private/S3_2026-11-12_val120_v4_apply_v1/before/labels/val/。僅7份變更（CVAT15、28、60、78、94、103、105），113份不改；120正式／新版SHA相等，120舊備份SHA與來源相等，1361受保護檔案SHA保持。三個LATEST val指標已更新且保存舊版。

報告同目錄REPORT.md、audit.json、readback_audit.json。沒有新增審圖；累計120圖，Homer66／Marge38／Bart45／Lisa32／Maggie18，任一108／至少兩位49／全五位6，身份／同框待確認0／0。框數87／39／66／34／20與圖片數分開。未改train／test、切分、舊run／權重，未執行模型／GPU。

下一步另準備新版v4重評入口、候選清單及CPU乾跑；使用者先執行新GPU驗收再重評。正式val已不同，舊244框入口及舊GPU PASS不能套用新版，不放寬舊雜湊保護。尚無新版GPU執行命令，勿用舊命令直接重跑。舊模型成績與Excel維持，重評分數須另列val版本。

## val120新匯出已確認接受，尚未套用正式標註｜2026-11-12

使用者回覆「都已確認OK」，CVAT28、60、103、105差異皆接受；29相框Maggie正確。新存S3_2026-11-12_val120_export_review_v1/acceptance_v1.json與ACCEPTANCE_v1.md，舊報告保留，最新指標改EXPORT_ACCEPTED_PASS_NOT_APPLIED。新版120圖／246框／12空標註，改變7張15、28、60、78、94、103、105，無待確認。ZIP歸檔SHA重核相符，舊240份原圖／正式標註SHA維持。

本次只保存決議與核對既有資料，未新增審圖。累計去重120，Homer66、Marge38、Bart45、Lisa32、Maggie18，任一108、至少兩位49、全五位6，身份／同框待確認0／0。正式labels/val仍舊版，未套用或執行模型／GPU，test未動。下一階段獨立保存新版YOLO標註並乾跑、讀回驗收，再確認套用方式與由使用者執行的候選統一重評，不能把本次接受稱為正式資料已更新。

## CVAT29最新人工更正：相框Maggie正確｜2026-11-12

使用者確認CVAT29相框是Maggie，先前誤會；原v3及新匯出maggie_simpson皆正確，撤回改Lisa要求與來源差異疑點。另存新匯出驗收目錄CVAT29_decision_v1.json、DECISIONS_v1.md及待修清單_v10.md，最新指標已更新。Maggie確認圖片數恢復18；累計去重120，Homer66、Marge38、Bart45、Lisa32、Maggie18，任一108、至少兩位49、五位全同框6。此次只更新決議與重算既有紀錄，未新增審圖。

仍待確認CVAT28、103微調是否保留、60與105框界；新版246框／12空標註未套用正式labels，未執行模型／GPU。

## val120新匯出已下載，結構通過，內容差異待確認｜2026-11-12

使用者授權後已由CVAT Task5匯出CVAT for images 1.1含圖片，下載val120_review_2026-11-12_v1.zip，另版歸檔annotations/cvat/val120_manual_2026-11-12_review_v1/，SHA已核對。全120張圖片SHA一致，Frame與尺寸／框結構合法，244→246框、12空標註。改變7張：15、28、60、78、94、103、105；113張未實質改變。

內容仍需釐清：28與103有約1.7–1.8像素微調但先前決議維持；29相框匯出仍為Maggie（前景為Lisa）；60只左移1.68像素，手部涵蓋待確認；105新增頂部Homer並修改3個Bart框，前排最右Bart未變。不能宣告新版內容PASS。詳細reports/private/S3_2026-11-12_val120_export_review_v1/REPORT.md與comparison.html，最新指標已更新。尚未套用正式labels/val，舊240檔SHA維持，無模型／GPU、test、Docker或Git操作。

## val120人工決議已收齊，待新版匯出驗收｜2026-11-12

CVAT54下方人物使用者確認為爺爺，58不是Maggie，均維持不補；94已補Homer框，待匯出核對。另存batch_06/review_v2.json、待修清單_v9.md、CLOSEOUT_v1.md及closeout_audit_v1.json，最新指標已更新。120張初步目視及疑點決議完成，身份／同框待確認0／0；累計Homer66、Marge38、Bart45、Lisa32、Maggie17，任一108、至少兩位49、五位全同框6。此次僅保存人工決議，沒有新增審圖。

已回報修正待匯出驗收共5張：CVAT15、60、78、94、105；CVAT29原Lisa正確，撤回待修要求，但需核對線上回報與舊本地v3 class4差異。下一步使用者儲存Task5並匯出CVAT for images 1.1含圖片完整val120，新ZIP下載後助理另版歸檔、全120差異與五項修正驗收，不先覆寫正式labels/val。驗收後再討論套用及候選統一重評，不動test。240個原圖／正式標註SHA維持，未執行模型／GPU。

## val120全批初步目視完成，仍待人工決議與匯出驗收｜2026-11-12

CVAT29使用者確認線上原Lisa標註正確，撤回改類別要求，另存batch_04/review_v4.json；本地凍結v3相框class4與線上回報之差異待新匯出核對，不改寫來源。CVAT60已調整Bart手部，另存batch_05/review_v2.json。已回報修改待驗收共4張：15、60、78、105。

第六批20張已逐圖檢視，累計120／120，無重複；待確認CVAT54下方局部頭部、58背景相框、94左側身體身份／是否補標。初步目視完成不等於新版標註PASS。詳細統計見batch_06/REPORT.md，預覽review_with_notes_cvat.html；待修清單_v8.md及最新指標已更新，歷史版本保留。240個原圖／正式標註SHA維持一致，未執行模型、改正式標註或操作CVAT。下一步先收齊三項決議，再安排整組val匯出核對，不先重評候選或碰test。

## 第四批決議與第五批覆核｜2026-11-12

CVAT109原四位身份由使用者確認正確，Marge身體被遮擋，維持原框；撤回助理類別／擴框疑慮，另存batch_04/review_v3.json，補回Homer、Bart、Maggie各1圖片及同框1圖片。CVAT29照片Lisa類別尚待修正。

第五批20張逐圖目視完成，累計100／120，剩20；待確認CVAT60的Bart持相框手部是否超出左框界。詳細統計及逐圖判讀見batch_05/REPORT.md，預覽review_with_notes_cvat.html；待修清單_v7.md與最新指標已更新，舊版保留。CVAT15、78、105待匯出核對。原120圖及120份正式val標註SHA維持，未啟動模型或修改正式標註。

## 第四批身份決議更新｜2026-11-12

CVAT29相框人物由使用者確認為Lisa，需將原Maggie類別4改為Lisa類別3，尚未回報完成修改，不視為已驗收。該圖前景已有Lisa，圖片統計不重複增加。CVAT109高藍髮人物確認Marge；其餘原Homer／Maggie／Bart三框及Marge身體框範圍待確認。另存batch_04/review_v2.json、待修清單_v6.md並更新最新指標；未新增審圖、未改正式標註。累計仍80／120，身份待確認1張、同框待確認1張。

## 第三批人工決議與第四批覆核｜2026-11-12

CVAT28頭頂細節曾被助理誤認為蝴蝶結，使用者指正後撤回建議、維持原框；CVAT103凸出的是筆頭、65手指正常且杯子不需納入，均維持。CVAT105使用者已調整，與15、78共3張待新匯出驗收。決議另存batch_03/review_v2.json。

第四批20張已逐圖目視，累計80／120，剩40。待確認CVAT29相框Maggie身份及109多個類別／框範圍，未確認身份不計入確認角色數。詳見batch_04/REPORT.md、review_with_notes_cvat.html及待修清單_v5.md，最新指標已更新且舊版保留。120圖與120標註SHA維持一致，未執行模型或改正式標註。

## 驗證集第三批覆核｜2026-11-12

CVAT84依前述建議維持相框不補，不代表認定非主角；batch_02/review_v3.json保存決議。第三批20張已逐張檢視，待確認CVAT28蝴蝶結、103手指、65前伸手部及105重複人物漏框／框界。CVAT15、78已由使用者修正，待匯出核對。本輪累計60／120，剩60。詳細統計與逐圖紀錄見batch_03/REPORT.md，預覽review_with_notes_cvat.html，待修清單_v4.md及LATEST_VAL_REVIEW.json已更新。來源120圖與120份標註SHA維持一致，未改正式標註或使用模型。

## CVAT15修正回報與CVAT84辨識限制｜2026-11-12

CVAT15使用者回覆已調整，與CVAT78同列待新匯出核對（共2張），尚非座標驗收PASS。CVAT84使用者肉眼無法辨識，助理重看既有原像素放大後亦無法可靠確認照片人物；建議相框維持不補，待使用者決議，不猜測身份。新存batch_02/review_v2.json及待修清單_v3.md，最新指標已更新，舊版保留。

本次僅重看CVAT84，未新增去重審圖；第二批仍20張、累計40／120。角色與同框統計不變，CVAT84身份／同框仍各待確認1。未改正式標註或執行模型。

## 驗證集第一批決議與第二批完成｜2026-11-12

使用者確認CVAT90（圖片45）無需調整、CVAT78（圖片108）已擴大腳部標框、CVAT26（圖片244）無需調整。三項已另存batch_01/review_v2.json，原v1保留；CVAT78標為使用者已修正、待新匯出覆核，不視為座標驗收PASS。CVAT26維持原框、不新增腳部身份。

依使用者偏好澄清後自動續批，第二批20張已逐圖目視，18張暫未見明顯異常。待確認CVAT15（圖片557）Marge夜帽是否延伸原框上緣至畫面邊界、CVAT84（圖片391）背景照片人物身份。CVAT119放大後確認Marge手在框內，托盤屬持物，不要求擴框。後續畫面／清單／聊天一律以CVAT Task5／Job5的Frame ID優先，sample_id僅保留對照。預覽已改CVAT標題並附局部放大，原圖與既有框不改。

本批20／累計40張，Homer12／20、Marge6／12、Bart6／16、Lisa5／10、Maggie1／2；任一主角18／35、至少兩位同框6／13、五位全同框1／2；身份／同框待確認本批與累計各1（CVAT84）。角色數是圖片數不是框數，未知照片不增加確認數。尚餘80張未覆核。

最新reports/private/S3_2026-11-12_val120_review_v1/batch_02/review_with_notes_cvat.html、REPORT.md、review.json、audit.json，待修清單_v2.md合併前後批狀態，LATEST_VAL_REVIEW.json已更新且保留前版。兩批40張不重複；120張原圖與120份正式val標註SHA仍一致。此預覽維持v3底稿，不會即時反映使用者在CVAT78的線上修改。

下一步待CVAT15、84回覆後續第三批；CVAT78後續完整匯出再核對。未啟動模型／GPU、未操作CVAT改框、未變更正式labels／切分／訓練Excel。以下第一批待決議等文字保留歷史，以本節為準。

## 驗證集第一批20張目視覆核｜2026-11-12

AJ／AK分析已結案後，使用者授權開始val第一批。固定sample_id升冪分六批各20張，首批ID 8／15／20／27／45／46／63／74／91／92／108／142／169／173／180／201／202／244／249／260，原48框；逐圖查看原圖與人工框，未讀模型分數。20張中17張暫未見明顯異常，45（Frame90）紫色配件歸屬與框界、108（Frame78）桌下可見鞋部、244（Frame26）前景腳部歸屬與框界共3張待使用者確認，修正者未指定。91初步疑點放大後撤回，Lisa腳部已在框內，不要求修。

本批／本輪累計去重均20張，五角色出現圖片數Homer8／Marge6／Bart10／Lisa5／Maggie1，任一17、至少兩位7、五位全同框1；身份待確認1（244腳部歸屬），同框待確認0。重複鏡像不增加角色種類，歷史val v3的120張不再加總。其他100張本輪尚未檢視。

預覽reports/private/S3_2026-11-12_val120_review_v1/batch_01/review_with_notes.html，原圖與人工框圖片內嵌，可單檔攜帶；localhost的CVAT連結只指向開檔電腦。REPORT.md、review.json、audit.json及根目錄待修清單_v1.md已保存，LATEST_VAL_REVIEW.json定位。manifest120.json凍結120張順序與來源SHA，Frame依昨日Task5／Job5實際匯出表，不以排序猜測。乾跑、資料讀回、240份影像／標註SHA保護、20卡／40份內嵌圖片驗收通過。

先等45／108／244的使用者決議，再更新清單與繼續下一批；不可將AI疑點直接當正式修正。原圖、正式labels、歷史版本、訓練程式、權重及兩份訓練Excel未改，未操作CVAT或執行模型／GPU。本輪為既有影像重新覆核，沒有新增來源圖片。術語：內嵌圖片指將圖片資料直接放進HTML，不依賴原電腦檔案路徑。

## AJ001／AK001 Focal Loss初篩結案｜2026-11-11

兩組各完整60輪、33,600批／625次更新，seed20261029、v5 train560／913框、原val120／244框、640／MPS FP32、官方權重重新開始。最佳EMA AJ第60輪mAP50:95 43.75%、AK第58輪40.26%，相對AA001第58輪68.33%分別−24.58／−28.07百分點。AK最後第60輪40.05%不得與最佳輪混用。已核對實際opt、輸入與有效hyp、資料／權重／程式快照／新版GPU指紋、60輪fitness及最佳矩陣、best／last SHA。

兩組Maggie AP流程Recall4.26%／4.41%、固定conf0.25矩陣正確框皆0；背景誤報29→47／51、Bart↔Lisa錯認2→23／19。Lisa↔Maggie錯認4→2不能單看當改善，Maggie TP也12→0。Focal同時包裝分類與物件存在兩路且啟用alpha0.25，loss尺度不同，不以較低loss當能力提升。維持AA001主要基準與fl_gamma0，不採用AJ／AK、不直接追加相同seed或輪數；不推論所有Focal設定無效。

報告reports/private/S4_2026-11-11_AJAK_review_v1/REPORT.md，含三組完整五角色四項成績、原始矩陣、時間；summary.json、source_audit.json、delivery_audit.json保留來源SHA與讀回證據。AJ04:44:35～07:15:16、AK07:15:19～09:47:43（台灣時間），鐘錶150.69／152.40分，合計303.09分，程式時間另列。

三類表格已同步更新。總表2026-11-11_v3七頁／107筆／正式50次；角色Excel同v3六頁各50次，並排與獨立角色各1000分數逐值核對，舊103筆與舊Excel列值保留；歷史Markdown50次／250筆、registry JSON／CSV及review_notes保留history。超參數說明保留67項，fl_gamma歷史實測已納入0／1／2，不再標示AJ／AK待結案。

下一步依已同意計畫，六批各20張覆核val120，先列問題再逐筆決定修正者；需修時另存新版並一致重評候選，再談後續調參。本輪未新增目視、標註變更、模型載入／推論／GPU或test調參。CVAT Task #5／#6上傳讀回已完成，相關紀錄保留於下方。以下AJ／AK待完成文字均為歷史，不需重跑訓練。

## val／test CVAT匯入與讀回已通過｜2026-11-11

Task #5／Job #5驗證集120張／244框／12無框，Task #6／Job #6測試集120張／190框／13無框，均在Simpsons Project #2。兩份CVAT for images 1.1含圖片匯出已成功下載，240張圖片SHA、尺寸、檔名、每圖類別／框數與座標核對PASS。val／test座標最大誤差0.001120／0.000800像素；屬匯出精度。680份既有正式labels SHA未變，未建立正式labels/test。240列實際Frame對照已保存，不推測舊任務Frame。

完整報告reports/private/S3_2026-11-11_val_test_cvat_import_v1/REPORT.md，最新狀態import_status_v2.json，稽核與240列對照在readback_audit_v1/audit.json及frame_mapping.csv。原待下載狀態保留歷史。準備／驗收程式預設乾跑、禁止覆寫。這次無新增目視審圖、身份決議、框線修正、模型／GPU、Docker或Git操作；不新增訓練成績。

下載障礙已定位為NeatDownloadManager攔截且連不上桌面程式；使用者暫停後成功，已提醒恢復，實際恢復待確認。下一步維持先完成Focal Loss分析，再六批各20張覆核val，先列問題、逐筆決定修正者。新CVAT任務只是既有v3副本，不能自動將後續改框套用正式labels。下方待驗收狀態均為歷史。

## val／test CVAT副本已匯入，讀回待完成｜2026-11-11

使用者已明確授權上傳圖片與既有標註。已在本機CVAT Simpsons Project #2建立val Task #5／Job #5及test Task #6／Job #6，各120張，沿用五類，Lexicographical排序、quality100。兩組v3標註匯入均在Requests顯示Finished；原圖、來源標註與正式labels未改。準備乾跑與240張／434框上傳包逐位元核對通過，來源及保護雜湊見reports/private/S3_2026-11-11_val_test_cvat_import_v1/preparation.json。

兩組CVAT for images 1.1含圖片匯出已Finished，但下載遭取消，原生應用控制逾時；使用者提供Computer Use設定圖，Screenshots仍Allow、Accessibility已Done。需完成權限後繼續下載及逐圖／座標／圖片SHA／Frame ID讀回。尚不得宣稱CVAT讀回驗收PASS或猜測Frame ID。不得重建任務／重複匯入。狀態見同目錄import_status.json。無新增審圖、推論或GPU。下方不操作CVAT規則由本次明確授權限縮例外，其他Docker／舊任務保護仍在。

## 超參數說明與val120覆核順序｜2026-11-11

已依使用者要求在訓練總表新增「超參數說明」，目前七頁、103筆紀錄／48次正式完成。67項說明涵蓋全部30項hyp及37項訓練／評估設定，包含輸入與實際值、正式歷史實測、原理、白話、應用及來源。來源reports/private/training/hyperparameter_guide.json已整合既有builder，後續更新須保留。原六頁的值、公式、樣式及版面讀回一致，摘要103／48／2，版面驗收通過。版本2026-11-11_v2，舊版保留history。詳見reports/private/S4_2026-11-11_parameter_guide_v1/REPORT.md及audit.json。角色檔仍維持六頁，這次無新增訓練成績。

使用者確認後續順序：先完成AJ001／AK001 Focal Loss分析，再分六批各20張覆核val120，先列問題清單，再逐筆決定修正者；原標註同仁規範疑義先釐清，未確認不改正式標註，Codex不操作CVAT或聯絡他人。需修時另存新版，凍結後讓本輪所有取捨候選在同一val版重評，再議模型與測試。計畫docs/VAL120_REVIEW_PLAN.md，本次無新增審圖／未修改labels。最新val v3原已通過，保留原決議與來源。

本次檢查AJ001有preflight，AJ／AK尚未見完整report.json，不能預填成績或視作結案。訓練進度以使用者及後續實際檔案為準。與AJ001 preflight的52個執行檔雜湊一致，本次文件／表格更新不影響該訓練快照。GPU與推論一律由使用者執行。

現有test曾於2026-11-04評估L001，已非未使用的保留資料；本輪仍只用val調參，若需真正全新保留集另提案，不自動收集或改切分。下方為歷史狀態，最新說明以此段及計畫為準。

## AJ001／AK001 已備妥，待新版GPU驗收｜2026-11-11

以AA001為基準，核對本機實作後，Codex選定fl_gamma0→1.0／2.0；分類與物件存在兩路均啟用FocalLoss，預設alpha0.25。75項準備測試、4項回歸測試、21項總表測試與兩組資料乾跑通過。使用者先執行新版GPU驗收，Codex核對gamma／alpha與兩路啟用證據後，再由使用者正式連跑。詳見 reports/private/S4_2026-11-11_AJAK_preparation_v1/PLAN.md。

## AH001三seed複驗結案｜2026-11-11

兩組新增訓練均完成60輪。三對同seed mAP50:95差異依序−0.41／−2.39／+3.12百分點，AA001平均66.57%→AH00166.67%，只一對提高。Bart平均Recall61.62%→63.89%，但Homer87.28%→82.15%、Marge75.86%→70.26%。背景誤報三組合計101→111、Lisa↔Maggie錯認11→8。保留AA001主要基準，AH001作角色取捨參考，本設定暫不追加seed。完整六組與五角色分數見 reports/private/S4_2026-11-11_AH_repeats_review_v1/REPORT.md。

三類表格已同步更新。原訓練總表2026-11-11_v1共103筆／48次正式完成；角色Excel2026-11-11_v2含並排總覽與五獨立分頁，各48次，並排與獨立分頁各960分數逐值讀回一致，配對對照名稱含seed。歷史Markdown48次／240筆同步更新，原版本保留。

## AH001兩組配對複驗入口完成｜2026-11-10

AH001_S20261102／AH001_S20261103已加入Python入口，與同seed AA001比較，衰減均0.00025，採同一設定不同seed確認穩定性。使用者已理解並同意複驗。73項準備測試、4項回歸測試、21項總表測試與兩組資料乾跑通過，限定seed、官方fresh start、結案模擬檔及舊報告拒絕核對通過。由使用者先跑兩組新版GPU驗收，Codex核對後再正式連跑。詳見 reports/private/S4_2026-11-10_AH_repeats_preparation_v1/PLAN.md。

## 三類表格與角色獨立分頁完成｜2026-11-10

依使用者追加要求，每次訓練後同步整理三類表格，實際維護兩個Excel檔。訓練實驗總表.xlsx持續更新原六頁；五位主角訓練成績.xlsx包含並排總覽與Homer／Marge／Bart／Lisa／Maggie獨立五分頁。均列參數調整原值／新值、對照組、seed與最佳輪。角色檔2026-11-10_v2已補全46次正式實驗，各角色46筆，920筆獨立分頁分數逐值讀回，並排總覽與v1逐值一致，六表篩選與固定窗格通過，五角色版面檢查完成。原總表99筆／正式46筆持續保留。

下一輪規劃兩組AH001配對seed20261102／20261103，對照同seed AA001，唯一參數差異為衰減0.0005→0.00025，固定60輪／640。目的為確認Bart提升及其他弱項代價，預估兩組約5小時。詳見 docs/AH001_REPEAT_PLAN.md；此輪目前完成規劃，入口及新版GPU驗收待準備。

## 雙 Excel 持續維護與下一輪規劃｜2026-11-10

使用者確認原有訓練實驗總表持續更新，另加五位主角訓練成績.xlsx。新增檔以單工作表每次實驗一列，五角色各四項分數並排，包含對照組、本次調整參數原值／新值、seed與最佳輪。已補46次正式訓練，920筆分數逐值讀回、46筆參數註記及固定窗格通過，版面檢查完成。原六頁總表99筆／正式46筆已核對。以後兩份Excel、歷史Markdown與registry同步更新並保留history。

下一輪規劃為AH001 seed20261102／20261103，分別對照同seed AA001，僅改weight_decay0.0005→0.00025，預估兩組約5小時。詳見 docs/AH001_REPEAT_PLAN.md，尚未加入新入口或啟動運算。

## 每次訓練固定獨立列出五角色成績｜2026-11-10

使用者要求自本次起，每次正式訓練分析的聊天回報與報告，分別列出Homer／Marge／Bart／Lisa／Maggie的Precision、Recall、AP50、AP50:95，附實驗編號、seed、最佳EMA輪次與訓練標註版本。同步更新 reports/private/training/五位主角歷史成績.md、registry JSON／CSV與六頁訓練總表，保留history並讀回核對。批次逐組列出，配對seed複驗另列各組與平均。已寫入AGENTS.md成為後續接手規則。

## 五位主角歷次成績獨立整理｜2026-11-10

依使用者要求，將46次正式訓練的五角色各自獨立列出，共230筆，每筆含seed、最佳輪、訓練標註版本及Precision／Recall／AP50／AP50:95、來源連結。檔案 reports/private/training/五位主角歷史成績.md。由既有總表整理，來源SHA、角色真值框數、最佳輪及230筆筆數核對通過。訓練總表六頁維持，現有「各角色表現」亦保留全部歷史成績。

## AH001／AI001初篩結案，AH001複驗提案｜2026-11-10

兩組完整60輪。val120最佳EMA mAP50:95為67.92%／66.83%，AA001為68.33%。AH001 Bart Recall62.12%→71.21%，但Lisa／Maggie Recall下降、背景誤報29→43；AI001 Maggie Recall75%→60%。維持AA001衰減0.0005為基準，建議AH001另兩seed配對複驗以確認取捨，待使用者確認；AI001結束初篩。詳見 reports/private/S4_2026-11-10_AHAI_review_v1/REPORT.md。

總表2026-11-10_v2共99筆、46筆正式完成，舊95筆逐值一致，保留history與版本，六頁及摘要公式讀回通過。

## AH001／AI001 已備妥，待新版 GPU 驗收｜2026-11-10

以AA001為基準，Codex選定weight_decay0.0005→0.00025／0.001，原batch1／accumulate64／nbs64的倍率為1。72項準備測試、4項回歸測試、21項總表測試與兩組資料乾跑通過。新版GPU合成驗收核對實際衰減、SGD動量與MPS FP32緩衝區，使用者執行後由Codex核對，再正式連跑。詳見 reports/private/S4_2026-11-10_AHAI_preparation_v1/PLAN.md。

## AF001／AG001初篩結案｜2026-11-10

兩組完整60輪。val120最佳EMA mAP50:95為65.81%／64.17%，AA001為68.33%。AF001 Lisa Recall提高但Maggie AP下降、背景誤報29→42；AG001 Lisa↔Maggie錯認4→2，但Bart／Maggie Recall下降。維持AA001 momentum0.937／cls0.375／obj0.7／box0.05，兩組暫不追加seed。詳見 reports/private/S4_2026-11-10_AFAG_review_v1/REPORT.md。

總表2026-11-10_v1共95筆、44筆正式完成，舊91筆逐值一致，保留history與版本，六頁及摘要公式讀回通過。

## AF001／AG001 已備妥，待新版 GPU 驗收｜2026-11-09

以AA001為基準，Codex選定momentum0.937→0.90／0.97，其他設定固定。70項準備測試、4項回歸測試、21項總表測試與兩組資料乾跑通過。新版GPU合成驗收加入各組實際SGD動量／Nesterov與MPS FP32動量緩衝區檢查，使用者執行後由Codex核對，再由使用者正式連跑。詳見 reports/private/S4_2026-11-09_AFAG_preparation_v1/PLAN.md。

## AD001／AE001初篩結案｜2026-11-09

兩組完整60輪。val120最佳EMA mAP50:95為64.09%／67.30%，AA001為68.33%。AE001的Bart Recall62.12%→65.84%，但Maggie75%→62.37%、背景誤報29→47。維持AA001 box0.05／cls0.375／obj0.7，兩組暫不追加seed。詳見 reports/private/S4_2026-11-09_ADAE_review_v1/REPORT.md。

總表2026-11-09_v2共91筆、42筆正式完成，舊87筆逐值一致，保留history與版本，六頁及摘要公式讀回通過。

## AD001／AE001 已備妥，待新版 GPU 驗收｜2026-11-09

以AA001為基準，Codex選定box0.05 → 0.0375／0.0625，每組只改box，cls0.375／obj0.7固定。68項準備測試、4項回歸測試、21項總表測試與兩組資料乾跑通過，結案模擬檔及錯誤有效box拒絕通過。使用者先執行新版GPU驗收，Codex核對後再由使用者正式連跑。詳見 reports/private/S4_2026-11-09_ADAE_preparation_v1/PLAN.md。

## AB001／AC001初篩結案｜2026-11-09

兩組完整60輪。val120最佳EMA mAP50:95為63.23%／65.67%，AA001為68.33%。AB001的Bart／Maggie表現下降；AC001的Lisa↔Maggie錯認4→1，但Maggie Recall75%→65%、背景誤報29→36。維持AA001 obj0.7／cls0.375為本輪基準，兩組暫不追加seed。詳見 reports/private/S4_2026-11-09_ABAC_review_v1/REPORT.md。

總表2026-11-09_v1共87筆、40筆正式完成，舊83筆逐值一致，保留history與版本，六頁及摘要公式讀回通過。

## AB001／AC001 以 AA001 為基準已備妥｜2026-11-08

承接使用者同意繼續調參，本輪以 AA001 cls0.375 為基準，Codex 選定 obj0.7 → 0.55／0.85，其他輸入及評估固定。68項準備測試、4項分類／seed／基準繼承回歸測試、21項總表測試與兩組資料乾跑通過。新版核心需使用者分別 GPU 驗收，Codex 核對後再由使用者連跑。詳見 reports/private/S4_2026-11-08_ABAC_preparation_v1/PLAN.md。

## AA001 三 seed 複驗結案，候選建議待確認｜2026-11-08

三對同 seed 的 val120 mAP50:95 均提高，L001 平均64.88% → AA001 66.57%，增加1.68百分點。Maggie 首跑改善未在另兩組重現，平均 Recall 約68.33%持平。Bart／Lisa 平均 Recall 61.99%／82.56% → 61.62%／80.88%。背景誤報三組合計102 → 101，Lisa↔Maggie 錯認10 → 11。建議 AA001 cls0.375 列整體 AP 優先候選，L001保留對照，採用待使用者確認。詳見 reports/private/S4_2026-11-08_AA_repeats_review_v1/REPORT.md。

總表2026-11-08_v2共83筆、38筆正式完成。舊79筆實測與來源保留，AA001判讀更新為三seed結果，六頁及摘要公式讀回通過。

## AA001 兩組配對 seed 複驗已備妥｜2026-11-08

AA001_S20261102／AA001_S20261103 與既有同 seed L001 配對，唯一設計差異為 cls 0.3 → 0.375。共用 AA001 輸入 hyp，有效 cls 0.0234375。68 項準備測試、3 項分類結案及 seed 回歸測試、21 項總表測試及兩組資料乾跑通過。使用者先執行兩組新版 GPU 驗收，Codex 核對後再執行正式連跑。詳見 reports/private/S4_2026-11-08_AA_repeats_preparation_v1/PLAN.md。

## Z001／AA001 初篩結案｜2026-11-08

Z001 完成 60 輪後結案檢查失敗，已使用既有權重補驗收，原失敗檔保留。AA001 新版獨立完成 60 輪。val120 最佳 EMA mAP50:95 為 66.12%／68.33%，L001 為 66.44%。AA001 Maggie AP50／Recall 77.91%／75.00%，背景誤報 44 → 29，但 Bart Recall 63.64% → 62.12%，Lisa↔Maggie 錯認 3 → 4。建議下一批以 seed 20261102／20261103 對 AA001 複驗，L001 保留對照與目前已選候選。詳見 reports/private/S4_2026-11-08_ZAA_review_v1/REPORT.md。

總表 2026-11-08_v1 共 79 筆、36 筆正式完成，舊版保留，舊 74 筆逐值一致，六頁與摘要公式讀回通過。Z001 原報錯及補驗收來源有明確追溯，總表工具 21 項測試通過。

## Z001 完成 60 輪後結案檢查失敗，待補驗收｜2026-11-08

原因為結案檢查誤把有效 cls 0.0140625 比對輸入 0.225，現已修正並新增 2 項回歸測試。68 項既有準備測試與 Z001／AA001 資料乾跑通過。Z001 舊成果保留，使用者以 src/recover_z001.py 補驗收既有權重，成果另存新目錄。AA001 尚未啟動，需新核心 GPU 驗收後獨立執行。詳見 reports/private/S4_2026-11-08_Z001_recovery_preparation_v1/REPORT.md。

## Z001／AA001 已備妥，待新版 GPU 驗收｜2026-11-07

每批兩組，Codex 選定 L001 cls 0.3 → 0.225／0.375。有效值 0.0140625／0.0234375，已核對只縮放一次。68 項準備測試、20 項總表測試與兩組資料乾跑通過。使用者先跑新版 GPU 驗收，Codex 核對後再由使用者執行正式連跑。詳見 reports/private/S4_2026-11-07_ZAA_preparation_v1/PLAN.md。

## X001／Y001 初篩結案｜2026-11-07

兩組均完成 60 輪。val120 最佳 EMA mAP50:95 為 65.62%／66.27%，L001 為 66.44%。兩組 Bart 與 Maggie Recall 都下降，Lisa↔Maggie 錯認維持 3 次。X001 背景誤報 44 → 27。保留 L001 第 58 輪，暫不追加第三組。詳見 reports/private/S4_2026-11-07_XY_review_v1/REPORT.md。

總表 2026-11-07_v3 共 74 筆、34 筆正式完成，舊版保留，舊 70 筆逐值一致，六頁及摘要公式讀回通過。

## X001／Y001 已備妥，待新版 GPU 驗收｜2026-11-07

承接每批兩組，Codex 選定 hsv_h 0.015 → 0.0075／0.0，只改色相增強。68 項準備測試、20 項總表測試及兩組資料乾跑通過。使用者新版 GPU 驗收、Codex 核對後，再由使用者正式連跑。詳見 reports/private/S4_2026-11-07_XY_preparation_v1/PLAN.md。

## V001／W001 初篩結案｜2026-11-07

兩組均完成 60 輪。val120 最佳 EMA mAP50:95 為 66.47%／62.39%，L001 為 66.44%。V001 Bart 提升但 Maggie AP50／Recall 降至 62.61%／60.00%，兩組 Lisa↔Maggie 錯認皆 3 → 5。保留 L001 第 58 輪，暫不追加第三組。詳見 reports/private/S4_2026-11-07_VW_review_v1/REPORT.md。

總表 2026-11-07_v2 共 70 筆、32 筆正式完成，舊版保留，舊 66 筆逐值一致，六頁及摘要公式讀回通過。

## V001／W001 已備妥，待新版 GPU 驗收｜2026-11-07

兩組相對 L001 只改 fliplr 0.5 → 0.25／0.0。68 項準備測試、20 項總表測試與兩組唯讀資料乾跑通過。使用者先跑兩組新版 GPU 驗收，Codex 核對通過後再由使用者執行正式連跑。詳見 reports/private/S4_2026-11-07_VW_preparation_v1/PLAN.md。

## T001／U001 初篩結案｜2026-11-07

兩組均完成 60 輪。val120 mAP50:95 為 65.50%／64.15%，L001 為 66.44%。T001 背景誤報下降但 Maggie Recall 降至 50.00%，U001 的 Bart Recall 與 Maggie AP50 下降。保留 L001 第 58 輪為候選，暫不追加第三組 seed。詳見 reports/private/S4_2026-11-07_TU_review_v1/REPORT.md。

總表 2026-11-07_v1 共 66 筆、30 筆正式完成，舊版保留，舊 62 筆逐值一致，六頁讀回通過。

## T001／U001 已備妥，待新版 GPU 驗收｜2026-11-06

兩組只改 L001 的 hsv_v 0.4 → 0.3／0.2，hsv_s 維持 0.7。68 項準備測試、20 項總表測試及兩組唯讀資料乾跑通過。使用者各跑一次新版 GPU 驗收，Codex 核對通過後再由使用者正式連跑。詳見 reports/private/S4_2026-11-06_TU_preparation_v1/PLAN.md。

## R001／S001 初篩結案｜2026-11-06

兩組均完成 60 輪，最佳 EMA 第 56 輪。R001／S001 的 val120 mAP50:95 為 65.72%／68.02%，L001 為 66.44%。S001 整體較高，但 Bart Recall 63.64% → 55.14%，Lisa 與 Maggie 雙向錯認 3 → 4。依事前條件保留 L001 第 58 輪，暫不追加第三組 seed。詳見 reports/private/S4_2026-11-06_RS_review_v1/REPORT.md。

總表 2026-11-06_v2 共 62 筆、28 筆正式完成。保留舊版，原 58 筆逐值一致，六頁讀回與新增列版面通過。

## R001／S001 已備妥，待使用者新版 GPU 驗收｜2026-11-06

R001／S001 只改 L001 的 hsv_s 0.7 → 0.5／0.35。68 項準備測試、20 項總表測試與兩組唯讀資料乾跑通過。新版程式雜湊需各組重做 GPU 驗收，通過後依序連跑兩組，第三組依 val120 結果再決定。詳見 reports/private/S4_2026-11-06_RS_preparation_v1/PLAN.md。

## P001／Q001 初篩結案與訓練總表｜2026-11-06

P001／Q001 各完成 60 輪，最佳 EMA 為第 56／49 輪。固定 val120 的 mAP50:95 為 64.29%／65.33%，低於 L001 的 66.44%。兩組背景誤報皆由 44 降至 34，Lisa 與 Maggie 雙向混淆由 3 增至 6。保留 L001 第 58 輪為目前候選，P001／Q001 暫不追加 seed。調參判讀使用 val120。詳見 reports/private/S4_2026-11-06_PQ_review_v1/REPORT.md。

總表 2026-11-06_v1 已補 M001 至 Q001 的五組正式結果與五筆合成 GPU 驗收，共 58 筆、26 筆正式完成，舊 48 筆逐值一致，保留舊版。六頁與摘要公式讀回通過，新增列已檢查版面。後續若繼續調參，先提下一個單一變更。

## M001 初篩結案與下一組提案｜2026-11-05

M001 沿用 L001 的 v5、官方權重、seed 20261029、60 輪、640 及 val120，唯一超參數差異是 lr0 0.005 → 0.003。最佳 EMA 的 mAP50:95 66.44% → 64.52%，Bart Recall 63.64% → 57.89%，Maggie Recall 69.98% → 65.00%。保留 L001 為基準，M001 結束初篩。詳見 reports/private/S4_2026-11-05_M001_review_v1/REPORT.md。訓練總表待更新。

依既有月計畫，下一組建議以 L001 為基準只改 lr0 0.005 → 0.0075，先跑同一個 seed。以 mAP50:95 為主要指標，並核對 Bart Recall、Maggie AP50／AP50:95／Recall、Marge Recall、固定矩陣的背景誤報及 Lisa／Maggie 混淆。若整體和弱類表現值得追蹤，再決定是否補跑兩組 seed。新方案待確認，調參只用 val120。

## 繼續用 val120 調參｜2026-11-04

使用者確認繼續調參。L001 第 58 輪保留為先前選定的 v5 權重及本輪對照。實際檢查發現 L001_test_final_2026-11-04_v1 已有 PASS 報告及 120 筆逐圖推論，先前「test120 還沒跑」的說法有誤。已完成的測試只對應當時鎖定的 L001。後續試驗一律用 val120 比較，不讀取該次測試分數或逐圖結果做決策。若新模型需要一次獨立的最終驗收，再規劃未使用的保留資料。

下一輪提案為單一變更 lr0 0.005 → 0.003，沿用 v5、官方起始權重、60 輪／640、lrf 0.1 與既定 val120 評估。先以 seed 20261029 和 L001 配對。首跑檢查 mAP50:95、Marge Recall、背景誤報及 Bart／Maggie 指標，再決定是否投入另外兩個配對 seed。提案待確認。

## L001 最終權重與訓練總表｜2026-11-04

三組 v5 候選依同一份 val120 的 EMA fitness（0.1×mAP50＋0.9×mAP50:95）排序，選定 L001 第 58 輪 best.pt（seed 20261029，fitness 0.678982）。權重 SHA-256 與排序見 reports/private/S4_2026-11-04_L001_review_v1/selected_checkpoint.json。最終評估沿用 EMA、640、AP conf 0.001／NMS IoU 0.6／v5_metric=False，矩陣 conf 0.25／匹配 IoU 0.45，列為預測、欄為真值。test 評估待另行確認。

訓練總表 2026-11-04_v1 已新增三組正式訓練與三組 GPU 驗收，共 48 筆、21 筆正式完成。保留歷史版本，舊 42 筆來源紀錄逐值一致，六張原生表格與摘要公式讀回通過。

## v5 訓練標註升為優先候選｜2026-11-04

使用者同意採用三組同 seed 的 val120 比較結論。v5 的六項候選條件全數通過，平均 mAP50:95 64.58% → 64.88%，三組中兩組提高。Bart Recall 56.57% → 61.99%，Maggie AP50／AP50:95／Recall 皆提高。D 保留為對照。Marge 平均 Recall 77.66% → 74.36%，固定門檻背景誤報 94 → 102，Lisa 與 Maggie 雙向混淆 6 → 10。

候選為 L001、L001_S20261102、L001_S20261103 的最佳 EMA。逐組結果與判定見 reports/private/S4_2026-11-04_L001_review_v1/paired_summary.json 及 候選評估.md。下一步更新訓練總表，依 val120 確認單一最終權重與評估協定後，再另行確認 test 評估。test 仍封存。

## Train40清單與人工框預覽已備妥，待使用者覆核，不改label｜2026-11-03（目前有效）

使用者已同意下一步先準備40張train限量診斷清單／人工框預覽。新增src/prepare_train40_review.py（預設乾跑，--write只寫新版本reports目錄）與7項CPU測試；固定seed20261103，使用既有D train清單與SHA、最新有效身份表。實選8小Maggie框／8小Bart框／4 Lisa與Maggie同圖／4至少三類同圖＋8其餘正例隨機對照＋8空TXT，共40張／40既有場景組／118框，所有配額足夠無補選。幾何條件不等於已確認遮擋／背面等語意，不宣稱完全獨立場景或可估全train錯誤率，沒有重新分組／切分。

交付reports/private/S4_2026-11-03_train40_review_v1/review.html、HOW_TO_REVIEW.md、review_checklist.csv、selection.json、40張原尺寸人工框PNG與5張總覽、audit／output_hashes。瀏覽器左右原圖／人工框可點原尺寸，選人工判定與說明、匯出JSON；不自動儲存或修改label。人工完成0／待確認40，AI未做新增身份投票或逐框品質結案。492中央非目標雙人照、1962 Maggie照片、1826 Marge／Bart相框等歷史身份承接，避免重開。

7項CPU測試／真實乾跑／寫入、80個原圖與框圖連結、40列清單／40框圖／5頁版面、40項初始待確認與假DOM匯出邏輯PASS；未做真實瀏覽器點擊測試，已核對HTML路徑與匯出程式。訓練560原圖與560 TXT全部SHA保持，入口／vendor／設定與總表42筆及registry／CSV／review_notes／XLSX不變。沒有import torch、模型／GPU／optimizer／訓練或val／test圖片／標註處理。

本批診斷預覽版面檢查去重40張、此輪train診斷累計40張；角色圖片數沿用既有身份表Homer25／Marge21／Bart25／Lisa21／Maggie17，任一32、至少兩位26、五位同框13、身份／同框待確認0／0，角色數重疊且不是118框。這只是重算身份紀錄，不是新身份判定；人工標註品質仍40張全待覆核。與歷史審圖重疊，不另增加專案去重來源總數；原來源累計2469張，無新增來源。

下一步由使用者開review.html查看原圖／框圖，判定標註合理或疑似漏標／錯類／框界／規範問題，填TXT行號與理由。可分批匯出train40_human_review.json放專案tmp_download後告知Codex檔名；沒有人工答案不代填通過，確認真錯後才另提修正版本，不覆寫labels。僅此診斷範圍已確認，月計畫參數值、40張標註變更、擴充資料與訓練預算仍待另確認；D對照與K001結案不變，test封存。無安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整CPU準備證據reports/private/S4_2026-11-03_train40_preparation_v1/。下方40張尚未批准／未選圖為歷史。

## 使用者提出尚有一個月，新增資料與參數優化提案，test繼續封存｜2026-11-03（目前有效）

使用者希望利用剩餘一個月繼續研究參數與訓練集標註，已新增docs/ONE_MONTH_OPTIMIZATION_PLAN.md。這取代立即進入最終評估的方向；K001未達條件／維持D及舊一輪結案結論不變。新研究尚未批准特定數值、40張抽查、標註修正、擴充資料、訓練預算或GPU實作，D目前是可追溯對照，不是此刻鎖定的最終模型。

新提案先承接已通過的train稽核，不重做全560／身份投票／切分。建議另確認最多40張train診斷抽查（24弱類／小物件等、8其他正例、8空TXT對照，去重與方法先封存），先分清真實標註錯誤與標註合理但模型困難。這批尚未挑圖／審圖／推論。AI僅疑點草稿，人工確認後才另存修正訓練標註版號與差異／理由／SHA；不以模型預測改答案，不覆寫舊labels。val原則唯讀，若人確認真錯另提版本與同協定重評；test不動。

參數優先待討論lr0（D .005，候選.003／.0075）與lrf（D .1，候選.05／.2）；translate .1只備選，weight_decay／warmup／batch不先擴搜尋。lrf改整段cosine曲線，lr0也會縮放整段；本機warmup／batch牽動梯度累積與optimizer次數，不能隨意改。每次只變資料版本或一個參數，資料與參數有效也不自動組合。固定60輪／640／三seed，官方權重fresh start，原MPS FP32／fallback0與評估協定；先CPU乾跑、新版GPU使用者驗收，再使用者正式訓練。

四週草案：第一週資料證據與人工覆核規劃，第二／三週分批對照，最後一週凍結及另確認最終評估／報告。截止日未提供，暫按11/03～12/02，不設自動排程。兩參數各兩候選全三seed最多12次約30小時／55.68GB；若另有資料與組合對照，整月上限草稿18次約45小時／83.52GB，另留驗收備份；全部只是預算估計，不代表批准或應跑滿。維持既定六項條件、五類／混淆／FP／時間與三seed全結果，不拿短輪cosine結果冒充60輪比較、不挑seed。多次val搜尋可能過度適應，限制候選且test只留最後，無法保證成績提升。

當前僅完成提案與交接，下一步先確認40張train限量診斷範圍，再準備唯讀清單／預覽；不自動改label、下載資料、安裝或操作CVAT／Docker。模型／GPU／optimizer／訓練未啟動，沒有新增審圖／資料稽核。訓練入口、vendor、設定與資料／官方權重／舊run保持；總表42筆、registry／CSV／review_notes／XLSX保持。test封存、場景切分與1194／2393同集合不變；沒有YOLO_CVAT寫入、Git提交或上傳。完整提案與保護稽核reports/private/S4_2026-11-03_month_optimization_proposal_v1/。下方K001停止該輪是歷史結案，不表示整月研究不能繼續。

## K001已結案：整體小升但弱類未達條件，維持D並停止本輪調參｜2026-11-03（目前有效）

K001三組均完成60輪／33600訓練batch／625次optimizer更新，合計180輪／100800 batch／1875更新；最佳EMA依既定fitness重算為56／47／59輪。54份目前／準備／GPU／訓練來源、seed與實際opt、輸入／effective hyp／原anchors、資料680組／環境11套件、180份逐輪／900角色逐輪／矩陣、best／last SHA與ZIP CRC、使用者EMA MPS存讀及最終console SHA純CPU核對PASS。唯一輸入差異仍obj0.7→1.0，其餘保持D；未載入模型或代跑GPU。

三seed平均嚴格mAP D64.58%→K64.91%（+0.33個百分點），樣本SD0.52→0.36點，三對均小升（+0.24／+0.51／+0.23點）；但Bart Recall56.57%→56.38%，Maggie AP50 66.21%→64.36%、嚴格AP47.05%→47.02%、Recall59.99%→54.99%。Lisa Recall81.34%→76.47%。預先六項升級條件僅整體平均提高／至少兩對提高通過，其餘四項未達；不以obj1.0取代D，不挑最好seed或事後放寬條件。三seed不是顯著性或原因證明。

最佳輪固定矩陣正確D180／180／174→K182／181／178，未匹配57／56／61→54／51／48，但錯類7／8／9→8／12／18，Lisa↔Maggie互錯合計2／1／3→3／6／4，三對均增加；FP30／33／31→22／22／36，平均下降但第三對增加。AP與矩陣門檻不同，不用矩陣未匹配減少冒充AP Recall改善。本輪沒有逐圖新推論、新增審圖或標註稽核。

程式合計450.55分鐘、逐run鐘錶合計450.54分鐘；2026-11-02 23:22:06～2026-11-03 06:52:43整段450.62分鐘（約7小時31分），兩種時間並列；三run邏輯大小13.92GB。後十輪嚴格mAP均值均升，val cls第一組上升、後兩組下降，不能保證加輪有效；obj改變後加權loss大小不可跨組直接判優劣，不加輪。

六頁總表已統一新增三正式／三合成GPU紀錄，2026-11-03_v1共42筆／正式完成18筆、95角色／3130參數／1050逐輪／108矩陣列。38,411來源格、三摘要公式、舊36筆成績及格式、六張原生表格、八個變更範圍版面及錯誤掃描PASS；history／舊版保留，新版本與固定總表SHA一致，GPU成績空白、沒有虛構K001平均訓練列。完整報告reports/private/S4_2026-11-03_K001_review_v1/REPORT.md及training_summary／paired_summary／audit／workbook_audit／delivery_audit。

依已同意的一個新方案／三seed上限，本輪停止猜測式調參，維持D家族候選，尚未指定最終checkpoint。沒有下一組參數／seed／輪數／診斷／最終test執行核准或實作。後續可另確認D候選定稿、模型選定規則與最終評估安排；test仍封存、不匯入／推論／選參數，不能拿test繼續調參。原圖／人工label／身份／場景分組／1194與2393集合／官方權重／舊run／YOLO_CVAT保持，沒有安裝、Docker／CVAT、Git提交或上傳。下方待GPU／正式訓練文字為歷史，不需重跑。

## K001三組新版GPU核對PASS，可依序執行三組正式訓練｜2026-11-02（目前有效）

使用者已完成三組K001新版合成GPU驗收，Codex純CPU核對PASS：每組54份目前／準備／GPU封存來源及指紋一致，seed20261029／20261102／20261103、Python／NumPy／Torch初始化、資料／環境／官方權重SHA吻合；實際有效obj1.0／cls0.01875／box0.05、MPS FP32／fallback0、640正空例有限loss梯度及兩次合成更新、EMA2、672 batch2驗證、NMS／矩陣方向及FP32存讀通過。最終console／report SHA、全部GPU輸出SHA與合成權重ZIP CRC通過。三組程式各16.00／14.09／14.27秒，合計44.37秒；23:15:59～23:16:47整段47.92秒。合成分數不代表模型能力，正式圖片更新0。

現在可由使用者依docs/K001_TRAINING_PLAN.md頂端命令，以caffeinate啟動reports/private/S4_2026-11-02_K001_device_review_v1/run_all.sh。先純CPU核對三組已審report／preflight／全部驗收輸出SHA、當前來源指紋、三個新目錄及三組完整成果兩倍緩衝空間，再依序K001_S20261029→K001_S20261102→K001_S20261103，各60輪／640，唯一輸入hyp變更obj0.7→1.0；其餘維持D／lr0.005／scale0.5／mosaic1，每組從同官方原權重重新開始。任一非零錯誤即停止，不並行、自動重試、跳過、覆寫、續訓或轉CPU；不接D／J／前一seed／合成權重。

腳本zsh語法、5個假命令案例（完整順序／預檢失敗／首組或第二組失敗停止／第三組既有目錄全停止）及真實CPU預檢PASS，只執行了預檢程式段，沒有啟動後方正式訓練迴圈。新腳本沒有改54份訓練來源，三份新版GPU PASS適用；三個正式run交付時均不存在。預估三組約7.5小時／13.92GB另留驗收備份緩衝，實際分列程式／鐘錶時間。

完成或中斷後Codex統一核對並更新六頁總表、history與新版本，讀回及版面驗收；組間無需等總表更新。此時總表仍v2六頁36筆，三份GPU紀錄留待本輪統一納入，K001正式成績空白、不預填。完整核對reports/private/S4_2026-11-02_K001_device_review_v1/REPORT.md、audit／protected_hashes／launcher_tests／delivery_audit。仍依提案六項配對條件及五類、Lisa↔Maggie、FP／空圖與時間判讀；obj改變後加權loss大小不直接作能力證據，不自動追加參數／seed／輪數。

D仍方案候選、未定最終checkpoint，test封存不匯入／推論／選參數。Codex未import torch／載入模型或代跑GPU／訓練；沒有新增審圖、資料／人工框／身份／分組／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。下方待GPU說明為歷史，不需要重跑驗收。

## K001已實作與CPU乾跑通過，待使用者新版GPU驗收｜2026-11-02（目前有效）

使用者已確認obj0.7→1.0及三seed各60輪預算。新增src/run_k001_obj.py、configs/K001.json、configs/hyp.K001.yaml，唯一輸入hyp差異obj，有效obj1.0／cls0.01875／box0.05；其餘保持D的640／lr0.005／scale0.5／mosaic1／原anchors及評估協定。固定20261029／20261102／20261103，配對既有三個D、不重跑D；每組同官方原權重重新開始，不接D／J／前組或合成權重續訓。

111項不同CPU測試（入口16＋總表20＋歷史75）、5個假命令控制流程、zsh語法、三組資料乾跑與來源快照讀回PASS。入口／乾跑未import torch；歷史CPU回歸含假張量／Fake輸出／最小假元件存讀，沒有YOLO權重載入、模型推論、GPU或optimizer更新。train560／890框／60空、val120／244框／12空，test封存；本次沒有新增審圖或標註稽核。

K001為既有51份核心加3份新入口／設定，共54份來源，三個獨立指紋已封存。共用run_mps_pilot、I／J入口、vendor及診斷保持；只對training_registry.py補K001固定trial／GPU ID辨識，collect與既有JSON逐值相同，CSV／Excel／review_notes及總表v2六頁36筆不變。歷史PASS保持原範圍，K001尚未MPS實測，不能用歷史GPU報告替代。

現在由使用者依docs/K001_TRAINING_PLAN.md第2步，以caffeinate啟動reports/private/S4_2026-11-02_K001_preparation_v1/run_device_checks.sh。先核對全部新目錄與三組當前／封存54份來源／資料完全相同，再依序三個合成GPU驗收，任一失敗立即停止。每組MPS FP32／fallback0，正空例640／有限loss梯度／兩次合成更新、EMA2、672 batch2驗證、實際有效obj1.0、NMS／原矩陣與FP32存讀；正式圖片更新0，合成分數不作正式成績。三個device及三個正式run交付時均未建立。

完成後Codex先純CPU核對新版GPU結果，才提供三組正式訓練連跑命令；約7.5小時／13.92GB另留緩衝僅為估計。正式全三組完成或中斷後統一分析更新總表，保留history與新版本、讀回與版面驗收。仍依提案六項配對條件及五類／Lisa↔Maggie／FP／空圖／時間判讀，obj改變後加權loss大小不直接作能力證據。本輪最多此一新方案／三seed，不自動追加參數／輪數／seed。

完整準備reports/private/S4_2026-11-02_K001_preparation_v1/REPORT.md及audit／preflight_summary／code_snapshot／launcher_tests／delivery_audit。D仍方案候選、未選最終checkpoint，K001成績空白，test不匯入／推論／選參數；原圖／人工label／身份／分組／原權重／舊run／YOLO_CVAT保持，沒有安裝、Docker／CVAT或Git提交上傳。以下提案待確認文字為歷史，已由本節取代。

## K001具體提案待確認：只改obj0.7→1.0，三seed配對D｜2026-11-02（目前有效）

接續已完成的D三seed診斷，已提出docs/K001_PROPOSAL.md：唯一輸入變更obj0.7→1.0（640下有效obj亦1.0），其餘維持D的60輪／640／lr0.005／cls0.3／box0.05／scale0.5／mosaic1／原anchors、資料與評估協定。同官方原權重重新開始，不接D／J／先前seed續訓。obj是物件存在判斷loss比重，不是推論信心門檻，也不是obj_pw或cls。

固定20261029／20261102／20261103三seed，配對既有D001／I001_D_S20261102／I001_D_S20261103，不重跑D。新增三次各60輪估約7.5小時／13.92GB另留驗收備份，實際另計；確認後準備CPU／新版GPU驗收，再由使用者一次依序訓練、失敗即停止、最後統一分析更新總表。此數值與預算尚未獲確認，未實作入口／可執行設定、未建立run或啟動，K001成績空白，沒有新命令。

D三seed固定漏抓支持一次可否證假設，但不能證明obj不足；保存conf已混合objectness與class confidence，提高obj可能不改善分類／定位，FP也可能變動。沿用相對D的六項候選門檻，另檢查全五類／Lisa↔Maggie／FP／時間；obj不同後加權loss大小不可直接作優劣。若這一個新方案未達條件，本輪不自動追加參數／seed／輪數。具體風險／產物／停止標準見提案與reports/private/S4_2026-11-02_K001_proposal_v1/。

目前維持D方案候選、未定最終checkpoint，test封存；label／身份／分組／資料／權重／舊run／YOLO_CVAT與總表v2六頁36筆及registry保持。沒有新增審圖、標註稽核、模型／GPU／optimizer／訓練、安裝、Docker／CVAT或Git提交上傳。下一步待確認obj1.0及三次預算，再實作。下方診斷結論保留。

## 三個D seed逐圖診斷已結案：Bart固定弱點重現，obj僅待提案假設｜2026-11-02（目前有效）

使用者已完成兩份新val120診斷，I001_D_S20261102最佳58輪及I001_D_S20261103最佳48輪EMA的整體／五類指標重現最大差0、矩陣逐格相同；各56份來源、權重／trial／seed／指紋、16輸出／console SHA、MPS FP32／fallback0及optimizer0核對PASS。程式各24.05／22.35秒，合計46.40秒；22:44:04～22:44:52整段47.82秒，診斷時間不覆寫原訓練時間。Codex只讀輸出，不import torch／載入模型／代跑推論。

原D＋兩seed共360張保存紀錄、732真值的NumPy獨立一對一矩陣核對PASS，三組資料SHA／label列／類別／真值座標相同，沒有重做標註品質稽核。固定矩陣正確180／180／174、錯類7／8／9、未匹配57／56／61、FP30／33／31；AP與矩陣門檻分開，不拿固定矩陣計數冒充AP Recall。

801／180同場景22個Bart，正確0／1／1、錯類0／2／2、未匹配22／19／19；後兩組抓對180第18／19列不同真值，17個三次皆未匹配。全66 Bart有26三次皆未正確、21三次未匹配，其中14三次都未保存到足夠重疊同類候選；617局部Bart三次判Lisa，173畫中Bart三次未正確。這是穩定難點，不把同場景22個人當22種獨立場景。

20 Maggie有9三次皆正確、5三次皆未匹配、6正確與否會變。固定未匹配1368／2、884／5、1500／2、661／1、1198／1；1889／3與1963／6為未匹配／正確／未匹配；1116／4三次正確，1705／2第三次未匹配，1253／1由正確變Bart／Marge錯類。1963 Lisa原錯類在後兩組正確；錯類中仍有合格同類候選的數量3／2／6，保留原矩陣不改配對、不刪FP。沒有新增審圖，原12張目視統計保持。

完整報告reports/private/S4_2026-11-02_D_seed_val_review_v1/REPORT.md、summary／audit／interpretation_details、244列truth_states_three_seeds、600格background、699候選摘要、原12圖78真值跨seed表及delivery_audit。總表v2六頁36筆／全部原成績／review_notes保持，診斷不是新訓練列。所有label／權重／舊run維持不動，test封存。

下一步可討論尚未測過的obj損失權重，僅作控制實驗假設，值／預算／新訓練尚未核准或實作。保存conf是objectness×class confidence，不能證明低分必因obj不足，提高obj也可能增加FP；沒有新訓練命令，不因時間充裕自動加輪／換seed。使用者詢問何時用train及訓練模式，已在docs/TRAINING_METRICS_GUIDE.md新增練習題／模擬考／正式考試白話流程：A～J正式訓練始終train更新、val記分，剛才是val診斷；新提案及驗收確認後才再由使用者啟動train。D仍方案候選、未定最終checkpoint，沒有安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。以下待val120為歷史。

## 兩組D seed新版GPU已核對PASS，可依序執行val120逐圖診斷｜2026-11-02（目前有效）

使用者已完成20261102最佳58輪、20261103最佳48輪EMA的新合成GPU驗收，程式各14.82／12.99秒，22:36:57～22:37:26依序完成。Codex純CPU核對各56份目前／準備／GPU封存來源與獨立指紋、checkpoint／seed／trial／epoch、MPS FP32／fallback0、2張64合成正空圖／1個Bart真值、optimizer0／正式圖片推論0、缺類None、16份輸出SHA、逐圖與總矩陣一致、最終console SHA及來源清單PASS。未代跑模型或GPU，合成分數不作正式能力證據，完整640／val120尚未執行。

現在由使用者依docs/D_REPEATS_VAL_DIAGNOSTIC.md頂端命令，以caffeinate一次啟動reports/private/S4_2026-11-02_D_seed_diagnostic_device_review_v1/run_val_diagnostics.sh。先純CPU核對兩組已審GPU report／preflight SHA、當前來源指紋與全部新目錄，再依序使用I001_D_S20261102的58輪EMA、I001_D_S20261103的48輪EMA，各診斷同val120／244框／12空，640／batch2／workers0、原AP／矩陣門檻與旁錄規則，optimizer0、不改label／權重、不用test。不得把val移入train或拿預測改答案。

腳本zsh語法與3個假命令測試（順序／首組失敗／預檢失敗停止）及真實CPU預檢PASS，沒有執行後方推論迴圈。任一非零錯誤即停止，不自動重試、跳過、覆寫或續跑。兩個正式新目錄D_S20261102_val_best58_v1／D_S20261103_val_best48_v1交付時均不存在；不重跑原D00156輪。每組須重現各自最佳整體／五類指標至1e-6及原矩陣逐格相同，否則保留REPRODUCTION_MISMATCH並停止，不調門檻。

完整核對reports/private/S4_2026-11-02_D_seed_diagnostic_device_review_v1/REPORT.md、audit／protected_hashes／launcher_tests／delivery_audit。來源56份與入口未改，現有兩份新版診斷GPU PASS適用，不需重跑合成。完成或中斷後Codex對三seed既有／新增逐圖證據作CPU比較，才討論新參數；目前沒有新訓練提案或預算核准。總表v2六頁36筆／原成績與12張目視紀錄保持，未新增審圖或標註稽核。D仍方案候選，未定最終checkpoint，test封存；沒有原圖／人工框／身份／分組／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。以下待GPU為歷史。

## 兩個D seed逐圖診斷已準備，待使用者新版GPU驗收｜2026-11-02（目前有效）

使用者已同意補I001_D_S20261102最佳58輪及I001_D_S20261103最佳48輪EMA的val120逐圖診斷，也提供11月2日晚／11月3日白天可長時間運算。新參數與訓練預算仍未定；目前只補診斷，optimizer0，不重跑原D001最佳56輪，不改任何label／權重／身份／切分，不使用test。

新增src/diagnose_d_repeats_val.py、configs/D_REPEATS_VAL_DIAGNOSTIC.json及13項入口CPU測試，另101項既有診斷回歸PASS，共114項不同CPU測試；4個假命令腳本案例及zsh語法PASS。兩組資料乾跑未import torch／反序列化模型或建立run；各val120／244真值／12空、最佳EMA SHA／58與48輪、I001結案來源及原D診斷核對。51份既有核心＋5份診斷來源共56份及兩個獨立指紋已封存；共用訓練核心／旁錄／矩陣規則與歷史報告不改。

現在由使用者依docs/D_REPEATS_VAL_DIAGNOSTIC.md第2步，一次啟動run_device_checks.sh，先兩組CPU來源檢查，再依序兩組合成GPU，任一失敗停止。每組以本組EMA處理2張64×64合成圖，optimizer0／正式圖片推論0；合成缺類保留None，不能當正式成績或提前宣稱完整640已驗收。原43／52份診斷與51份訓練PASS不替代新56份診斷PASS；Codex未啟動GPU／推論。

兩個device與兩個正式val run交付時均未建立。Codex核對新版GPU報告後，才提供兩組val120連跑指令；正式須重現原最佳五類／整體指標至1e-6、矩陣逐格相同，否則REPRODUCTION_MISMATCH保留並停止，不改門檻追分。新診斷仍未實測；實際估時數分鐘參考，非7.5小時訓練。今晚可長時間運算會納入後續提案，不因此加epochs或排新實驗。

完整準備reports/private/S4_2026-11-02_D_seed_diagnostic_preparation_v1/REPORT.md、audit／dry_run_audit／兩份preflight／code_snapshot／execute_changes.diff／launcher_tests／delivery_audit。最新入口LATEST_VAL_DIAGNOSTICS.json；總表v2六頁36筆與原成績維持，不虛構新訓練結果。12張目視已完成且label未改，不新增審圖。D仍方案候選，未定最終checkpoint，test封存；沒有原圖／人工框／身份／場景／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。以下待確認兩seed診斷為歷史。

## 十二張D案例目視已完成：全部val、label保持不動，待確認跨seed診斷｜2026-11-02（目前有效）

使用者已確認12張唯讀目視方案，並詢問是否為train及是否改label。本輪12張全部為既有val，原圖與已存D001第56輪EMA預測對照已目視完成，沒有新推論／GPU／optimizer、沒有修改任何label／身份／場景或切分，也不把val移入train。本輪未提出label變更；不是重做身份投票或標註品質稽核，不宣稱重新驗收全量標註正確。

觀察包括801／180同場景密集重複與尺度變化、173牆上畫中Bart、617邊緣局部Bart、1889相框小Maggie、1963多人重複與候選競爭、640背面Maggie框偏寬、1500遮擋且低信心、1356睡衣側背面Lisa被判Maggie。1116／1705／1253保留成功Maggie對照，其中1253小畫Maggie仍正確。這些現象不足以單獨證明資料不足、某超參數為因果或label有錯。

1963第4列Lisa有conf.6893／IoU.9231的同類候選，但原矩陣配給同幾何位置Maggie .3939；保留既定配對不改分。1116的Marge雖有高conf.8618，框較窄、IoU.3446而未匹配；信心與位置需分開。173的Bart同類IoU.9114但conf.0515；「未匹配」不能說完全沒有預測。候選比較不是AP重新配對，門檻保持原版。

本批原圖去重12張／本次D目視診斷版本累計去重12張；12張原圖＋12對照圖不算24張。Homer7／Marge5／Bart7／Lisa7／Maggie7張，任一12、至少兩種主角10、五位全同框1，身份／同框待確認0／0；各類可重疊、不是框數。圖像統計沿有效身份表已確認欄位，不重做身份票決，不把這12張再加到既有val120或專案歷史總數。

完整報告reports/private/S4_2026-11-02_D_visual_review_v1/REPORT.md，另存12張對照PNG、visual_findings.csv、focus_candidate_evidence.csv、source_receipts、image_counts、summary／audit／delivery_audit。總表v2六頁36筆、registry與訓練成績保持。原圖／正式labels／旁錄預測／訓練入口前後SHA一致，沒有安裝、CVAT／Docker、Git提交上傳或YOLO_CVAT寫入。

目前仍暫停新訓練，未選新參數。因特定錯誤跨seed是否穩定尚無逐圖證據，建議下一步確認後準備I001_D_S20261102最佳58輪與I001_D_S20261103最佳48輪val120診斷，先新版CPU／合成GPU驗收再由使用者執行，正式optimizer0，不重跑原D001。此兩組新診斷尚未核准／實作；最多一項新三seed訓練的預算也未核准。D維持方案候選、未定最終checkpoint，test封存。以下待12張目視為歷史。

## 暫停新增訓練，D剩餘錯誤已盤點，待確認12張目視診斷｜2026-11-02（目前有效）

使用者同意先暫停新增訓練、整理D剩餘失誤。已純CPU重讀原D001／seed20261029／最佳56輪的既有val120逐圖紀錄，核對12份診斷輸出與D best來源SHA，244真值及30 FP彙總與原矩陣一致，沒有新推論／GPU／optimizer或新增審圖。Bart27未匹配中22集中801／180同場景（81.48%）；11有低信心重疊同類候選，16未保存到符合重疊要求的同類候選。Maggie仍7未匹配，1889／1963有低信心、640／1500有定位線索；Lisa6錯類中2為Maggie。這些不是AP操作點Recall，也不證明標註錯誤或因果。

既有逐圖證據只適用原D seed，不能套用I001另外兩個D seed。新提案docs/D_CANDIDATE_DIAGNOSTIC_PLAN.md：先確認12張唯讀目視核對（801／180／173／617／1889／1963／640／1500／1356／1116／1705／1253），含成功對照，不重做身份／標註稽核或改框。只有跨seed資訊仍不足才另提兩組最佳58／48輪val120新診斷，由使用者新版GPU驗收／執行，optimizer0；目前未核准、未實作。

訓練停止方案也僅提案：若診斷支持一項新變更，本輪最多再一個方案／三seed60輪（約7.5小時參考），未達相對D的既定比較條件就停止本輪猜測式搜尋，不自動追加。參數／值、預算、12張目視及任何新GPU均待另確認，沒有下一組實驗命名或指令。D仍方案候選，未選最終checkpoint，test封存。

私密盤點reports/private/S4_2026-11-02_D_error_inventory_v1/summary.json、source_hashes、proposed_visual_cases.csv、audit／delivery_audit。總表2026-11-02_v2六頁36筆與全部成績保持；沒有新增審圖、資料／人工框／身份／分組／權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳。以下J001已結案狀態保留。

## J001三seed已結案：scale0.25三對整體均退步，維持D｜2026-11-02（目前有效）

J001_S20261029／20261102／20261103各完整60輪／33600 batch／625次更新，合計180輪／100800 batch／1875更新。最佳EMA依既定fitness重算為58／58／44輪，嚴格mAP各61.94%／63.19%／59.74%；相同seed D為64.83%／63.99%／64.93%，J−D各−2.89／−0.79／−5.19個百分點。三seed平均D64.58%±0.52點、J61.63%±1.75點，平均差−2.96點（樣本SD，非信賴區間或顯著性證明）；後兩seed平均差-2.99點，原探索seed另列。

J五類平均嚴格AP皆下降。Bart Recall三對均較低，平均56.57%→54.38%；Marge Recall平均77.66%→68.62%。Maggie嚴格AP兩降一升，平均47.05%→46.57%，seed20261102提高2.88點但20261103下降4.19點；Recall平均59.99%→58.33%，非每對同向。矩陣正確數三對下降、FP及Lisa↔Maggie互錯合計三對皆增加；錯類／漏抓不全同向。AP與矩陣門檻分開，沒有新逐圖推論或新增審圖。

不採用scale0.25，維持D的scale0.5／mosaic1作整體候選。J001預先固定的六項升級條件全未達，不挑最高單次或用最後輪冒充最佳，不自動續訓／加seed／改中間值或進test，尚未指定最終checkpoint。使用者詢問超參數、評估標準及最終目標，已新增docs/TRAINING_METRICS_GUIDE.md白話表格；目前沒有下一組新參數核准／實作／啟動。

55份來源、三seed與實際opt／輸入／effective hyp／anchors、資料680組／環境／官方權重、180份逐輪／900角色逐輪／矩陣、best／last SHA及ZIP CRC、使用者MPS EMA存讀與最終console SHA純CPU核對PASS，未import torch／載入模型或代跑GPU。程式合計452.61分鐘、各run鐘錶合計452.61分鐘；06:48:50～14:21:31整段452.69分鐘（約7小時33分鐘），兩種時間分列。

三GPU＋三正式trial統一納入總表2026-11-02_v2，六頁36筆／正式完成15筆、80角色／2650參數／870逐輪／90矩陣列。32,156來源格、三摘要公式、舊30筆結果與格式保留、八個變更範圍版面PASS；history及v1保留，未虛構J001彙總訓練列，GPU成績空白。完整報告reports/private/S4_2026-11-02_J001_review_v1/REPORT.md及audit／training_summary／paired_summary／workbook_audit／delivery_audit。以下待GPU／訓練命令為歷史，不需重跑。

仍S4，test封存不匯入／推論／選參數，沒有原圖／人工標註／身份／分組／場景／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT、Git提交或上傳。

## J001三組新版GPU核對PASS，可一次依序執行三組正式訓練｜2026-11-02（目前有效）

使用者已完成三組J001合成GPU驗收，Codex純CPU核對PASS：各55份目前／準備／GPU封存來源與指紋一致，seed20261029／20261102／20261103及Python／NumPy／Torch初始化、MPS FP32／fallback0、原資料／環境／官方權重／有效hyp均符合。各640正空2次合成更新、EMA2、672 batch2驗證、NMS／矩陣與FP32存讀PASS，另各4次scale=.25的正／空×四張／九張拼接無更新前向PASS。每組38份合成來源SHA、最終console／report SHA與roundtrip ZIP CRC通過。三組06:40:19～06:41:10完成，程式各16.48／15.89／14.81秒，合成分數不作正式成績。

現在可依docs/J001_TRAINING_PLAN.md最新指令，一次以caffeinate啟動reports/private/S4_2026-11-02_J001_device_review_v1/run_all.sh。腳本先做純CPU全三組驗收報告SHA／來源指紋／新目錄及總空間檢查，再依序J001_S20261029→J001_S20261102→J001_S20261103，各60輪／640／scale.25／mosaic1／lr0.005／cls.3，唯一輸入hyp變更仍scale，均同官方權重重新開始。任一非零失敗即停止，不並行／自動重試／跳過／續訓；完成或中斷後Codex統一分析更新總表。

連跑腳本zsh語法、假命令全三組排序／第二組失敗停止／預檢失敗不啟動，以及真實CPU預檢PASS；沒有啟動正式訓練。三個正式run交付時均未建立，預估約7.5小時／13.92GB另留緩衝，實際另記錄。新腳本不改55份訓練來源，三份新版GPU PASS適用，不需重跑GPU。

完整核對reports/private/S4_2026-11-02_J001_device_review_v1/REPORT.md、audit.json、protected_hashes.json、launcher_tests.json及delivery_audit.json。總表維持I001結案版六頁30筆，包含本輪三份GPU紀錄的統一更新延至正式三組完成或中斷後，不預填成績。D仍整體候選；test封存不匯入／推論／選參數，未定最終checkpoint。Codex未載入模型／import torch／代跑GPU或訓練，無新增審圖、資料／人工框／場景／權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳；下方待GPU為歷史。

## J001已實作與CPU乾跑通過，待使用者新版GPU驗收｜2026-11-02（目前有效）

使用者已確認scale0.25與三次預算。新增src/run_j001_scale.py、src/j001_scale_probe.py、configs/J001.json與configs/hyp.J001.yaml，固定seed20261029／20261102／20261103，各60輪／640，唯一hyp差異scale0.5→0.25，其他維持D／官方權重重新開始。共用run_mps_pilot.py、I001入口與vendor保持不變；總表工具只新增J001固定trial／seed及GPU ID辨識，既有registry逐值與Excel不變，沒有預填成績。

117項不同CPU測試PASS（J001入口16＋真實合成增強6＋總表20＋既有準備／評估75）；三組資料乾跑未import torch、未載入模型或建立run，train560／890框／60空及val120／244框／12空、原資料／環境／anchors、各seed對照的opt／輸入hyp／effective／程式快照均核對。55份執行來源與三個獨立指紋已封存。CPU增強僅合成資料張量，驗證0.75～1.35倍、裁切／過濾與正／空四張／九張拼接，未執行模型／GPU／optimizer。

現在可依docs/J001_TRAINING_PLAN.md第2步，由使用者一次執行run_device_checks.sh完成三組新版MPS FP32合成驗收，任一失敗即停止。三個預定GPU目錄與正式run均未建立。每組2次合成更新＋4次額外無更新增強前向；歷史PASS不能替代新55份來源驗收。Codex核對三份新版報告後才提供正式三組連跑命令，完成或中斷後一次分析更新總表。正式訓練尚未開始，預估7.5小時／13.92GB另留驗收／備份，非保證。

完整準備稽核reports/private/S4_2026-11-02_J001_preparation_v1/REPORT.md／audit.json／dry_run_audit.json／delivery_audit.json，最新入口LATEST_J001_PROPOSAL.json與LATEST_MPS_PREPARATION.json。I001已結案，D仍整體候選；test封存，未定最終checkpoint。沒有新增審圖、資料／標註／身份／場景／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT或Git提交上傳；下方J001待確認為歷史。

## J001單一變更提案：scale 0.5→0.25，待確認｜2026-11-02（目前有效）

I001已完成，D維持整體候選。本次僅規劃J001：以D為基準，唯一變更隨機縮放強度scale 0.5→0.25，保留mosaic1.0／60輪／640／lr0.005／cls0.3與全部其他輸入／資料／EMA／評估協定。依本機實際公式，隨機縮放範圍0.5～1.6倍改為0.75～1.35倍；不保證改善，也不把幾何縮放當作網路輸入尺寸改動。

提議固定seed20261029／20261102／20261103各一次，配對既有D001／I001_D_S20261102／I001_D_S20261103，不重跑D；新增三次獨立60輪，估計約7.5小時／13.92GB另留驗收備份。若獲確認，先實作、CPU與資料乾跑，再由使用者新版GPU驗收、Codex核對，才提供一次依序三組、失敗即停止的caffeinate命令，完成後一次分析更新總表。

完整提案docs/J001_PROPOSAL.md；私密規格／稽核reports/private/S4_2026-11-02_J001_proposal_v1/。目前PROPOSED_PENDING_APPROVAL，未確認三次預算、未實作或GPU驗收／啟動；程式、configs、vendor、舊run與總表／registry不變，沒有J001成績。下一步等待確認scale0.25＋三seed預算後才實作。test封存，尚未定最終checkpoint；下方I001已結案紀錄保留。

## I001四組重複訓練已結案：D整體較佳，H的Bart Recall有改善但伴隨代價｜2026-11-02（目前有效）

使用者已依序完成D20261102→H20261102→H20261103→D20261103，各60輪／33600 batch／625次optimizer更新，合計240輪／134400 batch／2500更新。最佳輪依原fitness重算為58／59／57／48，EMA／MPS FP32／fallback0。四組各51份目前與封存來源、seed收據／實際opt.seed、Python／11套件、同680組資料／官方權重／anchors、輸入與effective hyp、全部逐輪／五類／原矩陣、best／last SHA與ZIP CRC、最終console SHA核對PASS。無Torch／實際模型載入、推論或GPU重跑。

新增配對20261102：D嚴格mAP63.99%、H62.91%（H−D −1.07862點）；20261103：D64.93%、H64.08%（−0.84549點）。新兩對D皆較高，平均H−D −0.96206點。含舊探索seed20261029的三seed D64.58%±0.52點、H63.81%±0.81點（樣本SD、分母n−1，非信賴區間），平均差−0.76652點。新增兩對與舊探索結果分開，三次不宣稱顯著或泛化，不挑最高單次作方案成績。

H的Bart Recall三對皆提高，三seed平均D56.57%→H59.56%，新增兩對平均+4.00點；但Bart嚴格AP20261103由D60.94%→H60.06%，有一對下降。Maggie嚴格AP三對均H較低，三seed平均47.05%→43.86%；Recall兩降一升（20261103 D55%→H60%），平均59.99%→56.38%。Marge Recall三對H較低，平均77.66%→70.08%。完整其他角色保留，不把均值方向套成每次同向。

新增兩對矩陣正確數同seed相同（各180／各174），H錯類13／12高於D8／9，背景FP H38／33高於D33／31，Lisa↔Maggie互錯H4／5高於D1／3。AP與矩陣門檻分開，不混算Recall。四個新run沒有逐圖診斷，不能據總量推斷801／180新seed案例或沿用舊H配對競爭原因。

維持D方案作整體候選，H保留Bart Recall改善參考；最高單次I001_D_S20261103嚴格mAP64.93%只是描述，不自動選最終checkpoint。F Maggie／G低誤報仍是單seed參考，不能與三seed平均作同等穩定性結論。

四組程式合計600.03分鐘、各run鐘錶合計600.02分鐘；2026-11-01 19:23:27～2026-11-02 05:23:36整段經過600.14分鐘（約10小時，含程序間空檔），程式與等待時間分開。完整配對與四組來源稽核reports/private/S4_2026-11-02_I001_review_v1/REPORT.md、training_summary、paired_summary／paired_results、interpretation_data及audit／delivery_audit。

I001多seed比較已完成。建議以D方案作後續整體對照，先討論下一項單一變更的具體目的與提案；不沿用mosaic0.5作整體提升、不自行加輪／續訓／追加seed或新逐圖推論，也不直接進test。最終checkpoint與最終評估流程另行確認。

總表2026-11-02_v1六頁30筆／正式完成12筆、65角色／2170參數／690逐輪／72矩陣列；四筆正式trial獨立保存，沒有虛構彙總訓練列。25,901來源格／公式／原結果與格式讀回及變更版面PASS，history與v18保留；配對統計另按定義式交叉驗證。I001已完成，不需重跑四組腳本或GPU。仍S4、未定最終checkpoint，test封存不匯入／推論／調參／選模；沒有新增審圖、身份投票、標註稽核、資料／人工框／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行與四組連跑指令為歷史。

## I001改為一次啟動四組依序訓練，完成後統一更新總表｜2026-11-01（目前有效）

使用者明確要求第一組完成自動接第二組，依序到第四組，並詢問總表是否可最後一次更新。已改為四組序列執行，中途不需等待Codex分析或更新Excel。每組仍由既有入口獨立保存逐輪／最佳與最後EMA／矩陣／日誌，全部完成後Codex逐組核對再一次更新；若中途失敗，已完成成果保留，停止後續並分析已產生的結果，不補0或換seed。

新增reports/private/S4_2026-11-01_I001_sequential_plan_v1/run_all.sh，只負責固定四條正式命令的順序：D20261102→H20261102→H20261103→D20261103。set -e使任一程式非零結束即停止；caffeinate覆蓋整段shell執行。這是使用者執行的啟動腳本，Codex未啟動它；沒有背景排程、並行訓練、自動重試、跳過舊run或隱含續訓。每次仍檢查本trial GPU指紋與新目錄，腳本不可重複啟動，已有目錄會停止。

使用者已改為授權四組依序自動銜接：依docs/I001_TRAINING_PLAN.md最新一次啟動命令執行run_all.sh，全程caffeinate，任一失敗停止；全部完成或中斷後Codex逐組核對並一次更新總表，不需中途等待分析。四組原51份GPU驗收仍適用，test封存。

核對當下四個正式run均未建立，四組新版GPU／各51份來源與指紋均有效。沒有修改模型／訓練入口、設定、seed、資料或評估協定，不需為純命令排序重跑GPU；啟動腳本SHA另封存，不冒充新模型程式驗收。預估四次合計約10小時5分，實際可不同。總表v18／26筆／正式完成8筆與原成績保持，尚未啟動訓練，不預填新結果。

仍S4、test封存不匯入／推論／調參／選模。沒有模型／GPU／optimizer執行、原圖審圖、資料／人工框／身份／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方「每組等Codex核對再給下一組」已由使用者最新序列執行授權取代。

## I001四組GPU已核對PASS，可開始第一組D／seed20261102｜2026-11-01（目前有效）

使用者已完成四組新版GPU：D20261102約16.20秒、H20261102約14.69秒、H20261103約15.05秒、D20261103約14.37秒，19:07:32～19:08:38依序執行。每組MPS FP32／fallback0、正／空2次合成更新、EMA2／batch2與672 padding／NMS／矩陣／FP32存讀PASS；四組合計8次合成更新、正式圖片更新0。H兩組各6次無更新增強前向，合計12次，兩份增強報告／各38來源SHA核對PASS。

Codex唯讀核對每trial的51份目前／封存／準備來源、四個獨立指紋、680組資料、11套件與Python、官方權重、原effective hyp、資料清單、合成矩陣／EMA、seed_receipt與console_audit最終SHA、roundtrip ZIP CRC。seed／training_opt_seed／torch_initial_seed逐組一致，Python／NumPy初始狀態符合對應seed。程式／設定未修改，四份新版PASS適用，不互借report、不把合成lr0.0001／分數當正式訓練設定／成績。Codex未import torch／載入模型／重跑GPU或訓練。

I001四組51份新版GPU驗收均已核對PASS；使用者依docs/I001_TRAINING_PLAN.md最新命令只開始第一組I001_D_S20261102的獨立60輪。完成或失敗後Codex核對報告／逐輪／seed／來源／最佳EMA與時間，再提供第二組；不重跑GPU、不自動連跑、不用test。

第一組固定D家族mosaic1.0／seed20261102／60輪／640／lr0.005／cls0.3、原資料／anchors／評估與EMA，從同官方權重重新開始，不接D／H或合成checkpoint。新目錄runs/experiments/I001_D_S20261102尚未建立，其餘三個正式run也未建立；禁止預建／覆寫／隱含續跑，失敗保留failed／console與部分輸出，不自動CPU／尺寸／batch退讓。原D約150分鐘只是參考，程式與鐘錶時間分開保存。

六頁總表26筆／正式完成仍8筆、45角色／1654參數／450逐輪／48矩陣列；新增四筆GPU驗收，合成分數空白，不預填正式成績。18,285來源格、公式與既有結果／格式讀回、變更版面／報告路徑核對PASS。保留history／v16與v17中間版，v18為補齊驗收報告路徑後的正式交付版本。完整稽核reports/private/S4_2026-11-01_I001_device_review_v1/REPORT.md。

仍S4、四次正式訓練尚未開始，後續每次完成先核對再提供下一組，不自動連跑。未定最終模型，test封存不匯入／推論／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景／原權重／舊run變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。以下待GPU與四組合成命令為歷史，請勿重跑已完成驗收。

## I001四組seed入口已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認四次訓練／時間預算。新增src/run_mps_repeats.py、configs/I001_REPEATS.json、src/summarize_i001_repeats.py及16項I001 CPU測試。固定D／H家族、seed20261102／20261103、四個唯一trial，60輪／640／lr0.005／cls0.3，同官方權重重新開始；不接舊或合成權重。共用入口僅三處seed參數化，舊預設20261029不變，其餘整份程式／vendor不變，已逐字比對H封存，沒有改訓練演算法。實際選項除seed與保存路徑／名稱外等於原家族。

217項不同CPU測試PASS（I00116、診斷101、總表20、訓練準備68、增強5、評估7）；最終137項與80項分程序驗收，重查不重複計數。四組獨立資料乾跑未import torch／建模型／建立run，核對680組資料、原D／H輸入／effective／anchors與環境。51份來源（48核心＋入口／清單／彙總）完整快照與四個不同指紋已保存。總表分類已支援trial／家族／seed與唯一GPU ID、正式必須最佳矩陣；現有22筆來源逐值不變，總表v16原成績保持，不預填新結果或新增虛構彙總列。

使用者依docs/I001_TRAINING_PLAN.md第2步執行四組51份新版合成GPU驗收；完成或失敗後Codex核對各trial指紋／seed收據／MPS FP32／EMA與來源。四組通過後才提供第一組60輪正式命令，逐次完成後核對，不自動連跑、不用test。

四個預計GPU目錄為runs/mps/I001_D_S20261102_device_v1、I001_H_S20261102_device_v1、I001_H_S20261103_device_v1、I001_D_S20261103_device_v1，均未建立。各組640正／空2次合成更新、正式圖片0；H各另6次無更新增強前向。保存seed_receipt核對Python／NumPy／Torch與實際opt.seed，不以假report當實測；合成lr0.0001／分數不當正式訓練設定或成績。指令以&&遇錯停止，不啟動正式60輪。

原H48訓練與H52診斷維持歷史PASS，新51份尚未實測；舊H診斷入口應拒絕目前核心，不改舊report或放寬雜湊。四個正式run均未建立，禁止預建／覆寫／隱含續跑，不自動CPU／尺寸／batch退讓。使用既有Python，無安裝／建環境。完整準備稽核reports/private/S4_2026-11-01_I001_preparation_v1/REPORT.md與操作docs/I001_TRAINING_PLAN.md。

預估新增正式約10小時5分／18.56GB邏輯檔案，GPU驗收／備份另計；新兩對與原探索seed分開彙總，不挑最好seed或宣稱顯著。仍S4、未定最終模型、test封存；沒有實際模型載入／推論／GPU／optimizer、原圖審圖、資料／人工框／身份／場景變更、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待確認提案為歷史。

## I001多seed具體提案完成，待確認｜2026-11-01（目前有效）

已保存docs/I001_MULTI_SEED_PROPOSAL.md。比較D mosaic1.0與H0.5，兩個新seed20261102／20261103各跑D、H，新增4次獨立60輪／640／lr0.005／cls0.3；同官方權重重新開始，不接舊權重或合成checkpoint。原seed20261029結果保留，因此每家族總覽3個seed，但新增兩對結果另列，舊探索結果不冒充事先規劃驗證。

預計順序與獨立目錄：I001_D_S20261102、I001_H_S20261102、I001_H_S20261103、I001_D_S20261103，均在runs/experiments/下，尚未建立。依原D／H估算新增約605.20分鐘（10小時5分），正式run邏輯檔案約18.56GB，GPU驗收／備份另計，實際時間／磁碟佔用可能不同。比較最佳EMA嚴格mAP、逐seed H−D、平均／樣本標準差／範圍，完整列Bart／Maggie與混淆／其他類代價，不挑最好seed或宣稱統計顯著。

使用者確認docs/I001_MULTI_SEED_PROPOSAL.md的4次獨立60輪、配對seed20261102／20261103與約10小時時間預算後，Codex才準備I001固定四組入口／設定、CPU驗收與總表識別，再由使用者新版GPU驗收及逐次執行；本輪只有提案，不用test。

已核對D／H實際opt seed20261029、輸入／effective hyp只差mosaic、同資料／環境／官方權重／anchors、D39／H48封存及vendor一致。原入口的設定／preflight／training_options固定seed，不能直接改舊指令；實作需明確傳入seed及試驗ID，必要共用變更須重新判斷與舊結果可比性，保留舊PASS／雜湊拒絕、不放寬檢查。預計四個trial各自新版GPU合成驗收，Codex核對後使用者依序執行；具體來源檔案數及驗收範圍以實作後為準。

目前僅提案，尚未確認具體seed／組數／時間預算或實作入口／設定／run；沒有模型／GPU／optimizer或新訓練命令。六頁v16總表22筆／正式完成8筆與原成績保持，不新增提案訓練列。仍S4、D／F／G／H候選與參考保持、未定最終模型，test封存不匯入／推論／調參／選模。沒有新增審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整來源核對reports/private/S4_2026-11-01_I001_multi_seed_proposal_v1/REPORT.md；下方未指定seed的討論為歷史。

## H001四組val診斷已完成：Bart困難群組救回1框、混淆代價仍在｜2026-11-01（目前有效）

使用者完成H001最佳56輪EMA的val120診斷，18:22:16～18:22:40、程式／鐘錶約23.79秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標差0，原矩陣逐格相同；52來源、16輸出及最終console／report SHA與既有保護來源PASS。Codex純CPU NumPy獨立核對四組480張配對／976真值標註列，沒有import torch／載入模型／重跑GPU或新增原圖審查。

801／180同群組22 Bart在H為1正確／3判Homer／18未匹配（D0／0／22、F1／0／21、G0／0／22）。H救回180第18列，但F曾抓對的180第19列在H判Homer；18未匹配中13無IoU>0.45同類post-NMS候選、5有重疊但低信心。全部Bart相對D救回1374第3列與180第18列，另失去884第4列／944第1列，固定矩陣38正確不變。不能用少4未匹配當4個抓對，也不證明mosaic因果。

Lisa→Maggie三例1889第5列／1963第4列／1356第1列，Maggie→Lisa為1116第4列；互錯共4，D／F／G皆2。H10錯類中4有合格同類候選但較低IoU，原矩陣配其他類且同類剩餘計FP（1116／4、1889／5、1963／4、180／19）；其餘6無合格同類，不改原配對或分數。Maggie D13／F13／G12／H11正確；相對D流失1116與1705。Marge相對D救回1116／3、失去2299／2與1253／3，矩陣31→30，不將AP Recall−10.26點直接換成框數。

背景FP D／F／G／H30／28／17／30，12空圖0／2／1／2、有真值圖30／26／16／28。H消掉1643 Homer FP，但202 Marge仍在、另有8 Marge；不保住G低誤報。全部244真值／600背景／932候選／240 Maggie子集／244候選細節與22 Bart群組／4競爭案例保存reports/private/S4_2026-11-01_H001_val_diagnostic_review_v1/REPORT.md及CSV／summary／audit。

建議下一步先討論多seed重複驗證的具體方案，優先檢查D001整體候選與H001的Bart改善是否穩定；seed清單、組數與時間預算待確認，不直接追加mosaic中間值、加輪或續訓，不使用test。確認具體提案後才實作與由使用者執行GPU。

D整體候選／F Maggie AP參考／G固定門檻低誤報／H Bart嚴格AP參考保持，未定最終模型。六頁v16總表22筆／正式完成8筆與原訓練成績不變，診斷不新增訓練列。仍S4、test封存不匯入／推論／調參／選模，沒有資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。H診斷已完成，下方GPU／val命令為歷史，請勿重跑。

## H001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/H001_val_device_2026-11-01_v1，17:48:08～17:48:23，程式／鐘錶約14.83秒。固定H001最佳56輪EMA、MPS FP32／fallback0、2張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0。缺席類別None保留，合成零分不當辨識成績。

Codex唯讀核對52份目前／封存／準備來源指紋、11套件與Python、680組train／val來源、D／F／G各自59／66／68份歷史來源、16份輸出雜湊、全部CSV讀回／逐圖矩陣加總、原最佳權重SHA及console_audit最終SHA；既有保護來源保持。沒有import torch／載入模型或重跑GPU，程式／設定未改，新52份指紋仍適用。64合成PASS不保證完整640必然成功。

H001新版52份診斷合成GPU已核對PASS；由使用者依docs/H001_VAL_DIAGNOSTIC.md最新完整命令執行一次H最佳56輪val120，完成／失敗後Codex先核對指標與原矩陣重現，再純CPU比較D／F／G既有輸出。不重跑合成／訓練／D／F／G模型，不用test。

完整run預計runs/diagnostics/H001_val_best56_2026-11-01_v1，目前未建立。需120唯一ID／244真值／12空，五類85／39／66／34／20；原最佳56輪6×6矩陣逐格相同、整體／五類P／R／AP差≤1e-6。不符保存REPRODUCTION_MISMATCH停止比較，不改門檻／資料／座標取整湊分、不自動CPU／batch／尺寸退讓。禁止預建／覆寫／隱含續跑，失敗保留日誌。

重現後才純CPU保存244列四組真值／三種對H轉移、600列背景、932列候選／240列Maggie子集與Bart場景摘要；重點801／180同群組22 Bart、Lisa／Maggie互錯與Marge代價。最高信心／IoU／合格候選／原矩陣匹配分開，不跨run硬配索引，不混算AP Recall或當因果。D／F／G既有輸出不重跑。

六頁v16總表22筆／正式完成8筆與原成績保持，診斷不新增訓練列；仍S4、未定最終模型或下一訓練參數，test封存不匯入／推論／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整稽核reports/private/S4_2026-11-01_H001_val_device_review_v1/REPORT.md。以下待GPU命令為歷史，請勿重跑已完成驗收。

## H001四組val診斷已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認docs/H001_VAL_DIAGNOSTIC_PLAN.md。新增src/diagnose_h001_val.py、configs/H001_VAL_DIAGNOSTIC.json、src/compare_dfgh_val.py及27項H CPU測試，沿用未改旁錄；48核心＋4診斷共52份完整指紋與快照。固定H001最佳56輪EMA／SHA開頭b2e16bfe、val120／244框／12空、640／batch2／workers0、MPS FP32／fallback0與原AP／矩陣協定，optimizer0。

101項不同CPU測試PASS（H新增27、既有74）；最後27項於最後版本重查，不重複計入101。涵蓋四組真值對齊、Lisa同類／Maggie雙類候選、None／有限值、門檻／一對一競爭、歷史PASS與未重現報告拒絕、禁止覆寫／符號連結。獨立資料乾跑不import torch／建模型／建立run，核對680組來源、固定H權重與原結案、D／F／G自身59／66／68份封存來源；用G紀錄作第四組的CPU介面測試明示為假輸入，不當H實測。

使用者依docs/H001_VAL_DIAGNOSTIC.md第2步執行新版52份診斷合成GPU驗收；完成／失敗後Codex核對來源、MPS FP32／固定H最佳56輪EMA、原旁錄／NMS／矩陣與CSV，通過後才提供一次H val120完整命令。D／F／G不重跑、test封存。

新版合成預計runs/diagnostics/H001_val_device_2026-11-01_v1，尚未建立：2張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0，缺席類別保留None，合成分數不當成績。H訓練48份及G診斷49份PASS不代替新52份診斷驗收，不改舊報告或放寬雜湊。原訓練入口／vendor／舊診斷程式與全部原run保持；console關閉後另存console_audit核對最終SHA。

完整val命令等新GPU報告核對後才提供，預計runs/diagnostics/H001_val_best56_2026-11-01_v1，尚未建立。需120唯一ID／244框／12空、H最佳56輪原矩陣逐格重現、整體／五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH停止比較，不改門檻或座標湊分、不自動CPU／batch／尺寸退讓。重現後純CPU比較244列四組真值／三組對H轉移、600列背景、932列候選及240列Maggie子集、Bart場景摘要。801／180同群組22 Bart、不沿用24分母；不預填H案例或原因，不混算AP與矩陣Recall。

總表v16六頁22筆／正式完成8筆與原成績保持，診斷不新增訓練列。仍S4，未定最終模型或下一訓練參數；test封存不匯入／推論／調參／選模。Codex沒有載入模型／GPU／optimizer、原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整準備稽核reports/private/S4_2026-11-01_H001_val_diagnostic_preparation_v1/REPORT.md。下方待確認提案為歷史。

## H001最佳56輪逐圖診斷提案完成，待確認｜2026-11-01（目前有效）

已保存docs/H001_VAL_DIAGNOSTIC_PLAN.md，固定H001最佳56輪EMA／SHA開頭b2e16bfe、同val120／244框／12空、640／batch2／workers0、MPS FP32／fallback0及原AP／矩陣協定，optimizer0。只新增H一次推論，D最佳56輪／F最佳46輪／G最佳60輪使用已完成輸出，依各自封存來源核對，不重跑舊入口或放寬歷史雜湊。

比較Bart全部66真值與801／180同群組22 Bart是否救回、Lisa／Maggie互錯由D2增H4的逐圖代價、Marge與Homer取捨，以及背景FP四組30／28／17／30。保存244列四組真值與D→H／F→H／G→H轉移、600列四組背景表、932列候選（每組233，包含Lisa雙類線索）及240列Maggie子集；列數不是框數。最高IoU／最高信心／合格候選／原矩陣實際配對分開，不混算AP Recall或推論因果。

使用者確認docs/H001_VAL_DIAGNOSTIC_PLAN.md後，Codex準備固定H001最佳56輪EMA的val120診斷與D／F／G／H四組CPU比較；先CPU測試／乾跑，再由使用者新版合成GPU驗收，核對通過後提供一次H val120命令。不重跑D／F／G，不用test。

擬新增H診斷入口／設定／四組CPU工具與測試，沿用未改旁錄。按48核心加4份診斷預期52來源，實作後依實際相依確認；原H訓練48份／G診斷49份PASS不當新版H診斷已實測。合成缺席類別None保留，有真值與正式五類須有限。完整重現需120唯一ID／244框／12空、H最佳56輪原矩陣逐格相同、整體與五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH停止比較，不改門檻／資料／座標取整湊分。

目前僅提案，具體方案待確認，沒有新入口／設定／run／GPU命令或模型運算。六頁v16總表22筆／正式完成8筆與全部原成績保持，診斷不新增訓練列。仍S4，D整體／F Maggie／G低誤報／H Bart嚴格AP參考保持，未定最終模型或下一訓練數值；test封存。沒有新增原圖審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方尚未提案為歷史。

## H001已完成：最佳56輪，Bart嚴格AP改善、整體未超過D001｜2026-11-01（目前有效）

H001完整60輪／33600 batch／625次optimizer更新，使用者MPS FP32／fallback0實跑PASS。Codex唯讀核對48份當前／封存來源、11套件／Python、同680組train／val資料／官方權重／anchors、D001實際opt與輸入／effective hyp及39份快照、全部逐輪／五類／矩陣與fitness、best／last SHA與ZIP CRC；未import torch／載入模型／推論或重跑GPU。

相對D001只有mosaic1.0→0.5，cls0.3／有效0.01875、box0.05／obj0.7／lr0.005／60輪／640／seed／anchors／其餘增強與評估保持，官方權重重新開始、resume=False。最佳56輪P83.01%／R71.54%／mAP50 77.28%／嚴格mAP64.45%；D64.83%，H較D低0.37545百分點。最後60輪嚴格mAP62.94%，不可混用最後與最佳成績；mAP50單項最高52輪78.13%，仍依原fitness採56輪。

Bart嚴格AP56.14%→61.00%（+4.85點）、Recall57.58%→58.55%（+0.97點），Homer嚴格AP／Recall亦改善；Marge Recall79.49%→69.23%、Lisa嚴格AP80.27%→73.34%、Maggie嚴格AP46.11%→45.72%／Recall64.98%→59.93%退步。H最佳矩陣182正確／10錯類／52未匹配／30背景FP（D180／7／57／30）。Bart38正確／4錯類／24未匹配，D38／1／27，少未匹配不能當多抓對；Lisa→Maggie3、Maggie→Lisa1，互錯由D2增為H4。未保存H逐圖候選，不定位特定sample_id或推斷轉移／因果。

後十輪平均嚴格mAP61.98%→63.30%，val box／cls降、obj略升，沒有足夠證據判定持續過擬合；最後比最佳退步不保證加輪能救回。程式152.61分鐘／鐘錶152.61分鐘，10:25:14～12:57:50、約2小時32分37秒，較D多2.62分鐘，成本相近。autocast FutureWarning未中斷這次完整訓練，不改vendor；單seed與固定val限制保持。

最佳56輪；嚴格mAP64.45%低於D64.83%。Bart嚴格AP61.00%／Recall58.55%較D提高4.85／0.97點，Homer亦改善；Marge Recall69.23%、Lisa嚴格AP73.34%、Maggie嚴格AP45.72%／Recall59.93%退步。原矩陣182正確／10錯類／52未匹配／30背景FP，Lisa與Maggie互錯4框。保留D整體、F的Maggie與G低誤報參考，H作Bart嚴格AP改善參考，尚未定最終模型。

建議先討論H001最佳56輪的val逐圖診斷，重用D／F／G既有輸出，核對Bart提升是否涵蓋801／180同場景，以及Lisa與Maggie混淆代價；確認後才實作新版入口與GPU驗收。不直接加輪、續訓或使用test。

六頁總表22筆／正式完成8筆、45角色／1530參數／450逐輪／48矩陣列。history與2026-11-01_v16保存，17,561來源格／公式／既有結果與格式讀回及六頁變更版面PASS；A～G及所有合成／失敗紀錄保持。完整分析reports/private/S4_2026-11-01_H001_review_v1/REPORT.md、summary／comparison_DFGH／audit／delivery_audit。

仍S4、尚未定最終模型。H001診斷僅下一步建議，尚未確認／實作／GPU驗收／執行；原48份訓練PASS不當新診斷已驗收。train560參與optimizer，val120只驗證／選最佳輪，test120封存、不匯入labels/test／調參／選模。沒有新增原圖審圖、資料／人工框／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／全部舊run保持。H001已完成，下方可開始與正式命令為歷史，請勿重跑。

## H001新版GPU已核對PASS，可開始正式60輪｜2026-11-01（目前有效）

使用者完成runs/mps/device_check_2026-11-01_H001_v1，10:18:42～10:18:59、程式／鐘錶約16.70秒。MPS FP32／fallback0，原640正／負例各1次合成更新、有限梯度／參數變動、EMA2／batch2與672 padding／NMS／矩陣／FP32存讀PASS。增強正／空×四張／九張／單張共6次eval／no_grad前向PASS，均[1,3,640,640]／MPS FP32／有限輸出，空例0框；這六次optimizer更新0。正式圖片更新0，合成lr0.0001與分數不當正式lr0.005或H成績。

Codex唯讀核對48份目前／封存來源、11套件／Python、680組資料、官方權重、mosaic0.5／有效cls0.01875／box0.05／obj0.7、原評估與合成checkpoint ZIP CRC。增強report與root checks一致，38份合成PNG／TXT／cache雜湊正確，6組輸入雜湊與框數逐一等於CPU 640驗收，非只驗hyp字面值。未import torch／載入模型或重跑GPU。程式／設定未再改動，新48份驗收適用；不延伸為未執行的正式60輪已驗收。

H001新版48份GPU與增強三路6次無更新前向已核對PASS；現在由使用者依docs/H001_TRAINING_PLAN.md最新完整命令開始獨立60輪／640／mosaic0.5／cls0.3，同官方權重重新開始。完成／失敗後Codex分析；不重跑GPU、不預建／續訓、test封存。

runs/experiments/H001未建立，禁止預建／覆寫／隱含續跑；失敗保留run／failed／console交Codex，不自動CPU／batch／尺寸退讓。相對D001只改mosaic1.0→0.5，cls0.3／60輪／640／lr0.005、box0.05、原seed／anchors／其他增強／資料／評估保持，不接D／F／G或合成checkpoint續訓，不把effective當輸入再縮放。實際增強序列不保證與D相同，機率不當精確配額。

六頁總表22筆／40角色／1463參數／390逐輪／42矩陣列，正式完成仍7筆。新增GPU_CHECK_H001_001合成紀錄，H001正式列可開始、成績空白；history與2026-11-01_v15、15,993來源格／公式／既有結果與格式讀回及變更版面PASS，角色／逐輪／矩陣三頁保持，合成分數不列正式辨識成績。完整稽核reports/private/S4_2026-11-01_H001_device_review_v1/REPORT.md。

正式完成後Codex核對逐輪／五類／best與last EMA／原矩陣、來源及程式／鐘錶時間，主要比較D001最佳56輪，兼看F／G取捨。主看嚴格mAP，Bart／Maggie及其他類與成本完整呈現，不混算AP與矩陣Recall、不預填H最佳輪／更新次數或成績。仍S4、D／F候選與G低誤報參考保持，test封存不匯入／調參／選模。沒有新增原圖審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入，原圖／權重／全部舊run保持。以下待GPU為歷史。

## H001已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認mosaic0.5，新增configs/H001.json、configs/hyp.H001.yaml、共用入口H分流與src/h001_augmentation_probe.py。相對D001只改mosaic1.0→0.5，cls保持0.3／有效0.01875、box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／其他增強與評估保持。同官方權重重新開始，不接D／F／G或合成權重、不重複縮放effective。

167項不同CPU測試PASS（訓練準備68、總表20、診斷／歷史保護74、增強5），H相關14項於最後版本另重查PASS，不重複計入167。另以640合成PNG／TXT實際走原dataset四張／九張／非拼接、正例／全空例6組，形狀／合法框與機率邊界PASS；只寫暫存及本準備目錄cpu_augmentation_synthetic，不載入YOLO／checkpoint或GPU／optimizer。來源資料乾跑獨立程序不import torch／建模型／run。

核對D001實際opt、輸入／effective hyp、39份封存與同680組資料；新版核心48份包含H設定／hyp與增強驗收helper，已保存快照／指紋與11套件。共用入口已變更，原G訓練45份／G診斷49份及其他歷史PASS均非H已實測；舊G診斷入口預期拒絕目前核心，完成成果保持，不改鬆雜湊或重跑歷史。mosaic機率改變不保證逐輪亂數實現與D相同，也不證明Bart成因。

使用者依docs/H001_TRAINING_PLAN.md第2步執行新版H001 GPU合成驗收（原2次合成更新＋增強三路正空例6次無更新前向）；完成／失敗後Codex核對48份來源、實際增強分支與MPS／FP32，再提供獨立60輪命令。不重跑舊實驗、不用test。

新run預計runs/mps/device_check_2026-11-01_H001_v1，目前未建立。原640正／負例各1次合成更新、EMA2／batch2／672 padding／NMS／矩陣／FP32存讀保持；追加增強正／空×四張／九張／單張的6次eval／no_grad前向，0額外optimizer更新。正式圖片更新0；合成lr0.0001不是正式lr0.005，分數不當H成績。合成來源／cache／分支報告只寫新run的augmentation_probe/，不能只驗hyp字面值。模型運算僅由使用者執行，Codex未啟動GPU。失敗保留、不覆寫／續跑，不自動CPU／尺寸／batch退讓。

六頁總表21筆／40角色／1435參數／390逐輪／42矩陣列，正式完成仍7筆；H001已準備待GPU，正式成績全空。history與2026-11-01_v14保存，15,827來源格／公式／既有內容與格式讀回、變更版面PASS，角色／逐輪／矩陣三頁保持。完整準備報告reports/private/S4_2026-11-01_H001_preparation_v1/REPORT.md。

runs/experiments/H001未建立，禁止預建／覆寫／隱含續訓。GPU核對後才提供正式60輪完整命令，不預填H最佳輪／更新次數／成績。D／F候選與G低誤報參考保持，仍S4、test封存不匯入／調參／選模。沒有新增原圖審圖、原資料／人工框／身份／場景變更、安裝、建環境、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原權重／全部舊run保持。下方H待確認／未實作為歷史。

## H001資料增強提案完成，待確認｜2026-11-01（目前有效）

使用者同意先準備下一個單一變更提案，已保存docs/H001_PROPOSAL.md。建議以D001為主要對照，只改mosaic1.0→0.5；cls回到並保持D的0.3／有效0.01875，box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／其餘增強／評估保持。同官方權重重新開始，不接D／F／G或合成權重續訓、不用effective作輸入重複縮放。

已核對D001實際opt rect=False、輸入／effective hyp與39份快照、當前45訓練核心／49診斷來源及vendor資料載入行為。mosaic0.5是抽樣機率，不是精確半數配額；原拼接分支仍80%四張／20%九張，非拼接仍有letterbox／幾何／HSV／翻轉。相同seed不保證亂數消耗與增強實現相同。G的801／180同場景22 Bart全未匹配只是換方向探索的線索，不證明mosaic造成問題或H一定改善，不由候選推斷原始網路或標註原因。

使用者確認docs/H001_PROPOSAL.md：以D001為基準只改mosaic1.0→0.5，cls保持0.3，其餘固定。確認後才實作H001、CPU合成增強分支測試／資料乾跑及使用者新版GPU驗收；Codex核對後才提供獨立60輪命令。不沿用G001的cls0.375或舊PASS。

新增驗收重點：現有device-check只用合成張量驗模型／loss，沒有走mosaic載入路徑，不能當新增強行為已驗收。實作須補CPU合成圖片／標註的四張／九張／非拼接／正空例及機率邊界檢查，並由使用者新版GPU驗收核對合成載入輸出送MPS／FP32與形狀／有限值證據。合成檔與cache僅寫暫存／新run，不動原資料。實際追蹤清單／測試數／合成運算scope實作後明列；G訓練45份／診斷49份PASS不當H已實測，不改舊報告或放寬雜湊。

目前僅提案，mosaic0.5與具體方案尚待確認；沒有H設定／入口／run／GPU或訓練命令，不新增總表列或成績。v13六頁20筆／正式完成7筆及原成績保持，D／F候選與G低誤報參考保持，仍S4、test封存。沒有模型／GPU／optimizer／訓練、新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方尚未指定下一項數值為歷史。

## G001三組val診斷已完成：低誤報與弱類代價分開｜2026-11-01（目前有效）

使用者完成G001最佳60輪EMA逐圖診斷，09:36:42～09:37:06、程式／鐘錶約24.18秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標差0、原矩陣逐格相同；49來源／15輸出與既有保護來源PASS。Codex純CPU NumPy獨立核對D／F／G共360張配對、732真值標註列，未import torch／模型或新增審圖。

背景FP30／28／17，G主要減少Homer／Marge／Lisa，108張有真值圖片30／26／16，12空標註圖0／2／1；G仍有1643 Homer FP，不能說空背景全面優於D。Bart4錯類：2299／2326原D與F未匹配轉錯，617延續D錯類、1367原D與F正確轉錯。801／180同群組22 Bart在G全未匹配（D22、F21），其中17無IoU>0.45同類post-NMS候選、5有重疊但信心未過0.25，不是只降信心門檻就能全部救回，也不是原始網路無預測的證明。

Maggie相對F少1正確：1889第3列F正確→G Lisa錯類，同類重疊最高信心0.2171未過0.25；661錯類→未匹配不當救回。G共7錯類有6無合格同類候選，108第2列Marge例外：同類conf0.8079／IoU0.6215，但原矩陣配較高IoU0.7893的Homer（conf0.3630），剩餘Marge算背景FP；不改配對／原分數。完整244三組真值／600背景／495重點候選與180 Maggie子集保存reports/private/S4_2026-11-01_G001_val_diagnostic_review_v1/REPORT.md。

下一步先討論以D001為主要對照、轉向資料增強的單一超參數提案；數值與具體方案尚待確認，不再直接細切cls、加輪／續訓或用test。若優先確認近似mAP差距的穩定性，可另提多seed方案，不與新參數同時變更。

D001整體候選／F001較佳Maggie參考／G001固定門檻低誤報參考保持；仍S4、test封存，AP與矩陣門檻不混算、不預設因果。六頁v13總表20筆／正式完成7筆與原成績保持，診斷不新增訓練列。沒有模型／GPU重跑、權重更新、新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行／未重現為歷史，請勿重跑已完成命令。

## G001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/G001_val_device_2026-11-01_v1，09:34:40～09:34:55，程式／鐘錶約14.51秒。固定G001最佳60輪EMA、MPS FP32／fallback0、2張64×64合成圖／1 Bart真值／1空例、正式圖片0、optimizer0。缺席類別None保留，合成分數不當辨識成績。

Codex唯讀核對49份目前／封存來源、11套件與Python、680組train／val來源、D／F自身封存比較來源、15份固定輸出雜湊、全部CSV讀回與逐圖矩陣加總、原最佳權重SHA，既有保護來源保持。未import torch／模型或重跑GPU；程式／設定未改，新49份指紋適用，64合成PASS不保證完整640必然成功。

G001新版49份診斷合成GPU已核對PASS；由使用者依docs/G001_VAL_DIAGNOSTIC.md最新完整命令執行一次val120，完成／失敗後Codex先核對重現，再純CPU比較D／F既有輸出。不重跑合成／訓練／D／F模型，不用test。

新完整run預計runs/diagnostics/G001_val_best60_2026-11-01_v1，目前未建立。需120唯一ID／244真值／12空，原最佳60輪矩陣逐格相同、整體／五類P／R／AP差≤1e-6，不符保存REPRODUCTION_MISMATCH停止比較結論。optimizer0，不更新／另存模型權重；不預建／覆寫／隱含續跑，失敗保存，不自動CPU／尺寸／batch退讓。

重現後才純CPU輸出244列三組真值、600列背景、495列重點候選／180列Maggie子集，分開最高信心／IoU／合格候選／實際匹配，不跨run硬配索引、不混算AP Recall或當因果。D／F既有輸出不重跑。六頁v13總表20筆／正式完成7筆與原成績保持，診斷不新增訓練列；仍S4、test封存、未定H001或最終模型。沒有新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整核對reports/private/S4_2026-11-01_G001_val_device_review_v1/REPORT.md；以下待GPU為歷史。

## G001三組逐圖診斷已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認方案，新增src/diagnose_g001_val.py、configs/G001_VAL_DIAGNOSTIC.json、src/compare_dfg_val.py及22項CPU測試，沿用未改旁錄。固定G001最佳60輪EMA／SHA開頭b7c7e50c、原val120／244框／12空、640／batch2／workers0、MPS FP32／fallback0及原AP／矩陣協定，optimizer0。45核心＋4診斷共49份已指紋／快照封存；原訓練入口、vendor、D／F舊入口、共用旁錄與全部原run／權重保持。

74項CPU測試PASS（G新增22、既有診斷／歷史保護52），未載入YOLO／checkpoint或執行GPU。資料乾跑獨立程序不import torch／建模型／run，核對680組資料、G原結案／最佳權重、D／F各自封存與59／66份來源，Python／套件與vendor同協定；重用D最佳56輪、F最佳46輪已完成逐圖輸出，不要求舊指紋等於新49份、不放寬或改寫歷史保護。G訓練45份與F診斷47份PASS不是新診斷已實測。

由使用者依docs/G001_VAL_DIAGNOSTIC.md第2步執行49份新版診斷合成GPU驗收；完成／失敗後Codex核對，通過後提供一次val120完整命令。不重跑訓練／D／F模型，不用test。

新合成預計runs/diagnostics/G001_val_device_2026-11-01_v1：2張64×64合成圖（1 Bart真值／1空例）、正式圖片0、optimizer0，驗NMS／旁錄／原座標／矩陣／CSV與來源。保留缺席類別None、有真值與完整val五類有限值檢查，不能填0或放寬正式檢查。合成不當辨識成績或640資源保證。合成與完整val兩run均未建立，禁止預建／覆寫／隱含續跑；失敗保存，不自動CPU／尺寸／batch退讓。

完整val120預計另存G001_val_best60_2026-11-01_v1，目前不提供啟動命令。須120唯一ID／244框／12空，原最佳60輪矩陣逐格相同、整體／五類指標差≤1e-6，不符保存REPRODUCTION_MISMATCH停止比較結論。重現通過後才純CPU保存244列三組真值表、D→G與F→G轉移、600列三組背景計數（分空／有真值圖片）、495列重點候選與180列Maggie子集；最高信心／IoU／合格候選／實際配對分開，不跨run硬配索引、不混算AP Recall或當因果。801／180同群組22 Bart真值不作獨立場景證據，不預填候選總數或案例ID。

六頁v13總表20筆／正式完成7筆及G原成績保持，診斷不新增訓練列。D／F候選與G低誤報參考保持，仍S4、test封存，未指定H001或最終模型。沒有GPU／模型推論／optimizer／訓練、新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整準備報告reports/private/S4_2026-11-01_G001_val_diagnostic_preparation_v1/REPORT.md；下方待確認／未實作為歷史。

## G001最佳60輪逐圖診斷提案完成，待確認｜2026-11-01（目前有效）

使用者同意先完成下一步具體提案，已保存docs/G001_VAL_DIAGNOSTIC_PLAN.md。固定G001最佳60輪EMA／SHA開頭b7c7e50c、同val120／244框／12空、640／batch2／workers0、MPS FP32／fallback0與原AP／矩陣協定，optimizer0。只新跑G一次，重用已完成且按自身封存來源核對的D001最佳56輪與F001最佳46輪，不重跑或修改舊入口／指紋。

診斷背景FP30／28→17發生在哪些圖片／類別、Bart4錯類的D／F原狀態、Maggie12正確的流失與候選競爭，保留五類全部244真值的三組狀態與兩組轉移。背景600列保存三組計數與G−D／G−F，預計495列重點候選（每組165）／Maggie子集180；列數不是框數。最高IoU、最高信心、合格候選與實際矩陣配對分開，不跨run硬配預測索引，不混算AP Recall或當因果。801／180同群組22個Bart真值，不沿用歷史24分母。

使用者確認docs/G001_VAL_DIAGNOSTIC_PLAN.md後，Codex才準備固定G001最佳60輪EMA的val120診斷與D／F／G三組CPU比較；先CPU測試／乾跑，再由使用者新版合成GPU驗收，Codex核對後提供一次val120完整命令。不重跑D／F、不用test。

擬新增G診斷入口／設定／三組比較工具及CPU測試，沿用未改旁錄；按45核心＋4診斷預期49份，以實作後相依清單為準。G訓練45份與F診斷47份PASS都不代表新診斷已實測。保留合成缺席類別None、有真值與正式val五類有限值的回歸保護，不重犯math.isfinite(None)。完整驗收需120唯一ID／244框／12空、原最佳60矩陣逐格相同、整體／五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH停止比較，不改門檻／原座標取整湊分，不自動CPU／batch／尺寸退讓。

目前只有提案與來源／交接核對，尚未確認具體方案或實作入口／設定／run，沒有GPU／模型推論／optimizer／新訓練命令。v13六頁20筆／正式完成7筆與原成績保持，診斷不新增訓練列。仍S4、D／F候選與G低誤報參考保持，未指定H001數值或最終模型、test封存；沒有新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方尚未有具體診斷提案為歷史。

## G001已完成：最佳60輪，嚴格mAP持平、背景誤報減少｜2026-11-01（目前有效）

G001完整60輪／33600 batch／625次optimizer更新，使用者MPS FP32／fallback0實跑PASS。Codex唯讀核對45份當前／封存來源、11套件／Python、同680組train／val資料／官方權重／anchors、原opt與輸入／effective hyp、全部逐輪／五類／原矩陣與fitness、最佳／最後EMA SHA與ZIP CRC，未import torch／載入模型／重跑GPU。

相對D001只改cls0.3→0.375，有效0.0234375，box0.05／obj0.7／lr0.005／60輪／640／seed／anchors／增強／評估保持，從同官方權重重新開始，沒有續訓。最佳暨最後第60輪P90.80%／R71.71%／mAP50 79.14%／嚴格mAP64.75%；D64.83%、F64.74%幾乎持平（G−D −0.07720點、G−F +0.00741點），單seed不能據此宣布穩定勝負。

G的Maggie嚴格AP45.74%／Recall60%，未保住F53.00%的AP改善；Bart Recall54.55%仍低於D57.58%；Lisa嚴格AP82.74%／Recall82.35%改善，其他類取捨完整列報。最佳矩陣244真值為183正確／7錯類／54未匹配／17背景FP（D180／7／57／30，F184／5／55／28）。G低誤報是同val固定門檻優點，Bart37正確／4錯類／25未匹配、Maggie12／1／7仍有問題；Lisa→Maggie1、Maggie→Lisa1。尚無G逐圖候選，不推斷案例ID或同一框轉移。

後十輪平均嚴格mAP62.29%→63.63%，val box／obj略降、cls略升，無F那種同向後期退步，但最佳在最後不保證加輪有效，不直接續訓。cls／total加權尺度不同不跨組比loss大小，AP與固定矩陣不混算Recall。程式152.68分鐘／鐘錶152.68分鐘，06:08:55～08:41:35；記憶體只報取樣最高，不當精確峰值。

最佳暨最後60輪；嚴格mAP64.75%與D64.83%／F64.74%近乎持平。P90.80%／R71.71%，背景FP17低於D30／F28；Maggie嚴格AP45.74%未保住F53.00%，Recall60%，Bart Recall54.55%仍低於D57.58%。保留D整體／F弱類候選，G作固定門檻低誤報參考，未定最終模型。

先討論G001最佳60輪val逐圖診斷，重用D／F既有輸出，釐清背景FP下降與Bart／Maggie取捨；確認後才實作新版入口及驗收。不直接加輪、續訓或用test。

六頁總表20筆／正式完成7筆、40角色／1376參數／390逐輪／42矩陣列。history與2026-11-01_v13保存，15,506來源格／公式／格式與版面驗收PASS，A～F成果保持；G最佳即最後60輪，best／last獨立保存，不假定檔案SHA必相同。完整分析reports/private/S4_2026-11-01_G001_review_v1/REPORT.md與summary／comparison_DFG／audit／delivery_audit。

仍S4、未定最終模型；G001診斷尚未提案確認／實作／GPU驗收／執行，訓練45份PASS不當新診斷已實測。test封存，不匯入labels/test、不調參或選模。沒有新增審圖、資料／標註／身份／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／全部run保持。G訓練已完成，下方可開始／待執行命令只供歷史，請勿重跑。

## G001新版GPU已核對PASS，可開始正式60輪｜2026-11-01（目前有效）

使用者完成runs/mps/device_check_2026-11-01_G001_v1，06:04:47～06:05:03、程式／鐘錶約16.36秒。MPS FP32／fallback0、640正／負例有限梯度／參數改變各1次合成更新、EMA2、batch2／672 padding、NMS／矩陣／FP32 checkpoint存讀PASS，正式圖片更新0。合成lr0.0001與分數不當正式lr0.005或G001成績。

Codex唯讀核對45份目前程式／封存快照、11套件／Python、680組資料、官方權重、有效cls0.0234375／box0.05／obj0.7與原評估，合成checkpoint ZIP CRC通過。未import torch／模型或重跑GPU。程式／設定未再變更，新驗收仍適用；歷史F訓練／診斷成果保持，不把該歷史指紋當新版驗收。

G001新版45份GPU已核對PASS；現在由使用者依docs/G001_TRAINING_PLAN.md最新完整命令開始獨立60輪／640／輸入cls0.375，同官方權重重新開始。完成／失敗後Codex分析；不重跑GPU、不預建／續訓、test封存。

runs/experiments/G001尚未建立，禁止預建／覆寫／隱含續跑；失敗保存run／failed／console交Codex，不自動CPU／batch／尺寸退讓。相對D001只有cls0.3→0.375，60輪／640／lr0.005、box0.05、原seed／anchors／增強／資料／評估保持，不接D／F或合成checkpoint續訓，不把effective作輸入重複縮放。

六頁總表20筆／35角色／1309參數／330逐輪／36矩陣列，正式完成仍6筆。新增GPU_CHECK_G001_001合成紀錄，G001正式列可開始、成績空白；history與2026-11-01_v12、13,938來源格讀回／公式與變更版面PASS。按穩定ID保留所有舊結果與格式，角色／逐輪／矩陣三頁保持，合成分數不列正式辨識成績。完整稽核reports/private/S4_2026-11-01_G001_device_review_v1/REPORT.md。

正式完成後Codex分析最佳／最後EMA、五類／逐輪／原矩陣、來源與兩種時間，主要比較D001最佳56輪及F001最佳46輪。cls／total加權尺度不同不跨組直接比loss大小，AP與固定矩陣門檻不同不混算Recall；不預填G最佳輪／optimizer次數或成績。保留D／F候選，仍S4、test封存。沒有新增審圖、資料／標註／場景切分變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／權重／舊run保持。以下待GPU為歷史。

## G001已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認輸入cls0.375，新增configs/G001.json、configs/hyp.G001.yaml與共用入口G001分流。相對D001只改cls0.3→0.375，預期effective cls0.0234375；box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／增強／評估保持。同官方權重重新開始，不接D／F或合成權重續訓，不重複縮放effective。cls／total加權尺度不同，不跨組比大小當改善。

129項CPU測試PASS（訓練準備59、總表18、診斷／歷史保護52），未載入YOLO／checkpoint或執行GPU。資料乾跑不import torch／建模型／run，核對D001實際opt、輸入／effective hyp與39份封存、同680組資料；新版核心45份已保存指紋／快照與11套件。共用入口已改，F001訓練43份／診斷47份及D／E歷史PASS均非新版已實測；F001完成與原成績保持，舊診斷入口預期拒絕當前核心，不改鬆雜湊或重跑歷史。

使用者依docs/G001_TRAINING_PLAN.md第2步執行新版G001合成GPU驗收；完成／失敗後Codex核對45份來源／有效cls0.0234375／EMA與存讀，通過後才提供獨立60輪指令。不重跑舊實驗、不用test。

預計runs/mps/device_check_2026-11-01_G001_v1：640合成正／負例各1次optimizer更新、batch2／672 padding、EMA2／NMS／矩陣／FP32 checkpoint存讀。合成lr0.0001與分數不是正式lr0.005或G成績，正式圖片更新0。Codex未執行GPU／模型推論／optimizer；該run及runs/experiments/G001均未建立，禁止預建／覆寫／隱含續跑，失敗保留，不自動CPU／batch／尺寸退讓。

六頁總表19筆／35角色／1281參數／330逐輪／36矩陣列，正式完成仍6筆；G001已準備待GPU，成績全部留空。history與2026-11-01_v11保存，13,772來源格／公式與所有既有內容／格式讀回、變更版面驗收PASS，角色／逐輪／矩陣三頁保持。完整準備報告reports/private/S4_2026-11-01_G001_preparation_v1/REPORT.md。

D001整體候選與F001高Precision／Maggie候選保持，仍S4、未定最終模型，test封存不匯入／調參／選模。沒有新增審圖、資料／人工框／身份／場景切分變更、安裝、建環境、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入；原圖／官方權重／舊run保持。以下G待確認／未實作為歷史。

## G001中間分類權重提案完成，待確認｜2026-11-01（目前有效）

使用者同意規劃下一步，已保存docs/G001_PROPOSAL.md。建議以D001為主要基準，唯一主動變更輸入cls0.3→0.375（提高25%，為D0.3與F0.45中間值），依原公式有效cls0.0234375；box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、seed／anchors／增強及評估協定保持。同官方權重重新開始，不接D／F best或last、不用effective作輸入重複縮放。

已核對D／F原opt、輸入／effective hyp與自身39／43份封存快照，以及目前F診斷47份／同680組資料。F001診斷已完整重現：Maggie13正確有兩進兩出、Bart同場景22真值仍21漏抓，Marge固定門檻31正確未變。這支持先探索較溫和權重的方向，不能證明0.375會改善或成績線性居中；加權cls／total loss尺度不同，不跨組比大小當改善。

使用者確認docs/G001_PROPOSAL.md：以D001為基準，僅輸入cls0.3→0.375（預期有效0.0234375），其餘固定。確認後才實作G001、CPU測試／乾跑、使用者新版GPU驗收；Codex核對後才提供獨立60輪命令。

目前只有提案，cls數值與具體方案尚待確認；無G001設定／hyp／入口／run或GPU／訓練命令，不新增總表列或成績。入口目前只接受A～F，不能直接改舊命令編號；實作會改受追蹤共用入口，舊F訓練43份／診斷47份PASS均不能當新版已實測，不改歷史報告或放寬雜湊。預期成本可參考D／F約2.5小時級鐘錶等待，不作保證，程式／鐘錶時間仍並列。

比較各自最佳fitness權重、主看嚴格mAP，兼看Bart／Maggie／Marge等全部五類、原始矩陣與時間；AP操作點與固定矩陣不混算，單seed差距不當穩定勝負，不預填G最佳輪或optimizer次數。D001整體候選與F001高Precision／Maggie候選保持；六頁v10總表18筆／正式完成6筆不變，仍S4、test封存。沒有模型／GPU／optimizer／訓練、新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方尚未指定下一數值為歷史。

## F001 val120診斷已完成：確認信心取捨與案例交換｜2026-11-01（目前有效）

使用者完成F001最佳46輪EMA逐圖診斷，05:47:10～05:47:34、程式／鐘錶約24.15秒，MPS FP32／fallback0、120張／244框／12空、optimizer0。整體／五類指標最大差0、原矩陣逐格相同；47來源／15輸出雜湊與既有保護來源PASS，Codex NumPy獨立核對D／F共240張配對、488真值標註列，未import torch／模型或新增審圖。

Bart正確38→37：180救1框、944／872各失1框、617錯類→未匹配；後三者同類重疊候選信心未過0.25。801／180同SG_0180，兩張逐標註核對共22個Bart真值，F仍21/22未匹配（D22/22），不是獨立場景證據；歷史24分母不沿用。Marge固定矩陣31正確未變，1116救1／1253失1，不能把AP報表Recall下降直接當固定門檻多漏抓。

Maggie正確仍13：1705／1253兩個原正確流失、1889／1963兩個原漏抓救回；661新增Marge錯類，合格同類候選0。Lisa→Maggie仍2但由D的1963／1356換成F的884／142，前者分別轉正確／未匹配，後者原本也是其他錯類。F全部5錯類沒有conf>0.25且IoU>0.45同類post-NMS候選，不照搬E001合格框配對競爭的解釋。背景FP30→28，各圖片類別格增加18／減少20，不能硬配跨run預測。

保留D001整體候選與F001高Precision／Maggie候選，嚴格mAP64.83%／64.74%近乎持平，單seed不足以斷言穩定勝負。AP操作點與固定矩陣門檻分開，不因案例信心而直接搜門檻。完整報告reports/private/S4_2026-11-01_F001_val_diagnostic_review_v1/REPORT.md。

先討論下一項單一超參數提案：可評估D001 cls0.3與F001 cls0.45之間的分類權重，數值與方案尚待確認；保留D／F候選，不直接實作G001、加輪／續訓、改門檻或用test。

六頁v10總表18筆／正式完成6筆與原成績保持，診斷不新增訓練列。仍S4、test封存；不重跑本文件下方已完成的診斷命令，v1失敗／v2成功及正式val完整保留。沒有GPU重跑／權重更新、新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。下方待執行／未重現為歷史。

## F001新版診斷GPU已核對PASS，可執行完整val120｜2026-11-01（目前有效）

使用者完成runs/diagnostics/F001_val_device_2026-11-01_v2，05:39:20～05:39:34，程式／鐘錶約14.32秒。固定最佳46輪EMA、MPS／FP32／fallback0、2張64×64合成圖／1 Bart真值／1空例、正式圖片0、optimizer0。缺席四類保持null、有真值類別0為合法值；不將合成分數當辨識成績。v1失敗run保留，不覆寫或補PASS。

Codex唯讀核對47份當前／封存來源、11套件與Python、680組train／val來源、15份固定輸出雜湊、全部CSV逐值讀回、逐圖矩陣加總與固定最佳權重SHA通過，原受保護來源保持；未import torch／模型或重跑GPU。程式／設定未再改動，新指紋適用；64合成PASS不代表完整640必然成功。

F001診斷v2合成GPU已核對PASS；由使用者依docs/F001_VAL_DIAGNOSTIC.md最新完整命令執行一次val120，完成／失敗後Codex先驗重現，再純CPU比較D001既有輸出。不重跑合成或訓練、不用test。

預計新run：runs/diagnostics/F001_val_best46_2026-11-01_v1，目前未建立。完整須120唯一ID／244真值／12空、原最佳46輪矩陣逐格相同、整體與五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH並停止比較結論。optimizer0，不計新loss或改權重，不自動CPU／尺寸／batch退讓，禁止預建／覆寫／隱含續跑。

保留Bart／Marge同類與Maggie三類候選（合計165列）、全部244真值與背景。重現通過後才比較D→F轉移／候選／群組，不跨run硬配預測索引、不混算AP與固定矩陣Recall、不把候選當因果。六頁v10總表18筆／正式完成6筆與原成績保持，診斷不新增訓練列；仍S4、D／F候選保持、test封存。沒有新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整稽核reports/private/S4_2026-11-01_F001_val_device_review_v2/REPORT.md；以下v2待驗收／v1命令為歷史。

## F001合成空類指標已修正，請執行v2新驗收｜2026-11-01（目前有效）

v1合成推論後在Codex新增的指標檢查中失敗：未出現真值的Homer／Marge／Lisa／Maggie正確回傳null（未量測），程式卻直接math.isfinite(None)，導致TypeError。Bart1真值的四項0是合法有限值，合成辨識分數不當正式成績；Matplotlib字型快取與meshgrid警告不是本次中止原因。v1沒有PASS報告，不能當完整新版驗收完成。

只修src/diagnose_f001_val.py的指標檢查，新增check_validation_metrics：合成缺席類別必須保留None；有真值類別與完整val五類仍須有限值，NaN／Inf／缺值拒絕，不填0或跳過正式檢查。新增3項回歸測試包含本次真實失敗JSON，全部52項CPU測試PASS（F19／共用12／D與E歷史21），不載入YOLO／checkpoint或GPU。資料乾跑不import torch／建模型／run，47份新指紋／快照已保存，訓練43份及舊診斷來源保持。

使用者依docs/F001_VAL_DIAGNOSTIC.md最新v2命令重新執行合成GPU驗收，保留v1失敗run、不覆寫續跑。Codex核對新版47份指紋PASS後才提供完整val120命令。

新版run：runs/diagnostics/F001_val_device_2026-11-01_v2，目前未建立；2張64×64合成圖、正式圖片0、optimizer0，固定F001最佳46輪EMA與原SHA。v1的failed.json、console、原始逐圖輸出與47份快照完整保留並核對雜湊；不刪除、覆寫、竄改或補寫PASS。此次受追蹤入口已改，v1指紋不可沿用，v2尚未GPU實測。失敗不自動CPU／尺寸／batch退讓。

完整val120仍未執行，驗收協定不變：原最佳46輪矩陣逐格相同、整體／五類指標差≤1e-6。六頁v10總表18筆／正式完成6筆與成績保持，不將診斷失敗新增成訓練成績列。test封存、仍S4。未新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整修正稽核reports/private/S4_2026-11-01_F001_val_diagnostic_fix_v2/audit.json；以下v1命令只供歷史追溯，勿再執行。

## F001逐圖診斷已準備，待使用者新版GPU驗收｜2026-11-01（目前有效）

使用者已確認提案，新增src/diagnose_f001_val.py、configs/F001_VAL_DIAGNOSTIC.json、src/compare_d001_f001_val.py及16項CPU測試，沿用未改旁錄。固定F001最佳46輪EMA／SHA開頭30d3c38f、同val120／244框／12空、640／batch2／workers0及原AP／矩陣協定，optimizer0。43核心＋4診斷共47份已指紋／快照封存；原訓練入口、vendor、D／E舊入口、共用旁錄及舊成果保持。

49項CPU測試PASS（F新增16、共用假框12、D／E歷史保護21），未載入YOLO／checkpoint或GPU；資料乾跑獨立程序不import torch／建模型／run。核對680組資料、F001原結案、最佳權重與D001自身封存／59份來源，重用D001已完成逐圖輸出、不重跑。歷史43／45份PASS不能代替新47份診斷驗收，不改舊報告或放寬雜湊。

由使用者依docs/F001_VAL_DIAGNOSTIC.md第2步執行47份新版診斷合成GPU驗收；完成／失敗後Codex核對，通過後才提供一次val120命令。不重跑F001訓練或D／E診斷，不用test。

預計runs/diagnostics/F001_val_device_2026-11-01_v1：2張64×64合成圖（1 Bart真值／1空例）、正式圖片推論0、optimizer0，驗NMS／旁錄／矩陣／CSV與來源。合成不當辨識成績或640資源保證。兩個新run均未建立；不預建／覆寫／續跑，失敗保存，不自動CPU／尺寸／batch退讓。

完整val120預計另存F001_val_best46_2026-11-01_v1，先驗120唯一ID／244框／12空、原最佳46矩陣逐格相同、整體／五類指標差≤1e-6，不符保存REPRODUCTION_MISMATCH停止比較。focus候選165列（Bart66＋Marge39＋Maggie60）；兩組CPU比較330列、244真值轉移／600背景計數。最高IoU、最高信心、合格候選與實際矩陣匹配分開，不混算AP Recall或作因果判定；不預填案例ID或候選總數。

六頁v10總表18筆／正式完成6筆及原成績保持，診斷不新增訓練列。保留D001整體候選與F001高Precision／Maggie候選，仍S4、test封存，未決定G001或最終模型。沒有GPU／模型推論／optimizer／訓練、新增審圖、資料／標註／場景變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。完整準備報告reports/private/S4_2026-11-01_F001_val_diagnostic_preparation_v1/REPORT.md；下方待確認／未實作為歷史。

## F001最佳46輪診斷提案完成，待確認｜2026-11-01（目前有效）

使用者要求規劃下一步，已保存docs/F001_VAL_DIAGNOSTIC_PLAN.md。固定F001最佳46輪EMA／原SHA、同val120／244框／12空、640／batch2／workers0／MPS FP32／fallback0與原AP／矩陣協定，optimizer0。重用D001最佳56輪已完成逐圖輸出，按其自身封存來源稽核，不重跑D／E。

目標是全部244真值D→F轉移，優先Bart／Marge漏抓、Maggie20真值與Lisa／Marge候選競爭，保留其他三類與改善案例；另比120×5背景計數。AP報表各run共同F1操作點可能不同，固定矩陣不直接解釋AP Recall；最高信心／最高IoU／實際匹配分開，候選不當因果或AP配對，不預填sample_id。

使用者確認docs/F001_VAL_DIAGNOSTIC_PLAN.md後，Codex才實作F001最佳46輪val診斷與D→F CPU比較，先CPU乾跑／測試，再由使用者新版合成GPU驗收；Codex核對後才提供val120完整命令。不重跑訓練／D001、不用test。

擬新增F診斷入口／設定／CPU比較工具及測試，沿用共用旁錄，預期43核心＋4診斷來源＝47份，依實作後清單驗收。舊43／45份PASS不代表新版診斷已實測，不改舊報告或放寬雜湊。完整驗收要求120唯一ID／244框／12空、原最佳46矩陣逐格相同、整體／五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH並停止比較結論。

本輪只有提案／來源核對／交接，尚未實作入口／設定／run或執行GPU／推論／optimizer，沒有新訓練命令。六頁v10總表18筆／正式完成6筆及F001原成績保持，不新增診斷訓練列。D001整體候選、F001高Precision／Maggie候選保持，仍S4、未定最終模型；test封存。沒有新增審圖、資料／標註／切分變更、安裝、Docker／CVAT、Git提交上傳或YOLO_CVAT寫入。以下未規劃診斷為歷史。

## F001已完成分析：最佳46輪，保留D／F取捨｜2026-10-31（目前有效）

F001完整60輪／33600 batch／625次更新，使用者MPS FP32／fallback0實跑PASS；Codex核對43份程式／快照、11套件、680組train／val資料、同官方起始權重／anchors、全部逐輪／五類／矩陣及最佳／最後EMA雜湊與ZIP CRC。相對D001只改輸入cls0.3→0.45、有效0.01875→0.028125；box0.05／lr0.005／640／60輪保持，同官方權重重新開始，未續訓。Codex沒有載入torch／模型或執行GPU。

最佳46輪；嚴格mAP64.74%與D001的64.83%近乎持平（−0.08百分點）。Precision93.72%提高7.30點，Recall69.92%下降4.02點；Maggie AP50:95 53.00%提高6.89點，但Recall降至60%，Bart Recall53.78%亦下降。保留D001整體候選與F001高Precision／Maggie候選，未定最終模型。

最佳46輪P93.72%／R69.92%／mAP50 79.12%／mAP50:95 64.74%，最後60輪嚴格mAP61.99%另存。41～50輪至51～60輪train loss下降、三項平均val loss上升、嚴格mAP63.63%→63.02%，有後期過擬合跡象，不直接加輪。cls／total加權尺度改變，不跨組比loss大小當改善。程式151.36分鐘／鐘錶151.36分鐘，19:54:33～22:25:55，兩者並列。

最佳矩陣244真值：正確184／錯類5／未匹配55／背景FP28（D180／7／57／30）。Lisa→Maggie2、Maggie→Lisa0未變；AP與矩陣門檻不同，不混算Recall，尚無F逐圖候選，不推斷sample_id或原因。完整報告reports/private/S4_2026-10-31_F001_review_v1/REPORT.md及summary.json／audit.json。

總表六頁18筆，正式完成6筆、35角色／1222參數／330逐輪／36矩陣列。history與2026-10-31_v10保存，13,451來源格、公式與格式讀回及變更版面PASS；A～E成果保持。F001已完成，不重跑下方歷史訓練命令。

先討論F001最佳46輪val120逐圖診斷，對照既有D001結果，釐清Bart／Marge漏抓與Maggie配對；確認後才準備新版入口與驗收，不進test、不直接加輪。

仍S4、尚未定最終模型；F001診斷尚未提案確認／實作／GPU驗收／執行，訓練43份PASS不當新版診斷已實測。E001診斷是原45份歷史成果，既有D／E逐圖結果可供後續CPU比較，但不放寬舊入口版本保護。test120封存、不匯入labels/test、不調參選模。沒有新增審圖、資料／標註／身份／場景切分變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入，原權重／舊run保持。下方可開始／待執行為歷史狀態。

## F001新版GPU已核對PASS，可開始60輪｜2026-10-31（目前有效）

使用者完成runs/mps/device_check_2026-10-31_F001_v1，19:40:11～19:40:25，程式／鐘錶約14.85秒。MPS／FP32／fallback0、640正／負例合成更新各1次、有限梯度／參數改變、EMA更新2次、batch2／672 padding驗證、NMS／矩陣及FP32 checkpoint存讀PASS，正式圖片更新0。合成lr0.0001與分數不當正式lr0.005或F001成績。

Codex唯讀核對43份目前程式／封存快照、11套件／Python、680組資料、官方權重及F001有效cls0.028125／box0.05／obj0.7，合成評估協定與checkpoint ZIP CRC通過；未import torch、載入模型或重跑GPU。程式／設定未再改動，新驗收仍適用，原A～E成果保持。

現在由使用者依docs/F001_TRAINING_PLAN.md最新正式命令開始獨立60輪／640／輸入cls0.45，同官方權重重新開始、其餘沿用D001，不接D／E或合成權重續訓。runs/experiments/F001尚未建立；命令含內建caffeinate -i，不需再跑GPU或等文書，不預建／覆寫／隱含續跑，失敗保留run交Codex核對，不自動CPU／batch／尺寸退讓。

六頁總表18筆／30角色／1155參數／270逐輪／30矩陣列，正式完成仍5。新增GPU_CHECK_F001_001合成紀錄，F001正式列可開始、成績空白；history與2026-10-31_v9、11,883來源格讀回與變更版面驗收PASS，原紀錄按穩定實驗ID核對，角色／逐輪／矩陣三頁保持，合成分數不作正式成績。完整核對reports/private/S4_2026-10-31_F001_device_review_v1/REPORT.md。

完成／失敗後Codex分析最佳／最後EMA、五類／逐輪／原矩陣與程式／鐘錶時間；cls加權loss／total尺度不同，不跨組比大小當改善，不預填最佳輪、optimizer次數或成績。仍S4，保留D001整體候選與B001弱類參考，test不匯入／調參／選模。沒有新增審圖、資料／框／身份／場景切分變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入；原權重／舊run不改。下方待GPU為歷史。

## F001已準備，待使用者新版GPU驗收｜2026-10-31（目前有效）

使用者已確認輸入cls0.45，新增configs/F001.json、configs/hyp.F001.yaml與共用入口F001分流。相對D001只改cls0.3→0.45，預期effective cls0.028125；box0.05／obj0.7／lr0.005／60輪／640、train1／val2／workers0、原seed／anchors／增強／評估保持。同官方權重重新開始，不接D／E或合成權重續訓，不從E001 box0.075起跑，不重複縮放effective。分類加權loss／total尺度不同，不跨組直接比大小判好壞。

99項CPU測試PASS（訓練準備50、總表16、診斷／歷史保護33），資料乾跑不import torch／建模型／run。核對D001實際opt、輸入／effective hyp、39份封存及同680組資料；新版核心43份已快照保存。舊E001訓練41份／診斷45份及D001診斷43份PASS都是歷史scope，檔數相同不代表清單／雜湊相同，不沿用、竄改或放寬；E001原成績／完成狀態保持，舊診斷入口預期拒絕當前變更版本。

現在由使用者依docs/F001_TRAINING_PLAN.md第2步執行runs/mps/device_check_2026-10-31_F001_v1：640正／負例各1次合成更新、batch2／672 padding驗證、EMA／NMS／矩陣／FP32存讀。合成lr0.0001不是正式lr0.005，正式圖片更新0。Codex未執行GPU／真實模型推論／optimizer，該run及runs/experiments/F001均尚未建立。完成／失敗後Codex核對新報告，再提供正式60輪完整命令，無需再確認已核准方案。

六頁總表17筆／30角色／1127參數／270逐輪／30矩陣列，正式完成仍5筆，F001已準備待GPU且成績全空。history與2026-10-31_v8、11,717來源格讀回與變更版面驗收PASS，六頁所有既有格內容／格式與A～E紀錄保留。196份來源中190不變、6為核准入口／總表來源版本更新，原版已封存；vendor、原hyp／資料／權重／舊run保持。完整報告reports/private/S4_2026-10-31_F001_preparation_v1/REPORT.md。

不預建／覆寫／隱含續訓，失敗保留run，不自動CPU／batch／尺寸退讓。仍S4、保留D001整體候選與B001弱類參考，test不匯入／調參／選模。沒有新增審圖、人工框／身份／場景切分變更、安裝、建環境、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。下方F001待確認／未實作為歷史。

## F001分類權重提案完成，待確認｜2026-10-31（目前有效）

使用者同意先準備具體提案，已完成docs/F001_PROPOSAL.md。建議以D001為基準，唯一主動變更輸入cls0.3→0.45（1.5倍），依原五類／三層公式有效cls0.01875→0.028125。box維持D001的0.05、obj0.7、lr0.005、60輪／640、train1／val2／workers0、seed／anchors／增強／評估全保持，同官方權重重新開始，不接D／E續訓。

已核對D001實際opt、輸入／effective hyp與39份快照、當前E001訓練41份／診斷45份來源及最近E001逐圖輸出。E00111個Maggie錯類中8個有合格同類候選與IoU配對競爭，不能據此證明cls不足或調高一定有效；cls影響全部五類，不是Maggie單獨加權，不改cls_pw／focal或原評估。分類加權loss／total尺度改變，不直接跨組比大小判好壞。

數值尚待使用者確認，本輪只保存提案／交接，沒有F001設定、入口、run、GPU／訓練命令或總表新增列。確認後才實作、CPU乾跑、由使用者新版GPU驗收，Codex核對後才提供正式60輪指令；舊41／45份PASS不能當F001已驗收，不放寬雜湊或改舊報告。比較F001自己的最佳fitness輪對D001最佳56輪，兼看嚴格mAP、Maggie／Bart、混淆／誤報與成本，不預填結果。

六頁16筆／正式完成5筆及E001原成績保持，保留D001整體候選、B001弱類參考，仍S4、test封存。沒有GPU／模型推論／optimizer／訓練、新增審圖、標註／資料／身份／場景切分變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。提案稽核reports/private/S4_2026-10-31_F001_proposal_v1/audit.json；以下未指定下一數值／歷史狀態保留。

## E001 val120診斷已完成：配對競爭與低信心分開判讀｜2026-10-31（目前有效）

使用者完成E001最佳56輪EMA逐圖診斷，程式／鐘錶約22.35秒，MPS FP32／fallback0、120張／244真值／12空、optimizer0。原整體／五類指標最大差0，矩陣逐格相同；45份來源／13份輸出雜湊及125份保護來源PASS。Codex純CPU NumPy核對D／E共240張配對、488真值標註列，未import torch／模型、未新增審圖。

Maggie11錯類全部由D001原正確轉來，其中8例仍有conf>0.25且IoU>0.45的Maggie候選；原multi_label輸出與矩陣依IoU的一對一規則配給較高IoU的Lisa／Marge框，剩下8個Maggie框計入背景誤報，6例Maggie信心還高於錯類框。其餘1214／1208／640為同類候選信心未過門檻。這些是可核對的配對／信心線索，不改原矩陣或當AP配對，原E001嚴格mAP61.80%與Maggie AP50:95 38.73%仍成立。

Bart在180救回2個、1963新增1個漏抓、801兩個原漏抓轉Homer錯類；801／180仍18／24漏抓（75%），同場景組不當獨立樣本。背景FP30→47，Homer+2／Marge+8／Bart0／Lisa−2／Maggie+9；含前述8個剩餘Maggie候選，不能全當空背景冒出角色。完整244真值／600背景／120候選線索與11錯類表保存reports/private/S4_2026-10-31_E001_val_diagnostic_review_v1/REPORT.md。

結論維持D001整體候選、B001弱類參考、E001不取代。下一步先討論以D001 box0.05為基準的cls單一超參數提案；只是方向，未指定數值或證明原因／改善，不實作F001、改門檻、加輪／續訓或進test。仍S4。總表六頁16筆／正式完成5筆及原成績保持，診斷不新增訓練列；沒有資料／標註變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。以下待驗收／未執行為歷史。

## E001新版診斷GPU已核對PASS，可執行val120｜2026-10-31（目前有效）

使用者完成runs/diagnostics/E001_val_device_2026-10-31_v1，19:11:06～19:11:19，程式／鐘錶約13.25秒。固定E001最佳56輪EMA、MPS FP32／fallback0、2張64×64合成圖、正式圖片0、optimizer0，合成分數不當辨識成績。Codex唯讀核對45份目前／封存來源、13份輸出雜湊、2筆／1真值與原矩陣加總、指標、125份保護來源PASS；未載入torch或模型。

現在由使用者依docs/E001_VAL_DIAGNOSTIC.md最新完整命令執行一次640／batch2／workers0的val120診斷，結果另存runs/diagnostics/E001_val_best56_2026-10-31_v1，目前尚未建立。命令含內建caffeinate -i，不需再跑合成GPU驗收、安裝或等文書；禁止預建／覆寫／隱含續跑，MPS失敗保留，不自動CPU／batch／尺寸退讓。程式／設定未改，新45份驗收仍適用；64合成PASS不保證完整640一定成功。

完整須120唯一ID／244真值／12空，原E001第56輪矩陣逐格相同、整體與五類P／R／AP差≤1e-6；不符保存REPRODUCTION_MISMATCH。保留逐圖JSONL、真值／候選／Maggie錯類／Bart錯誤／背景CSV、指標與來源雜湊／日誌；不預填正式候選數或sample_id。成功後Codex先核對重現，再純CPU比較已完成D001輸出，不重跑D001。最高信心／最高IoU／實際匹配分開，候選線索不當AP配對或原因。

仍S4診斷，optimizer0、不訓練／更新權重、不用test；六頁16筆總表及E001結案成績保持。沒有新增審圖、資料／人工框／原權重／舊run／YOLO_CVAT變更、安裝、Docker／CVAT、Git提交或上傳。完整核對reports/private/S4_2026-10-31_E001_val_device_review_v1/REPORT.md；下方待新版GPU均為歷史。

## E001逐圖診斷已準備，待使用者新版GPU驗收｜2026-10-31（目前有效）

使用者已確認提案，新增src/diagnose_e001_val.py、configs/E001_VAL_DIAGNOSTIC.json、src/compare_d001_e001_val.py與CPU測試。固定E001最佳56輪EMA／SHA開頭34347908、同val120／244真值／640／batch2／workers0與原AP／矩陣門檻，optimizer0。操作依docs/E001_VAL_DIAGNOSTIC.md第2步，現在只由使用者執行新版診斷合成GPU驗收。

33項CPU測試PASS（E001新增12、共用假框12、歷史保護9），資料乾跑不import torch／建模型／run。41份訓練核心保持，加4份診斷共45份新指紋／封存快照；舊41份訓練及D00143份診斷PASS不能代替。重用D001已完成逐圖輸出，按自身來源稽核／封存快照核對59份原檔，不重跑、不要求舊指紋等於新E001。

新驗收預計runs/diagnostics/E001_val_device_2026-10-31_v1：2張64×64合成圖、正式圖片0、optimizer0。Codex核對新report／console與輸出後才提供一次完整val120命令，另存E001_val_best56_2026-10-31_v1；兩run目前都未建立，禁止預建／覆寫／續跑，失敗保留，不自動CPU／batch／尺寸退讓。合成沒有Maggie，相關CSV僅標頭正常，不當辨識成績。

完整val須120唯一ID／244真值／12空、原矩陣逐格相同、整體與五類指標差≤1e-6；不符保存REPRODUCTION_MISMATCH。新CSV保留實際匹配類別／信心、Maggie全部20真值／11錯類清單，以及Marge／Lisa／Maggie三類候選。最高信心／最高IoU／實際配對分開，不能混算AP Recall或當原因；來源／輸出雜湊保存。成功後Codex純CPU做244真值D→E轉移、600背景比較與雙方Maggie120列候選，不硬配跨run預測索引。

六頁16筆總表維持E001結案v7原成績，不新增診斷為訓練、預填結果或F001。125份保護來源不變，原訓練入口／vendor／旁錄／舊工具與原圖／框／權重／舊run／YOLO_CVAT不動。沒有GPU／真實模型推論／optimizer／訓練、新增審圖、安裝、Docker／CVAT、Git提交／上傳；test封存，仍S4。準備稽核reports/private/S4_2026-10-31_E001_val_diagnostic_preparation_v1/REPORT.md；以下待提案確認／未實作為歷史。

## E001最佳56輪逐圖診斷提案完成｜2026-10-31（目前有效）

使用者同意先準備診斷提案，已完成docs/E001_VAL_DIAGNOSTIC_PLAN.md，待確認後才實作入口／設定；本輪未啟動推論。固定E001 best第56輪EMA（SHA開頭34347908）、原val120／244真值／12空、640／batch2／workers0、MPS FP32／fallback0，原AP／NMS／矩陣門檻與座標保持，optimizer0。

只新增E001診斷，重用已完成D001最佳56輪逐圖輸出，不重跑或改舊入口。核對D001自身43份快照／59份來源，與E001目前41份核心同資料／vendor驗證程式，先驗圖片／標註雜湊再對應244真值。重點為Maggie11錯類（8→Lisa、3→Marge）、全部20真值三類候選與實際配對、47背景誤報及Bart24未匹配／3錯類；全五類轉移保留，不預填sample_id或原因。

實作後先CPU假框／資料乾跑，再由使用者新診斷GPU合成驗收（2張64×64、正式圖0、optimizer0）；Codex核對後才由使用者一次val120。預期41核心＋4診斷＝45份，依實作實際清單核對，不把歷史訓練41份／D001診斷43份PASS當新驗收，不要求舊D001指紋等於新E001。正式須原矩陣逐格重現、整體與五類指標差≤1e-6；不符保留REPRODUCTION_MISMATCH，不改門檻貼分。

本輪只有提案文件／交接，無新入口、設定、run、GPU／模型推論／optimizer／訓練或新增審圖。總表維持六頁16筆／正式完成5筆及E001原成績，不新增診斷為訓練或F001；原圖／人工框／原權重／舊run／YOLO_CVAT不動，test封存。提案稽核reports/private/S4_2026-10-31_E001_val_diagnostic_plan_v1/audit.json；以下E001訓練結案與歷史狀態保留。

## E001完成分析：保留D001整體候選｜2026-10-31（目前有效）

使用者完成E001 60輪／33,600訓練batch／625次更新，最佳56輪EMA：P87.56%／R68.25%／mAP50 76.93%／mAP50:95 61.80%。相對D001最佳56輪，P+1.14、R−5.69、mAP50−2.28、mAP50:95−3.03個百分點；也低於B001嚴格mAP63.32%。E001僅box0.05→0.075，其他輸入／effective hyp、資料、lr0.005、60輪／640、anchors與評估保持。結果不支持取代D001，不代表提高box永遠無效或更低值一定更好。

Bart AP50 62.61%→66.40%、AP50:95 56.14%→58.41%，但Recall57.58%→54.54%；Maggie AP50 68.54%→59.26%、AP50:95 46.11%→38.73%、Recall64.98%→50%。Homer／Marge／Lisa的AP50:95也下降。固定矩陣正確180→177、錯類7→15、未匹配57→52、背景誤報30→47；Maggie20真值僅3正確／11錯類／6未匹配，8判Lisa、3判Marge。Lisa↔Maggie合計2→8，不因Lisa→Maggie歸零就稱改善。AP操作點與矩陣不同，不混算Recall。

第56輪同時為fitness與兩項mAP最高；最後60輪mAP50 76.30%／mAP50:95 61.41%另存，不拿較高Recall換掉既定最佳。E001內末10輪mAP平均仍升，val box／obj平均微升、cls下降，訊號混合，不能保證加輪有利；box加權loss尺度已改，不能直接跨D／E比大小。

程式151.00分／鐘錶150.99分，16:00:46～18:31:46，與D001約差1分，不能將微差歸因box。41份來源／快照、11套件、680組資料／歸檔、60輪CSV／JSON／原始矩陣、best／last雜湊與ZIP CRC核對PASS，MPS／FP32／EMA存讀沿用使用者實測，Codex未載入torch或模型。完整分析reports/private/S4_2026-10-31_E001_review_v1/REPORT.md、summary.json、audit.json及analyze_e001.py。

六頁總表16筆／30角色／1068參數／270逐輪／30矩陣列，正式完成5筆；E001採最佳56輪。history與2026-10-31_v7、11,396來源格讀回／六頁版面驗收PASS，原A～D成績與參數保留。

下一步建議維持D001整體候選、B001弱類參考；先討論是否補E001最佳56輪val逐圖診斷，釐清Maggie新增錯類／誤報，再討論下一單一超參數。E001尚無完整逐圖候選，不能指出sample_id或直接套用D001案例原因；目前沒有E001診斷入口／新GPU命令或F001提案／run，不自動加輪、續訓或進test。仍S4，未結束調參。

本輪沒有新增資料圖片審圖／身份投票／標註稽核、模型推論／GPU／optimizer／訓練、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。原圖／人工框／官方權重／舊run保持，test封存。下方E001可開始／待驗收為歷史，不重跑舊命令。

## E001新版GPU已核對PASS，可開始60輪｜2026-10-31（目前有效）

使用者完成runs/mps/device_check_2026-10-31_E001_v1，15:50:49～15:51:05，程式／鐘錶約15.61秒。MPS／FP32／fallback0、640正／負例合成更新各1次，有限梯度／參數改變、EMA更新2次、batch2／672 padding驗證、NMS／矩陣與FP32 checkpoint存讀PASS；正式圖片更新0。合成分數不是E001成績，合成SGD lr0.0001不是正式lr0.005。

Codex唯讀核對41份目前程式／封存快照、11套件、Python3.13.7、官方權重、680組資料與E001有效hyp（box0.075／cls0.01875／obj0.7／lr0.005）、合成評估協定及checkpoint ZIP CRC，沒有載入torch／模型或重跑GPU。程式與設定未改，新驗收仍適用，原A～D設定／hyp與舊成果保持。

現在由使用者依docs/E001_TRAINING_PLAN.md最新段落（正式第3步）執行獨立60輪／640／box0.075，同官方權重重新開始，其餘沿用D001。結果runs/experiments/E001尚未建立；命令含內建caffeinate -i，無需安裝。不需再跑GPU驗收或等待文書，不預建／覆寫／隱含續訓，不自動CPU／batch／尺寸退讓；失敗保留run交Codex核對。

六頁總表16筆／25角色／1001參數／210逐輪／24矩陣列，正式完成仍4。新增GPU_CHECK_E001_001合成紀錄，E001正式列為可開始且成績全空；history與2026-10-31_v6、9,828來源格讀回及版面驗收PASS，按實驗ID核對原成績／格式與三頁歷史角色／逐輪／矩陣保持，合成分數未當正式成績。完整核對reports/private/S4_2026-10-31_E001_device_review_v1/REPORT.md。

完成／失敗後Codex分析E001最佳／最後EMA、五類／逐輪／原始矩陣、版本及程式／鐘錶時間；box加權loss尺度不同，不能直接跨實驗比大小當改善。不預填optimizer次數、最佳輪或分數，不保證提高。仍S4，test不匯入／調參／選模。沒有新增審圖、資料／人工框／原權重／舊run／YOLO_CVAT變更、安裝、建環境、Docker／CVAT、Git提交或上傳。下方待GPU驗收為歷史。

## E001已準備，待使用者新版GPU驗收｜2026-10-31（目前有效）

使用者已確認box0.075，新增configs/E001.json、configs/hyp.E001.yaml與共用入口E001分流。相對D001只有輸入box0.05→0.075，維持lr0.005／60輪／640／train batch1／val batch2／workers0、原seed／anchors／增強／評估；同官方權重重新開始，不接D001或合成權重續訓。預期effective box0.075／cls0.01875／obj0.7，沿用輸入hyp不重複縮放。加權loss尺度已改，不能直接跨組比大小當成改善。

64項CPU測試PASS（訓練準備41、總表14、歷史診斷保護9），資料乾跑不import torch／模型／建run。核對D001實際opt、輸入／effective hyp、39份原快照與同680組資料；新版核心41份已封存。舊39份訓練或43份診斷PASS僅代表歷史版本，入口改動後不能當當前實測，不竄改舊報告或放寬雜湊；已完成D001診斷／成績仍保留，不重跑舊命令。

現在由使用者依docs/E001_TRAINING_PLAN.md第2步執行runs/mps/device_check_2026-10-31_E001_v1：640正／負例合成更新各1次、val batch2／672 padding、EMA／NMS／矩陣／FP32存讀，合成SGD lr0.0001不是正式lr0.005，正式圖片更新0。Codex未執行GPU／模型推論／optimizer，新驗收run及runs/experiments/E001均尚未建立。完成／失敗後Codex核對，再提供正式60輪命令，無須重複確認已核准方案。

總表保留六頁，15筆／25角色／973參數／210逐輪／24矩陣列，正式完成仍4筆。E001已準備待GPU，成績空白；history與2026-10-31_v5版本保存，9,662來源格讀回、既有格內容／格式、版面與原A～D成績／矩陣核對PASS。完整準備報告reports/private/S4_2026-10-31_E001_preparation_v1/REPORT.md。

不預建／覆寫目錄或隱含續訓；失敗保留run，不自動CPU／batch／尺寸退讓。仍S4，test不匯入／調參／選模。沒有新增審圖、原圖／人工框／原權重／舊run／YOLO_CVAT變更，未安裝、建環境、Docker／CVAT、Git提交或上傳。下方E001未確認／未實作均為歷史。

## D001案例目視完成，E001 box提案待確認｜2026-10-31（目前有效）

使用者同意下一步，已用既有圖片與B／D逐圖紀錄核對10張val案例，沒有新推論或改標註。小照片、鏡像／遮擋、低信心與框位置偏差並存；640／1500候選IoU下降有定位線索，173／1889等低信心不一定由box解決，不能確認因果。目視報告reports/private/S4_2026-10-31_D001_cases_E001_proposal_v1/REPORT.md。

建議docs/E001_PROPOSAL.md：以D001為基準，只改輸入box0.05→0.075（1.5倍），lr0.005／60輪／640／batch1及val2／seed／增強／anchors全保持，同官方權重重新開始，不接D001續訓。預期有效box0.075／cls0.01875／obj0.7；需從輸入hyp複製，不能重用effective當輸入。加權loss尺度改變，不直接跨實驗比大小判好壞。

本輪只交付提案，box數值尚待使用者確認；沒有E001設定、入口、run或GPU／訓練命令。確認後才實作、CPU乾跑、使用者新版本訓練GPU驗收、Codex核對再給正式指令；不拿歷史D001訓練39份／診斷43份PASS代替。主要看mAP50:95及Maggie／Bart／混淆／誤報取捨，不保證改善。

本批／D001案例累計去重10／10張，Homer／Marge／Bart／Lisa／Maggie為7／5／7／6／7、任一10、至少兩類10、五類2、身份／同框待確認0／0。B與D案例聯集14張：9／8／11／8／8、任一14、至少兩類13、五類2、待確認0／0。所屬val既有累計120張：65／38／45／32／18、任一108、至少兩類49、五類6、待確認0／0。只是重看，不增加資料總數或重開人工身份；角色數不是框數。

仍S4，保留D001整體候選、B001弱類參考，test封存；六頁14筆總表與來源不變，E001未登錄／成績不預填。861份保護來源及原快照核對PASS，沒有GPU／optimizer／訓練、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。以下下一步／尚未目視為歷史紀錄。

## D001 val120診斷已完成核對｜2026-10-31（目前有效）

使用者完成D001最佳56輪EMA逐圖診斷，程式／鐘錶約23.19秒，MPS FP32／fallback0，120張／244真值／12空、optimizer0。完整重現原整體／五類成績（最大差0）與矩陣；43份來源快照／12份輸出雜湊及861份保護來源PASS。Codex僅CPU讀取既有B／D紀錄，NumPy獨立核對240張配對與488真值列；未載入torch、模型或新增審圖。

D001整體mAP50:95仍64.83%（B00163.32%），但矩陣正確183→180、未匹配54→57、背景誤報26→30。Bart原25個漏抓全未救回，173正確→未匹配、2326錯類→未匹配；801／180仍22個，占D001 Bart27漏抓約81.5%，新增2個在其他圖。Maggie3變正確／2變漏抓，正確12→13但AP50:95 50.13%→46.11%；候選IoU≥0.75真值14→12，信心／定位都有線索，不能當AP配對或因果。

完整分析reports/private/S4_2026-10-31_D001_val_diagnostic_review_v1/REPORT.md，含244真值轉移、600背景比較、Maggie20列B／D候選表、來源雜湊與audit。B001診斷未重跑、D001原run／權重不修改；AP與矩陣門檻維持、不混算Recall。六頁14筆訓練總表及原成績不變，診斷不當新訓練。

下一步先討論關鍵案例少量目視核對及下一項單一超參數提案，使用者確認後才實作新訓練；目前仍S4、保留D001整體候選與B001弱類參考，不進test／不建立E001／不更改資料或門檻。沒有安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。下方待驗收／未執行為歷史。

## D001新版診斷GPU已核對PASS，可執行val120｜2026-10-31（目前有效）

使用者完成runs/diagnostics/D001_val_device_2026-10-31_v1，15:25:17～15:25:31，約13.98秒。固定D001最佳56輪EMA、MPS／FP32／fallback0，2張64×64合成圖、正式圖片0、optimizer0；合成分數不是辨識成績。Codex未重跑模型，唯讀核對43份目前程式／封存快照、12份輸出雜湊、2筆紀錄／1真值、原驗證與逐圖矩陣加總、來源權重／資料及受保護861份雜湊PASS。

現在由使用者執行docs/D001_VAL_DIAGNOSTIC.md第3步，以同一best EMA執行一次640／batch2／workers0的val120逐圖診斷，結果另存runs/diagnostics/D001_val_best56_2026-10-31_v1。命令含內建caffeinate -i，無需安裝。禁止預建／覆寫／隱含續跑；MPS失敗保留run，不自動改CPU或門檻。程式與設定未修改，新驗收仍適用；完整val尚未執行或驗收。

驗收須120唯一ID／244真值（85／39／66／34／20）、逐圖矩陣等於D001第56輪原計數，整體／五類P／R／AP差≤1e-6；不符保存REPRODUCTION_MISMATCH。預期輸出逐圖JSONL、真值／候選／Bart錯誤／全部Maggie／背景誤報CSV、指標、來源指紋及日誌，不預填候選數或新診斷結果。完成後Codex核對再以CPU比較已完成B001紀錄，定位Bart與Maggie案例；不重新推論B001、不把候選線索當AP配對或原因。

仍S4診斷，optimizer0、不訓練／改權重、不用test；六頁14筆訓練總表及來源不變。沒有新增審圖、資料／標註變更、安裝、Docker／CVAT、Git提交／上傳或YOLO_CVAT寫入。完整核對reports/private/S4_2026-10-31_D001_val_device_review_v1/REPORT.md；下方待GPU驗收均為歷史。

## D001逐圖診斷已準備，待使用者新版GPU驗收｜2026-10-31（目前有效）

使用者已確認規劃，新增src/diagnose_d001_val.py、configs/D001_VAL_DIAGNOSTIC.json、src/compare_b001_d001_val.py與CPU測試。固定D001最佳56輪EMA／同val120／244真值／640／batch2／workers0，原AP與矩陣門檻不變，optimizer0。操作依docs/D001_VAL_DIAGNOSTIC.md，先執行第2步新版GPU合成驗收，不重跑訓練。

21項CPU測試（新增9項＋共用12項）及實際資料乾跑PASS；乾跑不import torch、不建模型／run。核心39份保持，連同診斷4份共43份納入新指紋與封存快照。B001已完成診斷依自身稽核／舊快照核對後重用，不重跑、不要求歷史指紋等於新版；訓練入口、vendor與共用旁錄程式不修改。

現在由使用者執行新合成驗收至runs/diagnostics/D001_val_device_2026-10-31_v1：2張64×64合成圖、正式圖片0、optimizer0。新43份尚未GPU實測，歷史39份訓練PASS不能取代。Codex核對新report／日誌後才提供一次完整val120指令，預計另存D001_val_best56_2026-10-31_v1；不得預建、覆寫或隱含續跑。失敗保留run，不自動改CPU。

完整診斷須重現第56輪原矩陣及整體／五類指標（誤差≤1e-6），不符保存REPRODUCTION_MISMATCH。保存逐圖JSONL、全真值／候選／Bart錯誤／全部Maggie真值／誤報CSV與輸出雜湊。成功後Codex用純CPU工具比較244真值轉移、Bart漏抓及Maggie候選，候選線索不當AP配對或原因；AP與矩陣Recall不混算。

六頁14筆訓練總表與原成績保持，不新增診斷為訓練實驗。沒有GPU／模型推論／optimizer／訓練、新增審圖、標註／資料變更、安裝、Docker／CVAT、Git提交或上傳；原圖／人工框／官方權重／舊run／YOLO_CVAT不動，test封存。準備稽核reports/private/S4_2026-10-31_D001_val_diagnostic_preparation_v1/REPORT.md。以下待確認／未實作為歷史紀錄。

## D001最佳56輪逐圖診斷規劃完成｜2026-10-31（目前有效）

使用者同意進行規劃，已完成docs/D001_VAL_DIAGNOSTIC_PLAN.md，待確認後才實作入口／設定，不啟動推論。固定D001 best第56輪EMA（SHA開頭76e3eb8f）、同val120／244真值／12空、640／batch2／workers0、MPS FP32／fallback0，原AP／NMS／矩陣門檻保持，optimizer0。

只新增D001診斷，重用已完成B001最佳58輪逐圖紀錄，不重跑B001或改舊入口。先驗標註雜湊，再以sample_id＋label_row＋class_id對應244真值，保留完整B→D正確／錯類／未匹配轉移及五類誤報。Bart27未匹配＋1錯類、Maggie全部20真值列為重點；801／180按既定場景組描述，不能預判新增漏抓都在兩圖。候選重疊／信心僅為AP退步線索，不當逐框AP／因果。

實作後先CPU資料乾跑／假框與轉移測試，再由使用者新診斷GPU合成驗收（2張64×64、正式圖0、optimizer0）；Codex核對後才由使用者執行一次val120至建議D001_val_best56_2026-10-31_v1。39份核心訓練PASS不能取代新診斷指紋，未實作即不能稱新入口已驗收；B001舊成果依自身封存來源驗證，不要求舊指紋等於新D001。

正式診斷須120唯一ID／244真值、逐圖加總矩陣等於原驗證與D001第56輪逐格計數，整體及五類P／R／AP差≤1e-6；不符保存REPRODUCTION_MISMATCH，不改門檻貼分。不計新loss或修改原座標還原，不寫回框／身份／切分。完成後Codex先核對重現再CPU比較，再討論下一項超參數；仍S4、test封存。

本輪只有規劃文件／交接更新，沒有新入口、設定、run、GPU／推論／optimizer／訓練或新增審圖。六頁總表維持D001結案版，不新增診斷為訓練實驗或覆寫成績；原圖／人工框／原權重／舊run／YOLO_CVAT不動，未安裝、Docker／CVAT、Git提交／上傳。規劃稽核reports/private/S4_2026-10-31_D001_val_diagnostic_plan_v1/audit.json。以下D001結案與歷史狀態保留。

## D001完成與B001比較｜2026-10-31（目前有效）

使用者完成D001 60輪／33,600個MPS batch／625次更新，最佳第56輪EMA：P86.42%／R73.94%／mAP50 79.20%／mAP50:95 64.83%。相對B001最佳58輪嚴格mAP提高1.51個百分點，為目前A001／B001／C001／D001最高；mAP50約持平，Precision下降1.44、Recall提高1.13個百分點，不是全面提升。最後第60輪mAP50 77.15%／mAP50:95 62.56%，另存不混用。

Homer／Marge／Bart／Lisa的AP50:95提高；Bart Recall仍57.58%，Maggie AP50 71.00%→68.54%、AP50:95 50.13%→46.11%、Recall65.00%→64.98%。固定conf0.25／IoU0.45矩陣正確183→180、未匹配54→57、誤報26→30、錯類7→7；Bart39／25／2→38／27／1，Lisa↔Maggie由3減至2。矩陣與AP操作點／匹配IoU不同，不能混算Recall或把AP提高當所有漏抓改善。

D001程式149.99分、鐘錶149.99分（06:31:47～09:01:46）；B001為176.02／250.50分。這次等待較短，但B001時間差原因未知，不能歸因於降低學習率，也不保證未來耗時。39份程式／設定與快照、11套件、680組資料／歸檔、60輪CSV／JSON與原始矩陣、best／last雜湊及CRC核對PASS。輸入及effective hyp與B001僅lr0不同，loss權重／anchors保持；第4～60輪儲存的三組LR等於B001一半，暖身起點不變。Codex未重跑模型，MPS存讀沿用使用者實測PASS。

總表六頁14筆／25角色／914參數／210逐輪／24矩陣列，正式完成4筆；D001採最佳56輪，history與2026-10-31_v4、9,341來源格讀回／版面驗收PASS，原A001／B001／C001結果保留。完整分析reports/private/S4_2026-10-31_D001_review_v1/REPORT.md、summary.json、audit.json、analyze_d001.py。

下一步建議D001作整體候選、B001保留弱類參考；先討論D001最佳56輪的同val120逐圖診斷，使用者確認後才準備入口／版本驗收與命令。D001目前沒有完整逐圖候選，無法定位27個Bart未匹配真值的sample_id；不直接重用B001診斷證據、自動推論、加輪、建立E001或使用test。仍S4，沒有固定最終模型／結束調參。test正式labels匯入與最終評估另確認；完整800張圖片明細仍待辦。

本輪沒有新增審圖、GPU／模型推論／optimizer／正式訓練，未改原圖／人工框／官方權重／舊run／YOLO_CVAT，未安裝、建環境、Docker／CVAT、上傳或Git提交。下方D001可開始／尚未執行為歷史狀態，勿重複啟動舊命令。

## D001新版GPU已核對PASS，可開始60輪｜2026-10-31（目前有效）

使用者完成runs/mps/device_check_2026-10-31_D001_v1，06:18:53～06:19:08，程式與鐘錶約15.32秒。MPS／FP32／fallback0，640正／負例各1次合成更新、有限梯度／參數改變、EMA更新2次、batch2／672 padding驗證、NMS／矩陣及checkpoint存讀PASS，正式圖片0。合成分數不是D001成績，合成optimizer小學習率0.0001不是正式lr0.005。

Codex唯讀核對39份目前程式／設定與快照、11套件、Python、官方權重、680組資料與D001有效hyp（lr0.005／obj0.7／cls0.01875）、合成矩陣及checkpoint ZIP CRC。未重跑模型或GPU；程式與設定未改，所以新報告仍適用。歷史A001／B001／C001與原hyp保持。

現在由使用者依docs/D001_TRAINING_PLAN.md第3步執行獨立60輪／640／lr0=0.005，同官方權重重新開始，結果runs/experiments/D001尚未建立。正式命令附內建caffeinate，無需安裝；不需等待文書或重跑GPU驗收。禁止覆寫、預建目錄、隱含續訓、自動改CPU／batch／尺寸；失敗留run交Codex分析。

總表六頁14筆／20角色／847參數／150逐輪／18矩陣列，正式完成仍3。D001可開始、成績空白；history／2026-10-31_v3與7,773來源格讀回／版面核對PASS，原正式成績及矩陣保留。完整核對reports/private/S4_2026-10-31_D001_device_review_v1/REPORT.md與audit.json。

完成／失敗後Codex分析D001最佳／最後EMA、逐輪／五類／矩陣、版本及兩種時間，不預填成績或保證提升。仍S4，test不匯入／調參／選模。沒有新增審圖、GPU／推論／optimizer或正式訓練，未改原圖／人工框／權重／舊run／YOLO_CVAT，未安裝、建環境、CVAT／Docker、上傳或Git提交。下方待GPU驗收為歷史狀態。

## D001已準備，待使用者新版GPU驗收｜2026-10-31（目前有效）

使用者已同意lr0=0.005。已新增configs/D001.json、configs/hyp.D001.yaml與D001入口分流，維持640／60輪、同官方權重重新開始，其餘輸入沿用B001；原hyp、A001／B001／C001設定、vendor與舊run未改。獨立hyp僅lr0不同，有效obj0.7／cls0.01875／box0.05預期維持，不重複縮放。原lrf與暖身維持，不能說每個組別／batch的LR都精確減半。

51項相關CPU測試與資料乾跑PASS；乾跑不import torch／不建模型，train560／890框／60空、val120／244框／12空與B001相同。核對B001實際opt、輸入／effective hyp、anchors及36份舊快照。新增D001設定與hyp後共39份核心程式／設定追蹤，準備快照與雜湊已保存。舊C001 37份PASS遭拒是正確版本保護，不修改舊報告或放寬檢查。

現在由使用者執行docs/D001_TRAINING_PLAN.md第2步，至runs/mps/device_check_2026-10-31_D001_v1：640 batch1合成正／負例各1次更新、batch2／672 padding驗證、EMA／NMS／矩陣與FP32存讀，合成SGD lr0.0001不等於正式lr0.005，正式圖片0。Codex未執行GPU／模型推論／optimizer，該驗收run及runs/experiments/D001均未建立。完成或失敗後Codex核對，再提供正式60輪命令，不需再確認已核准的方案。

總表保留六頁，13筆／20角色／819參數／150逐輪／18矩陣列，正式完成仍3；D001已準備待GPU驗收，成績全空。history與2026-10-31_v2、7,607來源格讀回／版面核對PASS，原A001／B001／C001成績保留。總表工具同時支援未來D001正式比較與獨立GPU編號／最佳輪矩陣，未預填結果。

下一步只執行新版GPU驗收，MPS不可用、NaN或不足就停止保存，不覆寫、不刪失敗run、不自動改CPU／batch／尺寸或續訓。當前新版尚未GPU實測，原C001訓練／診斷報告仍為原版本歷史成果。仍S4，test不匯入／不調參，完整800張圖片明細仍待辦。

本輪沒有新增審圖、修改原圖／人工框／官方權重／舊run／YOLO_CVAT，未安裝、建環境、操作Docker／CVAT、上傳或Git提交。稽核reports/private/S4_2026-10-31_D001_preparation_v1/REPORT.md、audit.json與delivery_audit.json。下方提案待確認為歷史狀態，以本節與新操作文件優先。

## D001學習率提案待確認｜2026-10-31（目前有效）

已整理docs/D001_PROPOSAL.md：以B001為參考，建議640／60輪、官方權重重新開始，唯一主動超參數變更lr0=0.01→0.005；lrf0.1與warmup_bias_lr0.1維持。0.005是新建議值，尚待使用者確認，沒有建立D001設定、hyp副本或run。這是原暖身與相對cosine規則下的較低lr0方案，不是所有組別／batch學習率都精確減半，也不保證改善。

確認後才實作入口／獨立hyp、CPU測試與資料乾跑，再由使用者新版GPU驗收，Codex核對後才提供正式60輪命令。現有A001／B001／C001入口與37份核心版本未改，歷史PASS不能預先宣稱D001已測。總表保持C001結案版，D001尚未登錄或預填成績；不重跑舊實驗、不改資料或使用test。仍在S4，沒有新增審圖、GPU／推論／optimizer更新、安裝或Git提交／上傳。以下C001結案內容保留為依據。

## C001完成與B001比較｜2026-10-31（目前有效）

C001由使用者完成60輪／33,600個MPS batch／625次更新，最佳第58輪EMA；Precision91.58%／Recall70.93%／mAP50 77.32%／mAP50:95 61.06%。相較B001最佳58輪，嚴格mAP下降2.26個百分點，Bart Recall57.58%→56.06%、Maggie AP50 71.00%→60.65%／Recall65%→60%；Marge與Lisa的AP50／Recall有改善，不是全面退步或全面提升。

固定矩陣門檻下誤報26→17、正確匹配183→176、未匹配FN54→62、錯類7→6；Bart39正確／25未匹配／2錯類→36／28／2。Lisa↔Maggie仍2＋1＝3個；AP操作點Recall與conf0.25矩陣不能混算。C001沒有全val逐圖候選，不能判定新增漏抓是否仍在801／180，不重跑推論或改門檻補證據。

程式294.77分、鐘錶294.77分（10/30 23:07:20～10/31 04:02:06）；B001為176.02／250.50分，實際等待多44.27分。driver取樣最高7.33 GB對3.97 GB，不是全程精確峰值或整機RAM。C001的train／val960完整方案包含實際obj0.7→1.575連動，不能把差異單獨歸因於解析度；B001時間差原因仍未知。

Codex未重跑模型，只讀核對37份程式／設定與快照、11套件、680組資料與歸檔、60輪CSV／JSON與244真值矩陣、best／last雜湊及ZIP CRC；MPS模型讀回沿用使用者run實測PASS。原曲線與最佳矩陣圖已讀取，最佳58與最後60輪分開。原設定／vendor／hyp輸入／anchors未改。

總表六頁更新為12筆／20角色／760參數／150逐輪／18矩陣列，正式完成3筆。C001成績採最佳58輪；history與2026-10-31_v1保留，7,286來源格讀回、公式與版面核對PASS，舊A001／B001成績與原始run保留。完整分析reports/private/S4_2026-10-31_C001_review_v1/REPORT.md、summary.json、audit.json與analyze_c001.py。

下一步保留B001／640為目前較佳比較基準，先討論在640、60輪上的單一超參數提案（例如學習率），等使用者確認再實作；不直接延長960、不啟動D001、不把test拿來選模型。仍S4，不代表結束調參。test正式labels匯入與最終評估另確認，完整800張圖片明細仍待辦。

本輪沒有新增審圖、GPU推論／訓練／optimizer更新，未改原圖／人工框／官方權重／舊run／YOLO_CVAT，未安裝、建環境、操作Docker／CVAT、上傳或Git提交。下方「C001可開始／尚未執行」為歷史狀態，勿重複啟動命令。

## C001新版960 GPU驗收通過，可開始60輪｜2026-10-30（目前有效）

使用者完成runs/mps/device_check_2026-10-30_C001_v1，23:01:00～23:01:18，程式及鐘錶皆約17.48秒。MPS／FP32／fallback0，960 batch1正／負例各1次合成更新，有限loss／梯度、參數改變、EMA更新2次、batch2／992 padding驗證、原生NMS、矩陣及checkpoint存讀PASS，正式圖片更新0。合成mAP0不當C001成績。

Codex唯讀核對37份目前程式／設定與run快照、11套件、Python、官方權重、680組資料、有效hyp（obj1.575／cls0.01875）、合成矩陣與checkpoint ZIP CRC，未重跑模型或GPU。新報告可用於目前版本，訓練入口／C001設定未再改；不需重跑驗收。系統字型掃描警告沒有造成流程失敗，正式曲線輸出待訓練完成再核對。

現在可由使用者依docs/C001_TRAINING_PLAN.md第3步執行正式60輪／960，同官方權重重新開始、獨立runs/experiments/C001；該正式run在交付時尚未建立。指令含macOS內建caffeinate，無需安裝，僅使用者啟動。禁止覆寫、隱含續訓或自動改CPU／batch／尺寸；失敗保留run交Codex分析。完成標準60輪／33,600批、best／last EMA與逐輪／五類／矩陣／版本／兩種時間完整，分數不保證提升。

六頁總表12筆紀錄／15角色／693參數／90逐輪／12矩陣列，正式完成仍2；新增C001合成驗收，正式C001可開始、成績全空。history與v7保留，5,718來源格讀回、公式及版面核對PASS，舊角色／逐輪／矩陣不變。完整核對reports/private/S4_2026-10-30_C001_device_review_v1/REPORT.md及audit.json。

本輪沒有新增審圖、GPU運算、optimizer更新或訓練，沒有改原圖／人工框／原權重／舊run／YOLO_CVAT；未安裝、操作CVAT／Docker、上傳或Git提交。仍S4，test封存、不匯入／不調參；後續依val決定調參，不直接最終評估。以下待GPU驗收為歷史狀態，以本節優先。

## C001入口已準備，待使用者960 GPU驗收｜2026-10-30（目前有效）

使用者以「OK」確認C001提案，已完成獨立configs/C001.json及src/run_mps_pilot.py的C001分流。固定train／val 960、60輪，同官方原權重重新開始；A001仍30輪／640，B001仍60輪／640。其餘輸入hyp、batch、seed、資料、原anchors與EMA評估保持原方案，obj依原公式預期1.575、cls0.01875。未更動vendor、座標還原、loss／AP演算法或歷史run。

41項相關CPU測試與資料乾跑通過。乾跑不import torch、不建模型、不建立run；核對B001實際opt、輸入／effective hyp、anchors與36份舊程式快照，資料train560／890框／60空與val120／244框／12空相同。新版37份核心程式／設定有雜湊及準備快照；舊v5正確遭拒，歷史PASS不能當960已實測。原B001診斷已完成的報告仍有效為歷史成果，新版共用入口變更後不能宣稱當前程式已GPU實測。

現在由使用者依docs/C001_TRAINING_PLAN.md第2步執行新版GPU驗收至runs/mps/device_check_2026-10-30_C001_v1。驗收含960 batch1合成正負例各一次更新、EMA、batch2／992 padding形狀驗證、原生NMS、矩陣、FP32 checkpoint存讀與資源取樣，正式圖片模型運算0。未由Codex執行GPU、optimizer或推論，也尚未建立該run。C001不使用舊3輪smoke入口。

完成或失敗後交Codex核對，再提供正式60輪命令；現階段不啟動正式訓練，runs/experiments/C001尚未建立。不可覆寫／隱含續跑、改舊報告或放寬雜湊；MPS不可用、NaN或記憶體不足即停止保留，不自動改CPU、batch或尺寸。仍在S4，test不匯入／不調參，C001後仍可依val討論其他超參數。

固定總表更新為11筆／六頁／15角色／665參數／90逐輪／12矩陣列，正式完成2筆；C001已準備待GPU驗收，成績全空。665是改以獨立正式設定為來源後的參數列數，提案期額外說明仍保留於提案及備註，不代表刪除訓練設定。history及v6新版本、5,552來源格讀回與版面核對通過，舊角色／逐輪／矩陣內容相同。

本輪沒有新增審圖、改原圖／人工框／原權重／舊run／YOLO_CVAT，未安裝、建環境、操作Docker／CVAT、上傳或提交Git。準備稽核reports/private/S4_2026-10-30_C001_preparation_v1/REPORT.md、audit.json與delivery_audit.json。以下「提案待確認」等為歷史狀態，以本節與新操作文件優先。

## C001尺寸比較提案待確認｜2026-10-30（目前有效）

仍在S4訓練比較，不進入最終評估。使用者選擇優先討論640→960；C001提案已完成於docs/C001_PROPOSAL.md，尚待確認，沒有建立configs/C001.json或runs/experiments/C001，也沒有可執行C001入口或GPU操作。

方案為train／val皆960、60輪，同官方原權重重新開始，其餘輸入hyp、batch、資料、seed、原anchors、EMA與評估門檻沿用B001。既有公式會使實際obj由0.7自動縮放至1.575，cls仍0.01875；因此比較完整960方案，不能把差異完全歸因於尺寸。801／180原圖512×512，放大不增加原始細節或補回遮擋，不保證改善。

總表六頁新增C001待確認提案，11筆紀錄／15角色／670參數／90逐輪／12矩陣列，正式完成仍2筆，C001成績全空。保留history與v5新版本；5,577格來源讀回、摘要公式與版面核對通過。僅總表工具補提案說明欄位與測試（8項CPU測試通過），訓練／診斷程式、原設定與歷史GPU報告未改。提案期框幾何參考未載入模型，不是960 GPU驗收。

下一步依使用者要求先確認提案，再實作獨立入口與設定、CPU測試／資料乾跑，由使用者執行新版960 GPU驗收，Codex核對通過後才提供正式60輪命令。歷史640 PASS不能當960已實測；test保持封存。C001完成後仍可依val討論學習率、loss或增強等後續實驗，沒有決定直接結束調參。

本輪沒有新增審圖、模型推論、optimizer更新、訓練、安裝、CVAT／Docker操作或Git提交／上傳；原圖、框、原權重、舊run與YOLO_CVAT維持不動。稽核reports/private/S4_2026-10-30_C001_proposal_v1/。以下內容為歷史狀態，以上述為準。

## B001最佳58輪val120診斷完成與判讀｜2026-10-30（目前有效）

使用者完成val120診斷，21.96秒，MPS FP32／fallback0、optimizer0。120圖／244真值／2733個NMS後候選核對通過；成績與B001最佳58輪逐值相同，矩陣差異全0。Codex唯讀核對39份程式／設定與快照、680組資料，並以NumPy獨立重建120圖匹配與244個來源真值列，沒有重跑模型。

新發現：Bart66真值中39正確、25未匹配、2錯類；25個未匹配中22個（88%）集中801／180兩張，同屬既定SG_0180／LG_0180且都在val。兩圖多實例、小尺寸與遮擋並存，不是22張獨立漏抓圖片；其餘漏抓2299／1368／1374，錯類617／2326皆判成Lisa。17個未匹配沒有IoU>0.45的Bart候選，8個只有低信心候選（最高約0.16%～5.75%），不能只靠調低顯示門檻解釋或改善。

固定矩陣下Lisa正確23→28、未匹配4→3，與AP程序操作點Recall下降不矛盾；P／R取平均F1最高操作點，不等於conf0.25。Homer／Marge在固定門檻下有取捨。沒有A001逐圖預測，不能直接判定每個錯誤的前後轉移。

本批／本診斷累計目視去重7／7張，Homer／Marge／Bart／Lisa／Maggie圖片數5／4／7／3／2，任一7、至少兩類6、五類1，身份／同框待確認0／0；角色統計沿用已確認身份與人工框。val既有去重累計仍120，65／38／45／32／18，任一108、至少兩類49、五類6，待確認0／0，重看不加總。其餘113張只核對數值，未宣稱全val目視重驗。

完整REPORT.md、summary.json、audit.json、bart_cases.csv與分析程式位於reports/private/S4_2026-10-30_val_diagnostic_review_v1/。另記錄既有原尺寸座標還原取整比例的小差異（最大約3.109像素），按原流程重建來源列後殘差<0.000137；不改座標／評估程式或重算正式分數。

下一步先討論針對小尺寸／遮擋／局部外觀的單一變更C001提案，或決定固定B001候選；尚未決定C001參數、實作或啟動，不直接再加輪數。原診斷與訓練run、權重、人工框、切分、原圖、六頁總表與YOLO_CVAT不變；診斷不新增訓練成績。test未使用，正式labels/test匯入與最終評估另確認，800張圖片明細仍待辦。此輪未安裝、操作CVAT／Docker、上傳或Git提交；下方待診斷為歷史。

## 逐圖診斷GPU驗收已核對PASS，可執行val120｜2026-10-30（目前有效）

使用者完成B001_val_device_2026-10-30_v1，14.03秒、MPS FP32／fallback0、2張64×64合成圖片、1個真值，optimizer0／正式圖片0。Codex唯讀核對39份程式／設定與快照、診斷指紋、680組資料、權重與逐圖JSONL／CSV／矩陣一致。合成mAP0不是B001成績；完整val120重現尚未執行。

下一步由使用者執行docs/B001_VAL_DIAGNOSTIC.md第3步，輸出runs/diagnostics/B001_val_best58_2026-10-30_v1；不需重跑合成驗收，不需等待文書更新。完成／失敗後Codex核對重現、Bart漏抓與其他類別退步。新舊程式與設定未改，總表仍B001結案版；test／C001不使用。驗收報告reports/private/S4_2026-10-30_val_diagnostic_device_review_v1/REPORT.md及audit.json。下方新GPU待驗收為歷史。

## B001逐圖診斷入口已準備，待使用者新GPU驗收｜2026-10-30（目前有效）

已依使用者同意準備src/diagnose_b001_val.py、src/val_diagnostic_records.py及configs/B001_VAL_DIAGNOSTIC.json。固定B001最佳58輪best EMA、同val120／244真值、640／batch2／workers0、rect／pad0.5、MPS FP32／fallback0；AP候選conf0.001／NMS IoU0.6，矩陣conf0.25／IoU0.45。沒有訓練、optimizer或test。

新入口在原驗證NMS輸出旁錄逐圖真值／預測、匹配索引、原始矩陣及候選線索，另存Bart錯誤CSV。原訓練入口、vendor、A001／B001設定及六頁總表未改。旁錄不改原輸出，函式在成功或失敗後還原；cache與紀錄只寫新的runs/diagnostics，禁止覆寫、續跑或符號連結寫入。

12項CPU假框／假輸出測試與實際資料乾跑通過；乾跑未import torch。36份原核心＋3份新診斷程式／設定納入指紋。歷史v5仍只涵蓋原核心，新入口尚未GPU實測，不能沿用v5當新診斷PASS。下一步由使用者依docs/B001_VAL_DIAGNOSTIC.md執行新device-check（2張64×64合成推論、optimizer0、正式圖片0），至runs/diagnostics/B001_val_device_2026-10-30_v1；Codex核對後才由使用者執行val120至B001_val_best58_2026-10-30_v1。

正式診斷須120張／244真值、旁錄加總矩陣與原驗證一致，再逐格重現第58輪矩陣且五類／整體P／R／AP差≤1e-6。若不同保存REPRODUCTION_MISMATCH，不調門檻掩蓋。不計新loss、不預填結果，候選線索不當人工原因。新GPU與完整val均未由Codex執行，兩個run未由Codex建立。

準備稽核reports/private/S4_2026-10-30_val_diagnostic_preparation_v1/REPORT.md／audit.json／delivery_audit.json，最新入口LATEST_VAL_DIAGNOSTICS.json。B001仍已結案，總表10筆紀錄／15角色／606參數／90逐輪／12矩陣保持不變；診斷不是C001。沒有新增審圖、改原圖／框／原權重／舊run／YOLO_CVAT，未安裝、操作CVAT／Docker、上傳或提交Git。以下「診斷入口尚未實作」為歷史，以本節優先。

## B001完成結案與Bart既有證據分析｜2026-10-30（目前有效）

B001完整完成60輪，33,600個MPS訓練batch／625次更新，最佳第58輪EMA。P87.86%／R72.81%／mAP50 79.29%／mAP50:95 63.32%，較A001最佳30輪嚴格mAP增加6.70個百分點。Maggie改善、Lisa↔Maggie錯類由14降至3；Bart Recall仍57.58%，其他三類Recall下降，不能宣稱全面改善。第60輪為77.80%／62.62%，不拿最後輪代替最佳輪。

36份程式／快照、11套件、680組資料與歸檔、60輪CSV／JSON／244真值矩陣、best／last雜湊與CRC核對通過，輸入hyp、effective hyp及anchors與A001一致。權重MPS讀回沿用使用者執行時PASS，Codex沒有重跑模型。B001程式176.02分／鐘錶250.50分（16:32:55～20:43:25），兩種時間差距原因未確認，不宣稱防休眠已排除或60輪更省時。

固定總表reports/private/training/訓練實驗總表.xlsx更新六頁，10筆紀錄／15筆角色成績／606筆參數／90筆逐輪／12列矩陣，正式完成數2；5,231個來源儲存格讀回、公式與版面驗收通過。舊版保留history，新版本2026-10-30_v4。總表矩陣取A001第30輪與B001最佳第58輪。configs/A001.json與B001.json保留原規劃狀態快照，完成狀態以實際run及總表為準，不改動受GPU驗收追蹤的設定。

完整結案reports/private/S4_2026-10-30_B001_review_v1/REPORT.md，summary.json／audit.json／delivery_audit.json與可重跑analyze_b001.py。Bart證據BART_EVIDENCE.md：val66真值中39同類匹配、25未匹配、2判Lisa；現有全val逐框預測未保存，無法定位最佳輪漏抓的sample_id。既有框尺寸統計顯示Bart的val框面積中位數較train小，僅是待查線索，不當原因。本輪沒有新增審圖、身份或框位稽核。

下一步先準備B001最佳58輪EMA的val120逐圖診斷方案與程式，由使用者執行，Codex再分析漏抓／錯類／背景誤報，之後討論是否C001或固定模型做最終評估。此診斷入口尚未實作；C001尚未提案／建立／啟動。目前不用執行新GPU命令，不重跑B001或v5。test不參與調參，正式labels/test匯入另確認；800張圖片明細仍待辦。

原圖、人工框、原權重、A001／B001／v5舊run、訓練入口與YOLO_CVAT維持不動，未安裝、建立虛擬環境、操作CVAT／Docker、上傳或提交Git。以下「B001執行中／尚未開始」為歷史，已由本節取代。

2026-10-30後續現場：使用者已啟動B001，日誌觀察到第1輪（0/59）至少64/560批，尚無完成／失敗報告。請讓現有訓練繼續，不再執行啟動命令。總表v3為此次啟動前快照，B001成績保持空白，待完成後分析。

## B001新版GPU v5已通過，可由使用者開始60輪｜2026-10-30（目前有效）

使用者的device_check_2026-10-30_v5已於16:26:12至16:26:41完成PASS，約29秒；MPS FP32／fallback0，2次合成更新、正式圖片0次，新增逐輪矩陣輸出及存讀通過。Codex唯讀核對36份程式／設定與快照、11套件、Python環境、680組資料及官方權重一致，未重跑模型。再次執行同一GPU驗收命令遭「禁止覆寫」擋下是既有目錄保護，不代表原v5失敗；不刪除、不重跑、不需v6。

目前可直接由使用者依docs/B001_TRAINING_PLAN.md執行B001 60輪，device-report使用v5/report.json；不需等待總表／文書更新。訓練入口、vendor、hyp及B001設定沒有改動。總表10筆紀錄／10筆角色成績／539筆參數，六頁結構保留；B001未量測成績留空，交付時狀態為可開始。新版本2026-10-30_v3保留history。B001若已由使用者啟動，以run實際日誌為準，不重複執行。

核對報告reports/private/S4_2026-10-30_device_v5_review_v1/REPORT.md及audit.json。完成或失敗後Codex再核對B001報告，更新最佳EMA比較與總表。未使用test、未新增審圖、未代跑GPU或optimizer、未改原圖／人工框／舊run／原權重／YOLO_CVAT，未安裝、操作CVAT／Docker、上傳或提交Git。下方「待新版GPU驗收」為歷史內容。

## B001程式準備完成，待使用者新版GPU驗收｜2026-10-30（目前有效）

使用者已確認B001方案並授權實作。新增configs/B001.json，src/run_mps_pilot.py以--experiment B001選擇60輪baseline；A001仍固定30輪。唯一主動訓練變更為總epochs30→60，cosine排程同步拉長，同官方原權重重新開始，資料、seed、hyp輸入、尺寸、batch、增強、原anchors及EMA／評估門檻保持A001。不是接A001續訓，不保證前30輪相同或分數提升。

新增與A001實際opt／hyp／680組資料版本比對，保留原始輸入hyp，禁止把hyp.effective再當輸入；新版GPU報告須比對36份程式／設定、套件、Python、資料及官方權重。禁止覆寫、符號連結寫入與隱含續跑，MPS FP32／fallback0不變。驗證程式只補每輪矩陣原始計數，最佳輪矩陣由既有該輪計數繪出，不另跑模型；最佳與最後分開保存。未改vendor/train.py、模型、loss、最佳權重fitness或AP／NMS計算。

29項相關CPU測試、Python語法與資料乾跑通過，train560／890框／60空、val120／244框／12空與A001一致；乾跑未載入torch或模型。36份新版程式／設定已留下雜湊，舊v4報告正確遭拒，不能當新版實測。修改前快照與差異在reports/private/S4_2026-10-30_B001_preparation_v1/，A001／v4／官方權重等163份受保護檔案雜湊未變。

六頁固定總表已更新B001為「已準備，待GPU驗收」，9筆紀錄、10筆角色成績、511筆參數、30筆逐輪與6列矩陣；B001成績留空。3,497個來源資料儲存格讀回、摘要公式、欄寬／凍結／表格／格式保留及變更頁預覽通過，舊版保留history與2026-10-30_v2新版本。A001既有角色、逐輪與矩陣數據未改。

下一步由使用者依docs/B001_TRAINING_PLAN.md先執行runs/mps/device_check_2026-10-30_v5；把report.json／console.log交Codex核對後，再由使用者執行runs/experiments/B001的60輪。兩個新run尚未建立，Codex沒有代跑GPU、模型推論或optimizer更新。成功後比較各組最佳EMA，主要看mAP50:95、Bart Recall、Maggie AP／Recall、Lisa↔Maggie混淆及程式／鐘錶兩種耗時，再更新總表。

A001已完成狀態不變。test不參與調參或選模型，正式labels/test匯入及800張圖片明細仍為另外待辦。本輪沒有新增審圖、改原圖／人工框／原權重／舊run／YOLO_CVAT，未安裝、建立虛擬環境、操作CVAT／Docker、上傳或提交Git。以下「B001待確認／未實作」為歷史，以本節與新操作文件優先。

## A001正式30輪完成與判讀｜2026-10-30（目前有效）

使用者完成A001：30epochs、MPS FP32／640／batch1／workers0，16800訓練batch／363次更新，最佳第30輪。val120的五類平均P73.37%／R70.37%／mAP50 71.82%／mAP50:95 56.62%；最佳mAP50單項在第23輪72.77%，依原fitness綜合選第30輪，不能混用。Homer最穩，Bart漏抓、Lisa↔Maggie混淆為主要弱點；後期驗證loss仍下降，未見持續惡化，但不宣稱已完全收斂或最佳參數。

30輪CSV／JSON、五類宏平均與fitness、244真值矩陣計數、680組來源與歸檔、35份程式快照／套件、原權重、best／last SHA-256與ZIP CRC核對PASS。權重在使用者執行時MPS讀回通過，本輪Codex未重跑模型或GPU。程式計時125.72分，檔案時間與日誌約380.21分（10/29 20:50至10/30 03:10），差距原因尚無足夠證據；並列保存，不把程式計時當實際等待時間。MPS取樣最高配置0.738GiB／driver3.682GiB，非全程或全機精確峰值。

集中入口reports/private/training/訓練實驗總表.xlsx已更新6頁：實驗總覽／各角色表現／變更與判讀／參數明細／逐輪指標／混淆矩陣。9筆紀錄、10筆角色成績、511筆參數、A001的30筆逐輪紀錄及6列原始矩陣，逐格讀回及全部頁預覽PASS，舊版保留history。完整判讀reports/private/S4_2026-10-30_A001_review_v1/REPORT.md與summary.json／audit.json，記錄程式5項目標測試通過；訓練入口／vendor／設定未改。

下一組建議B001總epochs30→60、其他輸入設定保持A001、同官方權重重新起跑，不接A001續訓。總輪數也會拉長cosine排程，屬完整方案比較；不保證提升。提案docs/B001_PROPOSAL.md，尚待使用者確認，未實作可執行入口、未建立B001目錄／啟動。現有A001入口仍只接受30輪，勿直接把命令改60。

沒有新增審圖、改原圖／人工框、安裝、操作CVAT／Docker、上傳或提交Git；test未做模型評估或調參。test v3已結案但正式labels/test匯入仍待確認，完整800張圖片明細仍待辦。以下舊A001未開始／待驗收狀態已由本節取代；configs/A001.json的READY_NOT_STARTED是原始規劃快照，以實際run及總表完成狀態為準。

## 測試集v3修正稽核通過｜2026-10-29（本節優先）

TEST_label_v3.zip已另版歸檔annotations/cvat/test120_manual_2026-10-29_v3/，全120 TXT／190框／107非空／13空。原5張94／270／1010／1431／1707皆修正通過，額外變更768亦通過，待修正0。全120結構、來源影像雜湊／配對、角色及場景分組比對通過；本輪重新目視6張，其餘114張沿用歷史篩檢，不宣稱逐框像素精度全重驗。ZIP無圖片，遠端影像位元組未驗證。

本批去重6張，Homer／Marge／Bart／Lisa／Maggie為4／3／5／2／2、任一6、至少兩位3、五位同框1，身份／同框待確認0／0；test累計去重120張（含本批）64／35／42／33／15、任一107、至少兩位43、五位7，待確認0／0。來源累計2469、本次新增0。270左Hugo非目標不標、右Bart完整可見外接框通過；不重開身份疑義。

最新入口LATEST_TEST_AUDIT.json；報告reports/private/S3_2026-10-29_test_audit_v3/REPORT.md，Excel為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/測試集_v3再稽核_通過與120張比對_2026-10-29_v1.xlsx。有效身份manifest維持原版本與雜湊，train／val／場景分組不變；未寫入正式labels/test。800張圖片明細仍待辦。沒有用test做模型評估或調參，未操作GPU／訓練、CVAT／Docker、安裝、上傳或Git提交。以下test5張待修的舊紀錄已由本節取代。

## 新版GPU驗收v4通過｜2026-10-29（目前有效）

使用者完成device_check_2026-10-29_v4，27.15秒、MPS FP32／fallback0；合成正負例2次更新、有限梯度與參數變更、FP32類別權重、原生NMS、矩陣方向、記憶體API、合成驗證與checkpoint讀回皆PASS。35份程式／設定及快照、11項套件、680組資料／歸檔與場景分組獨立核對通過，原權重雜湊不變。合成mAP0不是正式辨識成績，API當下記憶體值不是全程峰值。

A001現在可由使用者執行：30epochs、640／batch1／workers0、MPS FP32，從官方原權重開始，輸出runs/experiments/A001。**A001仍未啟動，Codex未代跑GPU。** 指令見docs/A001_TRAINING_PLAN.md；判讀reports/private/S4_2026-10-29_device_v4_review_v1/REPORT.md。集中總表更新為8筆紀錄／5筆角色成績／381筆參數，A001成績仍空，舊版保留；test5張與800張圖片明細待辦不變。沒有新增審圖、改原圖／框、安裝、操作CVAT／Docker、上傳或Git提交。以下舊「新版GPU待驗收」狀態已由本節取代。

## A001與訓練總表準備完成｜2026-10-29（本節優先，取代下方舊下一步）

已依使用者同意建立固定入口 `reports/private/training/訓練實驗總表.xlsx`，四頁含實驗總覽／各角色表現／變更與判讀／參數明細；7筆歷史及規劃實驗、5筆已量測角色成績、357筆參數，完整讀回與預覽通過。未開始A001成績留空，B001／C001尚未建立；來源JSON／CSV集中於同目錄，更新保留history。總表以文字相對路徑對照原始成果，不需從多個目錄拼表。

已校正混淆矩陣預測／真值方向、漏計FP與FN及零TP真值數；舊smoke_v3圖保留且禁用，未重跑。固定EMA及AP／矩陣協定，加入程式快照、實際hyp／anchors、逐輪CSV、完整精度五類JSON、最佳輪成績與MPS訓練取樣記憶體最高值（非全程精確峰值）。全部38項CPU測試通過；baseline乾跑680組資料與來源歸檔／場景分組核對通過。890框anchor幾何適配全通過，維持原anchors，不代表模型Recall100%。

A001設定 `configs/A001.json`：官方原權重起跑、30epochs、MPS FP32、640／batch1／workers0、SGD lr0.01／loss_ota0／seed20261029。**A001未開始、新版GPU尚未實測**；下一步由使用者先執行device_check_2026-10-29_v4，PASS再執行A001，不續smoke、不覆寫舊run。指令與保存規格見 `docs/A001_TRAINING_PLAN.md`；完整稽核 `reports/private/S4_2026-10-29_A001_preparation_v1/REPORT.md`、audit.json。舊smoke報告／日誌／結果與best／last及官方權重雜湊一致。

Codex本輪未代跑GPU或訓練、未新增審圖或更改人工框／原圖，未安裝、操作CVAT／Docker、上傳或提交Git。test5張及800張圖片明細總表仍待辦。以下為歷史紀錄，舊「總表未建立／矩陣未修」狀態已由本節取代。

## 真實3epochs試跑通過並完成判讀｜2026-10-29（目前有效）

使用者smoke_2026-10-29_v3已完整完成3epochs，MPS FP32／640／batch1／workers0，train560＋val120。實際1680個MPS訓練batch、127次optimizer更新，骨幹改變、首批梯度有限，best／last讀回MPS通過，總658.12秒（10分58秒）。第三輪P17.78%／R39.24%／mAP50 19.73%／mAP50:95 11.15%；三輪mAP50為6.55→12.53→19.73%，train及val三項loss均下降。最佳為第三輪（epoch2），評估使用EMA。Maggie AP50為4.79%、Recall5%，需後續觀察，不能憑短跑歸因。

這是已用正式圖片完成的流程驗收，不能再寫「尚無真實訓練」；但A001正式基準尚未開始。warmup1680 iterations覆蓋全部3輪，梯度累積推得更新86／24／17合計127；不能以batch數當optimizer次數，也不能據此宣稱收斂或最佳參數。日誌0G是CUDA記憶體欄位，MPS峰值未記錄；不代表沒用GPU。680組資料、程式套件、原權重及checkpoint雜湊獨立核對通過；本輪沒有新增審圖。

完整分析reports/private/S4_2026-10-29_smoke_review_v1/REPORT.md，另存epoch_metrics.csv、per_class_metrics.csv、summary.json，原run不變。混淆矩陣上游匹配類別索引與圖軸方向不一致，已用小型CPU框確認，暫不得直接用於期末報告；AP／P／R獨立計算，不受該圖問題影響。未改評估程式或重跑模型。

下一步先建立已規劃的訓練總表與正式紀錄、固定EMA與評估協定、確認anchor適配並校正矩陣，再提出A001 30epochs由使用者確認執行；從官方原權重重新開始，不接smoke。總表Excel與A001尚未建立，不能宣稱已交付。Codex只分析與更新文件，未續訓／調參／模型推論、未改資料／套件／CVAT／Docker／Git。test5張及800張圖片總表待辦不變。

## MPS類別權重float64修正｜2026-10-29（目前有效）

使用者smoke_2026-10-29_v2已掃描train／val資料，但在第一個訓練batch前，labels_to_class_weights的NumPy逆頻率float64張量.to(mps)遭拒，非資料缺檔、字型或GPU不可用。完成epoch／optimizer更新／權重檔均0，results.txt不存在，失敗v2目錄與failed.json完整保留。

已修utils/general.py共用函式，使權重輸出明確FP32，不改標註、超參數或類別。新增缺類及全空標註測試，修前兩項重現float64，修後全部8測試及資料預檢通過。另將相同類別權重初始化加入使用者device-check的兩個GPU檢查，因前次合成更新未涵蓋這條真實訓練初始化路徑；CODE新增追蹤utils/general.py雜湊。CPU測試不等於新增GPU項目實測通過。

下一步由使用者先執行device_check_2026-10-29_v3，report PASS後再執行smoke_2026-10-29_v3的3epochs；兩者都用新目錄，保留v1／v2，原始GPU報告不改寫。修正紀錄reports/private/S4_2026-10-29_mps_class_weights_fix_v1/；本次Codex不執行模型更新或啟動訓練、不改套件、CVAT／Docker、原圖／標註或Git。沒有新增審圖。

## 真實smoke啟動選項修正｜2026-10-29（目前有效）

使用者執行smoke_2026-10-29_v1後於train.py讀取opt.single_cls時失敗，原因是Codex啟動程式漏欄位，非字型、W&B或MPS故障。失敗在模型建構／訓練前，完成epoch0、optimizer更新0、權重檔0，沒有results.txt；原失敗目錄完整保留。

已於src/run_mps_pilot.py補single_cls=False與hyp設定路徑，保持五類訓練；未改MPS運算核心、上游程式或超參數。新增測試從實際SimpleNamespace建構選項，對照上游train函式讀取的全部opt欄位，修前可重現缺漏，修後6項測試與資料預檢通過。只有不訓練測試，未代跑GPU或真實資料。

由於現有入口嚴格比對整份啟動程式SHA-256，本次變更後需由使用者先重新device-check至runs/mps/device_check_2026-10-29_v2/，PASS再以該report.json啟動runs/mps/smoke_2026-10-29_v2/的3epochs。舊device_check_v1為歷史GPU核心通過證據，沒有改寫其SHA或放寬檢查；合成device_check函式AST與上游／hyp雜湊已確認未變。禁止重用或刪除失敗v1目錄。

修正前快照、差異、失敗與修後測試紀錄在reports/private/S4_2026-10-29_smoke_option_fix_v1/。詳細新指令見本輪REPORT.md。資料、原圖、原權重、套件、VS Code設定、CVAT／Docker、Git均未改；沒有新增審圖。

## Python套件正常、VS Code解譯器不一致已查明｜2026-10-29

使用者提供run_mps_pilot.py的Pylance匯入警示，要求先檢查。終端實際為pyenv Python3.13.7（/Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3，arm64），torch2.14.0／torchvision0.29.0／PyYAML6.0.3與其餘8項實際匯入成功，pip check無依賴衝突。VS Code當前專案日誌確認選用/opt/homebrew/bin/python3；該份也是3.13.7，但torch／torchvision／yaml皆找不到。兩個原因為工作區選錯Python與Pylance缺少vendor/yolov7靜態搜尋路徑，不需重裝套件或pip安裝models／utils／train。

建議先以Python: Select Interpreter選pyenv，再加入python.analysis.extraPaths=${workspaceFolder}/vendor/yolov7並重啟語言伺服器。這輪只診斷，未改編輯器設定／程式／套件，警示是否清除仍待設定後確認；未進行模型前向、GPU更新或訓練，先前本機MPS合成驗收仍有效。沒有新增審圖。報告reports/private/S4_2026-10-29_python_editor_diagnostic_v1/REPORT.md與audit.json。後續真實3epoch試跑仍由使用者執行。

## 使用者GPU合成驗收通過，下一步真實資料smoke｜2026-10-29

已讀使用者執行runs/mps/device_check_2026-10-29_v1/的報告與完整日誌：MPS FP32、fallback0、320／batch1合成正例與全負例共2次optimizer更新、有限梯度與參數變更、GPU NMS、上游合成驗證、CPU FP32存檔後MPS讀回均PASS，總25.6623秒。正式圖片更新0次。獨立核對目前程式／套件與run版本、680組train／val影像及TXT雜湊、原權重及checkpoint ZIP CRC均通過。日誌字型快取與meshgrid提示未導致失敗，不為此改套件或程式。

目前最合適方案為繼續本機MPS，以640／batch1／workers0／3epochs從官方原權重做真實資料smoke（SGD、lr0=0.01、loss_ota0、FP32、seed20261029；autoanchor重估暫停），由使用者執行、Codex判讀後才確認30epochs正式A組與anchor適配。不要拿合成checkpoint續訓、25.66秒估真實每輪速度或合成mAP0當辨識結果；這輪未改動已通過程式，device報告可供同版本smoke使用。3輪可能全屬暖身期，不藉此判定收斂或最佳參數。

完整判讀與整合建議reports/private/S4_2026-10-29_mps_device_review_v1/REPORT.md，操作docs/MPS_PILOT.md，入口LATEST_MPS_PREPARATION.json。下一個命令在報告中，輸出runs/mps/smoke_2026-10-29_v1/。本次Codex只讀檢核與更新文件，沒有重跑模型或代開訓練；沒有新增審圖、改資料、套件、CVAT／Docker或Git提交。test5筆與800張總表待辦不變。

## MPS相容程式準備完成，等待使用者GPU驗收｜2026-10-29

使用者已同意優先準備Apple GPU整合。新增src/run_mps_pilot.py及docs/MPS_PILOT.md，預設只讀預檢；帶--execute才由使用者啟動合成device-check或1～3 epochs真實資料smoke。Codex沒有啟動任何GPU模型運算、optimizer更新或正式訓練。

上游必要修改4檔：utils/torch_utils.py加入明確MPS選擇與計時同步；models/yolo.py搬移非buffer grid／stride；train.py區分CUDA與MPS、MPS FP32標準損失、CPU FP32模型存檔、保留optimizer／epoch及真實MPS批次／更新證據；test.py的半精度只限CUDA。保留修改前快照、SHA-256與差異，沒有改原權重或loss_ota算法。configs/yolov7_runtime.yaml仍是歷史CPU基線，未假稱MPS已驗收；MPS入口明確指定mps，不讀該CPU裝置選項。

train560／890框／60空TXT、val120／244框／12空TXT預檢通過。5項CPU／meta不訓練單元測試及6檔Python語法通過；測試只用小型模組，不用原圖或預訓練模型前向，不做optimizer更新。這些不等同真實MPS可用或完整訓練已通過。沒有新增審圖，資料統計、集合與標註未變。

下一步請使用者先執行文件中的device-check，提供runs/mps/device_check_2026-10-29_v1/report.json或failed.json及console.log，Codex判讀後才進真實3 epochs smoke。合成驗收產生的synthetic_roundtrip.pt不能作正式起始權重。smoke須通過同版本device-check報告，從官方原權重重新開始，使用640／batch1／workers0／FP32／loss_ota0／SGD與lr0=0.01、seed20261029，仍屬試跑設定，不是30輪正式A組參數核准；autoanchor在smoke停用，正式方案待確認。

所有run須新目錄；清單、cache與日誌留在run，禁止隱含續跑或覆寫。啟動torch前關閉MPS算子自動fallback，不可用或不支援就停止保留錯誤；資料讀取、增強、繪圖與NumPy指標仍用CPU。無W&B上傳、不下載或安裝、不動CVAT／Docker、原圖、正式標註、舊YOLO_CVAT或Git提交。訓練仍由使用者執行，Codex提供程式及報告判讀。

稽核reports/private/S4_2026-10-29_mps_preparation_v1/，最新入口reports/private/LATEST_MPS_PREPARATION.json。測試集5筆及800張總表後續待辦不變。

## 驗證集final第3版通過並完成正式標註歸檔｜2026-10-29（目前有效）

來源tmp_download/val(labeled final).zip已再稽核通過：120張／120 TXT、244框、108非空／12空檔。與v2相比只有1253新增照片Maggie框，由3增4框；其餘119張語意與座標一致，全120角色與有效選集一致。1253照片框通過，1368沿用已確認四位，原尺寸疊圖未見需退回重畫的明顯問題，兩筆結案、val待修正0。先前val2筆待辦為歷史，不重開身份疑義。

依使用者後續要求，標註已原樣複製至正式目錄data/datasets/simpsons800_split_v1/labels/val/；與既有images/val/同名配對。版本歸檔annotations/exports/val120_yolo_2026-10-29_v1/labels/val/，原始CVAT匯出另存annotations/cvat/val120_manual_2026-10-29_v3/val_labeled_2026-10-29_v3.zip及export/。120份逐檔來源／正式／版本SHA-256一致，12空標註保留，不生成／修改框。乾跑、寫入、相同內容重跑及獨立讀回驗收通過，禁止異內容覆寫。ID 0–4依序Homer／Marge／Bart／Lisa／Maggie。

最新入口reports/private/LATEST_VALIDATION_AUDIT.json與LATEST_VAL_YOLO.json；原選集身份欄本次無變更。train/test狀態保留，test仍5筆94／270／1010／1431／1707待修框。270左側已由使用者確認Hugo，非五類不標，右側Bart仍需修完整可見範圍；不再把Hugo身份列待確認。800張詳細總表仍待整理。

報告reports/private/S3_2026-10-29_val_audit_v3/REPORT.md，格式／配對稽核audit.json、歸檔稽核yolo_archive_audit.json、交付驗收delivery_audit.json。Excel為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/驗證集_final再稽核_通過與120張比對_2026-10-29_v1.xlsx，結案2筆與全120比對逐格讀回、三表預覽通過，保留舊版。

本輪全120做結構／版本／本地配對檢查，目視重查去重2張1253／1368，其他118張沿用先前篩檢與覆核。本批Homer／Marge／Bart／Lisa／Maggie為2／2／1／1／2，任一2、至少兩位2、五位同框0；val累計去重120張65／38／45／32／18，任一108、至少兩位49、五位同框6，身份／同框待確認0／0。來源累計2469、本次新增0。無圖片的匯出包不能驗證遠端影像位元組，也不宣稱全部框像素精度完整認證。

未操作CVAT／Docker、改原圖／舊專案、上傳、訓練或Git提交；本輪未另製雲端標註ZIP。訓練仍由Codex提供程式、使用者執行、Codex判讀。

## 測試集第二版再稽核｜2026-10-29（目前有效，優先於測試集歷史）

已處理tmp_download/TEST_Label_v2.zip，另存annotations/cvat/test120_manual_2026-10-29_v2/。120張索引與既定test完全相符，120份TXT、190框（107非空／13空檔），原缺15份已補齊；格式、ID、座標、完全重複框、本地原圖／副本SHA-256及既定保護組跨集合檢查通過。v2無圖片，遠端圖片位元組未驗證。28張內容或存在狀態變更（含補空TXT），其餘92張標註語意與座標一致。

原32筆中27筆不需再改標註，5張仍需處理：94移除落在Marge手部的Maggie誤框、核對Lisa可見上身；270右側Bart需納入左伸身體／褲／腿／鞋；1010補左下Bart；1431將Homer右伸手臂納入；1707逐位補可見身體與手臂範圍。749原尺寸證實Maggie片段在框內，撤回先前「漏頭須重框」建議，現框保留。1273擴框及局部Maggie補框通過；165額外變更已覆核保留。270左側相似人物身份不足先不標，不猜Lisa，不以該人物身份作右側Bart修框的驗收前提。

目視重查原32筆＋新增165共33張，其餘87張沿用初次篩檢，本輪只做全120結構／版本比對；不宣稱每個框的像素精度全部通過。本批去重33張Homer／Marge／Bart／Lisa／Maggie為15／9／9／9／6，任一20、至少兩位12、五位同框3；test累計去重120張（含本33張）64／35／42／33／15，任一107、至少兩位43、五位7，身份／同框待確認1／0（270左側不計）。來源累計2469、本次新增0。匯出框角色統計64／35／41／33／16另列報告，含94誤框及1010漏框，不能當真值。

最新完整身份表reports/private/S3_2026-10-29_test_audit_v2/split800_corrected.csv，test120_corrected.csv亦另存。10張12個角色欄位已訂正，其餘680筆及所有集合／分組不變，承接val1368四位身份結案。LATEST_IDENTITY_RECORDS.json與LATEST_TEST_AUDIT.json已更新，train及val獨立追蹤欄保留；先前入口備份在本輪稽核目錄。主表「原選集紀錄」是本輪訂正前歷史，處理依最新備註。

交付Excel：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/測試集_v2再稽核_5筆待修正與33筆追蹤_2026-10-29_v1.xlsx，含5筆待修正、33筆追蹤、全120張比對及說明；五欄含完整圖片檔名，不列未驗證Frame ID。5／33／120逐格讀回、四表預覽、來源／歸檔與120 TXT一致性驗收通過。完整報告與delivery_audit.json在reports/private/S3_2026-10-29_test_audit_v2/。

下一步由組員修正5張後提供新匯出另存重查；val1253仍待補照片Maggie，val1368身份已結案、僅保留可見範圍貼合檢查。800張詳細總表仍待整理。沒有改人工標註／原圖、匯入正式labels/test、操作CVAT／Docker、上傳、訓練或提交Git，也沒有以test評估模型或調參。

## 1368使用者標示覆核更正｜2026-10-29（優先於本輪先前結論）

已依使用者四個紅框與原圖、v2座標重新核對，確認後排受遮擋的Homer／Marge／Maggie／Bart四位，Lisa未確認出現。先前將框內前景人物誤認為標註對象，因而寫成「非目標或手部誤框」，此判斷撤回；不能據此要求刪除四框或全部重畫。遮擋物落在矩形內本身不代表誤框，不推算被遮擋的完整身體。

身份疑義結案，原選集補Marge／Bart／Maggie；保留原版及v2人工框，不改標註。框位仍只保留可見範圍貼合檢查，不宣稱像素精度已完全驗收，也不再列為身份未定。1253仍等待組員補照片Maggie及新版匯出。先前Excel的1368身份判斷已被本紀錄取代，不可再依舊備註要求刪框。

本次覆核去重1張，Homer／Marge／Bart／Lisa／Maggie圖片數1／1／1／0／1，任一1、至少兩位1、五位0，身份／同框待確認0／0。驗證集累計仍120張，五類65／38／45／32／18，任一108、至少兩位49、五位6，身份／同框待確認0／0。來源累計2469、本次新增0；統計為身份確認，不等於各框精度全部通過。

## 1253使用者逐圖確認｜2026-10-29

使用者提供紅圈截圖並確認：紅圈內受Homer與豬遮擋的人物是Marge；左側牆上照片人物是Maggie，左下另有Lisa。應標角色為Homer／Marge／Lisa／Maggie。Marge現框保留，組員將補照片Maggie可見範圍，不框整個相框。原選集有效版本已包含四位，無需再改角色欄。

目前狀態：身份確認，等待組員調整及新版匯出後驗收；尚未收到新標註，不得記為已補框。1253與1368仍列待處理。此為覆核既有1253，沒有新增圖片或變更累計去重數；本次1張，Homer／Marge／Bart／Lisa／Maggie為1／1／0／1／1，任一1、至少兩位1、五位0，該圖身份／同框待確認0／0。驗證集累計120張，五類64／37／44／32／17、任一107、至少兩位48、五位6，身份／同框待確認1／1（1368），沿用既有已確認統計。

## 驗證集第二版再稽核｜2026-10-29（目前有效，優先於歷史紀錄）

已處理tmp_download/val(labeled)_v2.zip，另存annotations/cvat/val120_manual_2026-10-28_v2/；作業從10/28跨日完成，來源與資料夾版本標籤保留。全120份TXT／243框，108份非空、12空檔；格式、類別ID、座標、本地配對與既定分組切分通過。v2不含圖片，未驗證遠端圖片位元組。僅617／661／1198／1889變更，其餘116張標註語意與座標一致。

原9筆中7筆不需再改標註：617補Bart、1889補照片人物已解決；244／1055／1705／1898／2193保留現框並訂正選集。另661／1198新增照片Maggie已覆核。仍需處理：**1253補左側牆上照片Maggie；1368四框與v1相同，身份／框位需逐框人工核對，不能直接宣告通過或整張負例。**

原選集9張10個角色欄位已版本化訂正於reports/private/S3_2026-10-28_val_audit_v2/split800_corrected.csv，LATEST_IDENTITY_RECORDS.json已更新；1368歷史身份欄未硬改，以validation_identity_pending明列未定，確認數排除該圖未定身份。非val的680筆、所有場景與集合未變；訓練集追蹤欄、歸檔及已結案狀態仍保留。

完整報告reports/private/S3_2026-10-28_val_audit_v2/REPORT.md，最新入口reports/private/LATEST_VALIDATION_AUDIT.json。交付Excel：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/驗證集_v2再稽核_2筆待修正與11筆追蹤_2026-10-29_v1.xlsx，含2筆待處理、11筆追蹤、全120張比對與稽核說明；五欄含完整檔名、不列未驗證Frame ID。逐格讀回、預覽與來源／歸檔SHA-256驗收通過，詳delivery_audit.json。舊版表格及入口備份保留。

本輪重新目視去重11張：Homer／Marge／Bart／Lisa／Maggie為7／3／4／4／6，任一10、至少兩位9、全五位0。驗證集累計去重120張（11張已包含其中）：64／37／44／32／17，任一107、至少兩位48、全五位6；身份／同框待確認1／1（1368）。其餘109張本輪未重新目視，沿用初次篩檢；本輪只作全120結構及版本比對。來源累計去重2469張，本次新增0張。匯出框角色統計包含未定框，另見報告，不能當作確認真值。

後續先由組員處理1253／1368，再提供新匯出重查；測試集32筆追蹤與800張詳細總表仍待辦。尚未匯入正式labels/val、操作CVAT／Docker、啟動訓練、上傳或提交Git。訓練仍由Codex提供程式、使用者執行、Codex判讀。

## 2026-10-28 收工交接（優先於下方歷史紀錄）

明日第一優先：確認tmp_download內有組員修正後的驗證集新匯出，再重新稽核。完整步驟、驗收、來源版本與可貼新對話文字見[CLOSEOUT_2026-10-28.md](../../../../reference/docs/worklog/CLOSEOUT_2026-10-28.md)。train560第三版890框、560 TXT／60空檔已歸檔；val120初次9筆待確認、最新Excel v2含完整檔名；test120初次32筆追蹤，15份TXT缺檔不是缺15張圖片。不要把待修正建議當已完成；原選集待確認建議尚未直接套用正式清單。

尚待完成：驗證集新版重查、測試集新版追蹤、800張完整圖片資料總表。訓練原則仍為Codex提供程式、使用者執行、Codex判讀。歷史511張已有檢查，本輪未重看不代表從未驗證；核對紀錄時務必說明當輪範圍。保留所有來源、版本及保護邊界，不操作Docker、原圖、舊專案、上傳或Git提交。

## 測試集初次稽核｜2026-10-28，32筆差異已交付

使用者提供tmp_download/TEST_Label.zip，另存annotations/cvat/test120_manual_2026-10-28_v1/。索引120張與既定test相符；驗證集及測試集都120張，560／120／120切分不變。105是現有TXT數，不是圖片數。YOLO包有105份非空TXT、183框，缺少15份TXT：12張原負例、384及1183應補Homer、846疑原選集Homer誤記。原包不含圖片，遠端影像位元組未驗證；本地原圖／test副本雜湊核對通過。匯出labels/train名稱不改變test歸屬，未匯入正式標註目錄。

120張自動檢查及15頁疊圖篩檢完成，13張角色差異＋12張負例空檔缺少＋7張目視框線／實例問題＝32筆。需人工處理14筆：10／270／384／749／1010／1052／1183／1273／1423／1425／1431／1552／1707／2418；原選集核對6筆：94／589／846／1041／1798／1836；其餘12筆為負例空TXT缺檔，非補框要求，本次未代建空檔。270相似人物與1273局部片段保留人工身份判斷，未擅改正式選集或CVAT。

最新入口reports/private/LATEST_TEST_AUDIT.json，報告reports/private/S3_2026-10-28_test_audit_v1/REPORT.md。組員用Excel為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/測試集_32筆差異說明與修正建議_2026-10-28_v1.xlsx，含32筆差異、全120張比對、稽核說明；五欄圖片編號／圖片檔名／原選集紀錄／目前標記／備註，取消未驗證的Frame ID。32筆與120筆逐格讀回、圖片檔名對應、來源／歸檔雜湊通過；文字與縮圖篩檢不等於每個框像素精度全部通過。

本批覆看既有test120張，確認角色圖片數Homer／Marge／Bart／Lisa／Maggie64／35／42／33／14，任一107、至少兩位42、全五位7，身份待確認2／同框待確認1。此輪去重覆核聯集289張（訓練49＋val120＋test120），五類156／93／112／85／40、任一258、至少兩位116、全五位19，身份／同框待確認3／2（含val1368）；本輪未定身份不計，不否定較早歷史檢查。來源累計去重2469張、本次新增0張。匯出標籤角色圖數62／35／40／34／12另列稽核，不能當真值。未用測試集評估模型或調超參數，未改原圖／下載檔／CVAT／集合，未訓練或提交Git。800張完整總表仍待後續整理。

## 訓練集YOLO TXT歸檔｜2026-10-28

依使用者要求，從已歸檔CVAT第三版annotations/cvat/train560_manual_2026-10-28_v3/annotations.xml轉出YOLO TXT，不生成或修正任何人工框。正式配對目錄data/datasets/simpsons800_split_v1/labels/train/，與既有images/train/逐圖配對；版本歸檔annotations/exports/train560_yolo_2026-10-28_v1/labels/train/。共560份TXT、890框，500份非空、60份空標註全部保留，ID 0–4順序Homer／Marge／Bart／Lisa／Maggie。每圖原圖SHA-256符合train清單，TXT歸檔與使用目錄逐檔一致，座標來回轉換最大像素誤差9.61e-8以下。

雲端訓練用標註包annotations/exports/train560_yolo_2026-10-28_v1.zip，包含labels/train/、obj.names、README及audit.json，不含圖片；圖片需另用原有560張同名train影像，解壓到資料集根目錄使images/train/與labels/train/並列。包內共563檔，CRC及SHA-256通過，ZIP SHA-256為bead7c00dfa679ad3b97f65ea7a3d846551f26f7b9cd1ca0bfcad9c9ea0ae720。若只備份CVAT原始標註，仍用annotations/cvat/train560_manual_2026-10-28_v3/train560_manual_2026-10-28_cvat_v3.zip，兩者用途分明。

入口reports/private/LATEST_TRAIN_YOLO.json，轉換程式及稽核reports/private/S3_2026-10-28_train_yolo_archive_v1/。乾跑、寫入、相同內容重跑及獨立讀回皆通過，禁止異內容覆寫，來源XML／ZIP與原圖不變。此為格式轉換與資料配對驗收，沒有新增審圖或新增框品質認證，既有角色圖片數及去重總數不變。未上傳雲端、操作CVAT／Docker、訓練或提交Git。驗證集9筆仍待組員處理，800張詳細總表仍為後續工作。

## 驗證集差異表v2｜2026-10-28，主表直接加入圖片檔名

依使用者要求，最新組員用檔案為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/驗證集_9筆差異說明與修正建議_2026-10-28_v2.xlsx。主表五欄：圖片編號、圖片檔名、原選集紀錄、目前標記、備註；9筆完整檔名全部與來源ZIP核對通過，原4欄內容與第二張定位表均未變，保留v1。reports/private/LATEST_VALIDATION_AUDIT.json已指向v2，驗收見reports/private/S3_2026-10-28_val_audit_v1/filename_column_v2_audit.json。本次僅改報表，沒有新增審圖或更動任何標註；800張總表仍為後續工作。

## 驗證集初次稽核｜2026-10-28，先交付組員用9筆差異檔

使用者提供tmp_download/val(labeled).zip，已另存annotations/cvat/val120_manual_2026-10-28_v1/，原ZIP不變。YOLO格式120圖／120 TXT、236框，107圖有框／13圖空標註；圖片SHA-256與既定val完全對應，沒有混入其他集合，ID 0–4順序正確，座標、格式與重複框檢查通過。train.txt僅為匯出索引名稱，不能解讀成資料歸入train。

全120張已做自動檢查及15頁疊圖篩檢，差異另看原圖。9筆中617／1253／1368／1889需補標或核對框位與身份；244／1055／1705／1898／2193主要為原選集更正建議，現有框先保留，交組員確認。1368身份未定不擅改；1544原尺寸座標重查後不列異常，避免誤要求重畫。細節見reports/private/S3_2026-10-28_val_audit_v1/REPORT.md及delivery_audit.json。

組員用Excel：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/驗證集_9筆差異說明與修正建議_2026-10-28_v1.xlsx。沿用四欄圖片編號／原選集紀錄／目前標記／備註，取消無證據的Frame ID；第二表附完整檔名定位。原選集更正仍待組員確認，不將原選集與現框任一方直接當真值；未修改CVAT或原標註。800張詳細總表已授權但尚未製作，依使用者最新要求先交付此獨立差異檔，後續不能遺漏總表工作。

本批覆看舊圖120張，五類確認圖片數Homer／Marge／Bart／Lisa／Maggie64／36／44／32／15，任一107、至少兩位46、全五位6，身份／同框待確認1／1（1368），未定身份不計。此輪去重覆核聯集169張（先前訓練49＋val120），五類92／58／70／52／26、任一151、至少兩位74、全五位12，待確認1／1；此統計為本輪可追溯範圍，不否定既有歷史檢查。來源累計2469張、本次新增0張，未全量重審。匯出角色統計64／37／44／32／14另列於稽核檔，不能混作真值。未安裝、操作Docker、上傳、訓練或提交Git。

## 第三次標註稽核｜2026-10-28，四項修正全部通過

已下載CVAT Job #4第三版，匯出時間2026-10-28 19:18:02、標註更新時間19:15:25（台灣時間）；另存annotations/cvat/train560_manual_2026-10-28_v3/，包含ZIP與annotations.xml，保留前兩版。560張共890框、500張有框／60張空標註；角色、檔名、frame0–559、來源SHA-256、尺寸與座標結構檢查通過，角色比對差異0，非法框／未知類別／非矩形／完全重複框皆0。

與v2相比僅302／254、1846／273、492／473、2335／322四張改變，其他556張框與座標一致。四張均目視驗收通過：302已刪Lisa誤框（1→0）；1846已補Marge（0→1）；492已補左下直立照Marge（6→7），中央雙人小照局部覆看為兩位紫灰髮非目標人物，不補五主角，身份疑義結案；2335框上緣87.43→0，已包含可見藍髮（仍1框）。492共Homer1、Marge3、Bart1、Lisa1、Maggie1＝7框，不應再依先前模糊建議要求標中央小照。原49張追蹤事項結案，待修正0；45張沿用上次篩檢結果並確認匯出未變，本次沒有重看全部49張。

最新入口reports/private/LATEST_IDENTITY_RECORDS.json；第三次報告reports/private/S3_2026-10-28_third_audit_v1/REPORT.md、四張驗收four_images_acceptance.csv、全560比對all560_final_comparison.csv、49筆狀態review49_final_status.csv、空待辦remaining_review.csv、稽核final_audit.json。身份清單與第二次稽核逐欄相同，597及2284最新政策保留，未更動任何集合或場景。第二次仍有4張待辦的說明由此紀錄取代，歷史匯出與文件段落保留。

本批覆看舊圖4張，確認Homer／Marge／Bart／Lisa／Maggie圖片數1／3／1／1／1，任一3、至少兩位1、五位全部1，身份／同框待確認0／0。本次累計已覆核去重49張（本4張已包含在內，不累加成53），五類28／22／26／20／11、任一44、至少兩位28、五位全部6，該範圍身份／同框待確認0／0。全560匯出角色圖片數299／158／205／153／63、任一500、至少兩位200、全五位32，僅重算既有紀錄，不是新增560張目視審圖。來源累計去重2469張、本次新增0張，歷史全量未重審。未驗收其餘511張所有框目視精度、未做YOLO匯出或訓練；未操作CVAT框線、Docker、原圖、舊專案或Git提交。

## 第二次標註稽核｜2026-10-28，原49張已覆核、4張需處理

使用者完成49張調整後，已從CVAT Job #4下載2026-10-28 19:08:49新版，歸檔annotations/cvat/train560_manual_2026-10-28_v2/（ZIP及annotations.xml），保留前版。全560張889框、500張有框及60張空標註；檔名、frame0–559、原圖SHA-256與尺寸皆通過，非法座標、未知類別、非矩形與完全重複框皆0。這是結構驗收，並非所有框精度通過。

原49張全部看過新版疊圖：34張內容／座標改變、15張未變；45張本輪篩檢未見明顯問題、4張仍需處理。302／254刪除罩住非主角的Lisa框；1846／273補Marge；492／473桌面小相框漏標實例（左下直立照Marge可辨，中央雙人照另逐人核對）；2335／322 Marge框上緣87.43漏掉可見藍髮，需延伸至圖片頂端並涵蓋可見髮寬。未直接修改CVAT。

597／163依使用者先前Homer人工判定及本次改框，已將選集Bart→Homer；2284／520已撤回先前Maggie判斷，左側片段不標，maggie_simpson記excluded_policy（不代表確定不存在），右側Lisa獨立框。該張新版共Homer／Bart／Lisa三框。歷史2284四框說法已失效，不可再依舊記錄要求補Maggie。1641照片Bart框、528／530／1522／1962新匯出已核對，原待匯出狀態解除。

最新入口reports/private/LATEST_IDENTITY_RECORDS.json；第二次報告reports/private/S3_2026-10-28_second_audit_v1/REPORT.md，原49張追蹤original49_final_followup.csv、需處理action4.csv、全560比對all560_final_comparison.csv、選集split800_final_corrected.csv與train560_final_corrected.csv、稽核final_audit.json；v18 Excel現在屬歷史對照，2284／597與後續狀態以本版為準。原49張均已第二次覆核，舊「剩30筆未覆核」已被本紀錄取代；仍有4張操作項目，不應直接開始訓練。

本批及本次累計去重覆看49張既有圖片（涵蓋先前19張）；依最新選集確認身份五類Homer／Marge／Bart／Lisa／Maggie為28／22／26／20／11，任一44、至少兩位28、全五位6；492中央小照仍有1張局部身份／實例需辨識，同框角色種類未新增待議。來源累計去重2469張、本次新增0張，歷史全量未重審。新匯出全560標註角色出現圖數299／157／205／154／63，任一500、至少兩位200、全五位32，包含302錯標與1846漏標，不能視為真值統計。最新train選集角色圖數299／158／205／153／63，全800為427／226／291／219／89；只重算既有紀錄，沒有新增來源審圖。未驗收其餘511張每個框的精度，未操作Docker、原圖、舊匯出、訓練或Git提交。

## 最新選集修正｜2026-10-28，2452相框為Bart與Lisa

圖片2452／CVAT frame456：主畫面為Homer，相框左側為Bart、右側戴珍珠項鍊者為Lisa，沒有Maggie。原Homer／Lisa／Maggie更正為Homer／Bart／Lisa，僅bart_simpson由no改yes、maggie_simpson由yes改no；集合、場景及其他欄位不變。各角色框可見範圍、共3框，相框人物分開框。本次身份結案不等於框品質驗收，未修改CVAT。

最新入口reports/private/LATEST_IDENTITY_RECORDS.json；快照reports/private/S3_2026-10-28_review_progress_v17/包含split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining30_excel.csv及audit.json。核對表最新為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-28_v18.xlsx，保留歷史對照欄，只更新2452備註；不再以舊誤記要求補Maggie。剩30筆身份差異待確認，597未定案未改；1641及2284分框待核對，528／530完成回報、1522／1962更正仍待新匯出。

驗收：800筆逐欄比對僅上述兩欄變更；Excel 49列僅E50變更、凍結標題保留；來源及輸出SHA-256通過。train560為500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／206／153／64，任一500、至少兩位200、五位全部32；全選集800為716正例＋84負例，五類426／226／292／219／90，任一716、至少兩位286、五位全部44。這是既有紀錄重算，非全量重新審圖。

本批覆看舊圖1張，五類1／0／1／1／0，任一1、至少兩位1、五位全部0，身份／同框待辨識0／0。已定案覆核範圍累計19張去重舊圖，五類11／9／12／7／7，任一15、至少兩位13、五位全部3，該範圍身份／同框待辨識0／0；各數為圖片數而非框數。來源累計2469張，本次新增0張；歷史全量未重審。未操作Docker、訓練或Git提交。

## 最新身份確認｜2026-10-27，2284保留最左側Maggie，須分框

圖片2284／CVAT frame520原圖可見Maggie在畫面最左側車窗、Lisa左方，頭頂藍色蝴蝶結及被邊界裁切的部分臉部仍可辨；其右側為Lisa，Homer手臂下背面者為Bart。原選集Homer／Bart／Lisa／Maggie四類正確全部保留，身份欄位完全不改，不因使用者未找到就刪Maggie。四角色各一框、共4框；Maggie及Lisa是不同實例，需分開框，只框可見部位、裁切貼邊。截圖左側框似涵蓋兩人，獨立框及標籤待核對；本次未操作CVAT或假設已補Maggie框，不能把身份結案當框線通過。

最新身份快照與覆核狀態位於reports/private/S3_2026-10-27_review_progress_v16/：split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining31_excel.csv、audit.json、review2284.py；本版800筆身份與前版逐欄相同。reports/private/LATEST_IDENTITY_RECORDS.json同步；Excel最新v17為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v17.xlsx，49列與歷史對照保留，2284備註載明Maggie位置與分框，剩31筆身份未定案。2284獨立框與1641照片Bart框待核對；528／530完成回報及1522／1962更正另待新匯出，597仍未定案未改。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／205／153／65、任一500、至少兩位200、五位全部32；全選集800仍716正例＋84負例，五類426／226／291／219／91、任一716、至少兩位286、五位全部44，本次統計不變。本次覆看舊圖1張，本張五類1／0／1／1／1、任一1、至少兩位1、五位全部0；已定案身份範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826／1833／1962／1981／2216／2284累計18張去重舊圖，五類10／9／11／6／7、任一14、至少兩位12、五位全部3，該範圍身份／同框待辨識0／0，不代表分框與框品質全部完成。圖片、集合與場景保護不變；來源累計2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，2216補背面Bart及Lisa

圖片2216／CVAT frame512逐張覆核後，左下梳整齊髮型的背面角色為Bart、右下放射狀尖髮頭部為Lisa，與Homer／Marge／Maggie合計五主角均確認。兩類bart_simpson、lisa_simpson由no改yes，其他三類維持yes；只有上述兩欄變更，不依舊選集要求刪框。每角色可見範圍各一框，共5框，裁切止於邊界不補畫外身體；截圖五框保留，品質另驗收。1981與2216的既有SG_1981／LG_1981同組且同train不變，無重分組或切分。

最新選集與狀態見reports/private/S3_2026-10-27_review_progress_v15/：split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining32_excel.csv、audit.json、update2216.py；reports/private/LATEST_IDENTITY_RECORDS.json同步。Excel最新v16：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v16.xlsx，49列及舊選集／匯出對照保留，2216備註已結案，剩32筆身份未定案。597仍未定案未改；1641照片Bart框待核對，528／530完成回報與1522／1962更正另待新匯出及框品質驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／205／153／65、任一500、至少兩位200、五位全部32；全選集800仍716正例＋84負例，五類426／226／291／219／91、任一716、至少兩位286、五位全部44。本次覆看舊圖1張，本張五類各1、任一1、至少兩位1、五位全部1；已定案範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826／1833／1962／1981／2216累計17張去重舊圖，五類9／9／10／5／6、任一13、至少兩位11、五位全部3，該範圍身份／同框待辨識0／0，不代表全部框品質已驗收。來源累計2469張無新增，歷史全量未重審；未操作CVAT、改原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1981補列背面Bart及Lisa

圖片1981／CVAT frame505下方兩位背對鏡頭者可辨：左下梳整齊髮型的背面角色為Bart，右下放射狀尖髮頭部為Lisa；配合上方Homer、Marge與懷中的Maggie，本張五主角均確認。已依使用者確認後直接修改紀錄原則，將bart_simpson、lisa_simpson由no改yes，其餘三類原yes保留，只有這兩個身份欄位變更。每角色可見範圍各一框、共5框；背面與裁切不自動排除，不補畫外身體。截圖已有五框應保留，不因舊選集未列兩類而刪除；框線品質仍另驗收。

最新清單位於reports/private/S3_2026-10-27_review_progress_v14/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining33_excel.csv、audit.json、update1981.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已同步。Excel最新v15：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v15.xlsx，49列與舊選集／匯出對照保留，1981備註已結案，剩33筆身份未定案。597仍未定案未改；2216與1981既有同場景保護及集合不變，本次未重新審查或自動改2216。1641照片Bart框待核對；528／530完成回報與1522／1962更正另待新匯出及框品質驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／204／152／65、任一500、至少兩位200、五位全部31；全選集800仍716正例＋84負例，五類426／226／290／218／91、任一716、至少兩位286、五位全部43。本次覆看舊圖1張，本張五類各1、任一1、至少兩位1、五位全部1；已定案範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826／1833／1962／1981累計16張去重舊圖，五類8／8／9／4／5、任一12、至少兩位10、五位全部2，該範圍身份／同框待辨識0／0，不等於所有框品質已驗收。圖片、集合及場景保護不變；來源累計2469張無新增，歷史全量未重審。未操作CVAT、改原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1962牆照Lisa改Maggie

圖片1962／CVAT frame298左側牆照人物為穿藍色連身嬰兒服的Maggie，非Lisa；本張確認Bart／Maggie，主體Bart與Maggie照片各1框、共2框，右側警員不是五主角。已依使用者確認後直接更新紀錄原則，將lisa_simpson由yes改no、maggie_simpson由no改yes，Bart保留，僅這兩個身份欄位變更。照片只框可見人物、不框整個相框；截圖已有照片框應保留、不重複新增，但不宣稱其類別已保存或框品質已通過。舊匯出此圖僅Bart，須等新匯出核對Maggie；其他前批決定、圖片、集合與場景不變，597仍未定案未改。

最新選集及覆核狀態位於reports/private/S3_2026-10-27_review_progress_v13/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining34_excel.csv、audit.json、update1962.py；入口reports/private/LATEST_IDENTITY_RECORDS.json同步。Excel最新v14為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v14.xlsx，原49列與歷史對照保留，1962備註已更正，剩34筆身份未定案。1641照片Bart實例框待核對；528／530完成回報與1522／1962更正另待新匯出及框品質驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／203／151／65、任一500、至少兩位200、五位全部30；全選集800仍716正例＋84負例，五類426／226／289／217／91、任一716、至少兩位286、五位全部42。本次覆看舊圖1張，本張五類0／0／1／0／1、任一1、至少兩位1、五位全部0；已定案身份範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826／1833／1962累計15張去重舊圖，五類7／7／8／3／4、任一11、至少兩位9、五位全部1，該範圍身份／同框待辨識0／0，不代表全部框品質已通過。來源累計2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1833冒充Bart的間諜不標

圖片1833／CVAT frame328右側是《Goo Goo Gai Pan》（S16E12）結尾冒充Bart的中國間諜，並非Bart本人或其變形／老化造型。使用者提供Google說明後，另核對劇情及角色資料，確認為不同人物；先前變形／老化僅為查證假設，未曾核准，現不再沿用。依已授權確認後直接修改紀錄，將bart_simpson由yes改no，Homer保留，本張只標Homer1框；維持不標右側，不是漏標。真角色自身換裝／造型可沿原類別，但不同人物冒充主角不能僅依服裝與髮型套主角類別。本次只改1833的Bart欄位，其他紀錄、圖片、集合及場景保護不變，597仍未定案未改。

來源：https://simpsonswiki.com/wiki/Goo_Goo_Gai_Pan 與 https://simpsons.fandom.com/wiki/Chinese_Spy ，皆指出結尾以間諜取代Bart、Homer表示close enough；不是僅採用Google生成說明。私密稽核保存來源連結及更正理由。

最新選集及狀態在reports/private/S3_2026-10-27_review_progress_v12/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining35_excel.csv、audit.json、update1833.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已同步。Excel最新v13：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v13.xlsx，49列與舊選集／匯出對照保留，1833備註已結案，剩35筆身份未定案。1641照片Bart框待核對，528／530完成回報與1522更正另待新匯出及框品質驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／203／152／64、任一500、至少兩位200、五位全部30；全選集800仍716正例＋84負例，五類426／226／289／218／90、任一716、至少兩位286、五位全部42。本次覆看舊圖1張，本張五類1／0／0／0／0、任一1、至少兩位0、五位全部0；已定案身份範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826／1833累計14張去重舊圖，五類7／7／7／3／3、任一10、至少兩位8、五位全部1，該範圍身份／同框待辨識0／0，不代表全部框品質已驗收。來源累計2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1826補列相框Marge及Bart

圖片1826／CVAT frame269：後方橢圓相框是Marge，右側長方形相框是Bart，兩者身份可辨應各自標註；主體Homer照常標，本次確認三個實例各1框、共3框。已依使用者確認後直接更正原則將marge_simpson、bart_simpson由no改yes，Homer保留，最新確認Homer／Marge／Bart三類。照片框僅包角色可見範圍，不包整個相框，既有Marge／Bart不是多標，不重複新增；框線品質尚未驗收。本次僅改1826上述兩個欄位，其他角色、圖片、集合及場景保護不變，597仍未定案未更改。

最新身份快照及狀態位於reports/private/S3_2026-10-27_review_progress_v11/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining36_excel.csv、audit.json、update1826.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已同步。Excel最新v12：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v12.xlsx，原49列／舊選集及匯出對照不刪，1826備註已結案，剩36筆身份未定案。1641照片Bart實例框仍待核對；528／530完成回報與1522更正另待新匯出驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／158／204／152／64、任一500、至少兩位201、五位全部30；全選集800仍716正例＋84負例，五類426／226／290／218／90、任一716、至少兩位287、五位全部42。本次覆看舊圖1張，本張五類1／1／1／0／0、任一1、至少兩位1、五位全部0。已定案身份範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641／1826累計13張去重舊圖，五類6／7／7／3／3、任一9、至少兩位8、五位全部1，該範圍身份／同框待辨識0／0，不等於照片實例框與品質已全部驗收。來源累計2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1641補Marge及照片Bart實例

圖片1641／CVAT frame267：左上橢圓相框為Marge、旁邊長方相框為Bart，兩者可辨識均應標。加上溜樓梯的Bart，本張應為Marge照片1框、Bart主體及照片各1框，共3框；同角色出現兩次各自框，不把相框整體當角色。已依使用者確認後直接更正原則將marge_simpson由no改yes，Bart原yes保留，最新確認Marge／Bart兩類；本次唯一身份欄位變更為Marge。角色出現圖片數仍Marge1、Bart1，不因兩個Bart實例重複加算角色圖片數。

照片Bart框須另外核對：截圖可見Marge照與Bart主體框，照片Bart未見獨立框；舊匯出亦只有兩框。建議使用者補照片Bart，若現況已有則保留勿重複；本次未操作CVAT、不假設已補或保存，身份差異已確認但框數／框品質未驗收。597仍未定案且未更改；前批決定與圖片、集合及場景保護組不變。

最新選集與狀態位於reports/private/S3_2026-10-27_review_progress_v10/：split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining37_excel.csv、audit.json及update1641.py；入口reports/private/LATEST_IDENTITY_RECORDS.json同步。Excel最新v11為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v11.xlsx，保留49列與舊選集／匯出對照，1641備註載明3框及照片Bart待核對。剩37筆身份未定案；1641照片實例框、528／530完成回報、1522更正另待後續新匯出及品質驗收。

train560仍500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／157／203／152／64、任一500、至少兩位200、五位全部30；全選集800仍716正例＋84負例，五類426／225／289／218／90、任一716、至少兩位286、五位全部42。本次覆看舊圖1張，本張五類0／1／1／0／0、任一1、至少兩位1、五位全部0；已定案身份範圍302／528／530／569／692／804／953／1154／1522／1573／1621／1641累計12張去重舊圖，五類5／6／6／3／3、任一8、至少兩位7、五位全部1，該範圍身份／同框待辨識0／0，不等於框品質或照片Bart框已完成。來源累計2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1621原Homer誤判已更正

圖片1621／CVAT frame251完整原圖沒有五主角；前排白T恤、深藍短褲人物不是Homer，右側高聳綠髮人物不是Marge。已依使用者確認後直接更正紀錄的原則，將homer_simpson由yes改no、selection_kind由positive改negative，維持無框，不是漏標、不需補框。只有這兩個欄位改動，其他角色、圖片、集合與場景保護組不變；597仍未定案且未更動。

最新選集與覆核狀態位於reports/private/S3_2026-10-27_review_progress_v9/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining38_excel.csv、audit.json、update1621.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已更新。Excel最新v10為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v10.xlsx，原49列與歷史對照保留，1621註明已結案，剩38筆身份未定案。528／530使用者完成回報、1522身份更正另待新匯出與框品質驗收；不依舊匯出要求重做已完成項目。

train560＝500正例＋60負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數298／156／203／152／64、任一500、至少兩位199、五位全部30；全選集800＝716正例＋84負例，五類426／224／289／218／90、任一716、至少兩位285、五位全部42。本次覆看舊圖1張，五類均0、任一0、至少兩位0、五位全部0。已定案範圍302／528／530／569／692／804／953／1154／1522／1573／1621累計11張去重舊圖，五類5／5／5／3／3、任一7、至少兩位6、五位全部1，該範圍身份／同框待辨識0／0，不含597等未定案圖片。累計來源2469張無新增，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，1573相框不是Maggie

已核對圖片1573／CVAT frame162原圖：Bart身後小相框是小丑Krusty，非Maggie；本張確認Homer／Bart，原maggie_simpson由yes改no，正例保留。未標Maggie不是漏標，不需補框。本次唯一身份欄位更正是1573的Maggie，其他角色、集合、場景與前批決定不變；597仍未定案且未改。

最新選集及狀態位於reports/private/S3_2026-10-27_review_progress_v8/：split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining39_excel.csv、audit.json、update1573.py；reports/private/LATEST_IDENTITY_RECORDS.json已指向本版。Excel核對表最新v9：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v9.xlsx，原49列與歷史對照保留、1573備註已結案，剩39筆身份未定案。528／530使用者已完成與1522身份更正另待新匯出驗收；身份確認不等於全部框品質通過。

train560仍501正例＋59負例；五類Homer／Marge／Bart／Lisa／Maggie圖片數299／156／203／152／64、任一501、至少兩位199、五位全部30。全選集800仍717正例＋83負例，五類427／224／289／218／90、任一717、至少兩位285、五位全部42。本次覆看舊圖1張，本張五類1／0／1／0／0、任一1、至少兩位1、五位全部0；已定案範圍302／528／530／569／692／804／953／1154／1522／1573累計10張去重舊圖，五類5／5／5／3／3、任一7、至少兩位6、五位全部1，該範圍身份／同框待辨識0／0，不含597等未定案圖。累計來源2469張無新增，歷史全量未重審；未改CVAT、原圖、舊匯出、未訓練或Git提交。

## 最新選集修正｜2026-10-27，1522的Lisa更正為Maggie

圖片1522／CVAT frame498：前方藍色嬰兒服、蝴蝶結小孩為Maggie，非Lisa；Burns後方Marge仍可辨，最新確認Homer／Marge／Bart／Maggie四類。已依使用者確認後直接落檔的要求，將lisa_simpson由yes改no、maggie_simpson由no改yes，其他欄位與前批結論完全不變。截圖可見Marge及Maggie相關框，不因此宣稱已保存或通過品質驗收；本地舊匯出1522仍僅有Homer／Bart，須以後續新匯出核對，不能把舊快照當現況要求重做。

最新身份及核對清單為reports/private/S3_2026-10-27_review_progress_v7/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining40_excel.csv、audit.json及update1522.py；入口reports/private/LATEST_IDENTITY_RECORDS.json同步更新。Excel最新v8：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v8.xlsx，保留49列與原選集／舊匯出對照，1522備註記載四類更正及新匯出待驗收。剩40筆身份差異未定案（含597），528／530另有使用者完成回報待新匯出；1522身份已確認，亦待新匯出及框品質核對。

train560仍501正例＋59負例；五類Homer／Marge／Bart／Lisa／Maggie圖片數299／156／203／152／65、任一501、至少兩位199、五位全部30。全選集800仍717正例＋83負例，五類427／224／289／218／91、任一717、至少兩位285、五位全部42。圖片、集合與場景保護不變。本次覆看1張舊圖，本張五類1／1／1／0／1、任一1、至少兩位1、五位全部0；已定案範圍302／528／530／569／692／804／953／1154／1522累計9張去重舊圖，五類4／5／4／3／3、任一6、至少兩位5、五位全部1，該範圍身份／同框待辨識0／0，不含597等未定案圖片。來源累計2469張，新增來源0，歷史全量未重審；未操作CVAT、改原圖或舊匯出、未訓練或Git提交。

## 最新選集修正｜2026-10-27，1154原Lisa誤判已更正

圖片1154／CVAT frame476完整原圖沒有Lisa，也未見其他四位主角；左下灰髮、珍珠項鍊人物不是Lisa。依使用者「確認後直接修改原選集」原則，lisa_simpson由yes更正no，selection_kind由positive改negative，維持無框，不是漏標、不需補框，此筆身份差異結案。只有上述兩個身份欄位改動，597仍未定案且未改；圖片、集合、場景保護與CVAT不變。

最新身份清單及核對狀態見reports/private/S3_2026-10-27_review_progress_v6/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining41_excel.csv、audit.json、update1154.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已更新，舊版保留歷史。Excel最新v7：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v7.xlsx。保留49列、原選集歷史對照，1154註明誤判已結案，剩41筆尚未定案（此41是本輪49筆剩餘，不是歷史已處理的41張身份隊列）。528與530仍待新匯出驗收，其他已確認結論保留。

train560＝501正例＋59負例，五類圖片數Homer／Marge／Bart／Lisa／Maggie＝299／156／203／153／64、任一501、至少兩位199、五位全部30；全選集800＝717正例＋83負例，五類427／224／289／219／90、任一717、至少兩位285、五位全部42。本次覆看舊圖1張，本張五類均0、任一0、至少兩位0、五位全部0；已定案覆核範圍302／528／530／569／692／804／953／1154累計8張去重舊圖，五類3／4／3／3／2、任一5、至少兩位4、五位全部1，該範圍身份／同框待辨識0／0，不含597等未定案圖片。累計來源2469張無新增，歷史全量未重審；未更動原圖、CVAT、歷史匯出，未訓練或Git提交。

## 最新確認後自動落檔｜2026-10-27，953負例、804補Lisa

使用者明確要求「你確認後要修改原選集紀錄」。後續每筆已有明確核對結論時，直接同步最新選集／身份清單與差異紀錄，不再只回覆尚未落檔或等使用者重複提醒；證據不足或身份未定時不硬改（597仍未定案、未更動），不據此擴大成自動修CVAT框或訓練授權。

953／CVAT frame327：原Homer誤判，完整原圖未見五主角，homer_simpson由yes改no，selection_kind由positive改negative，維持無框，不需補框，身份差異結案。804／frame236：右側Lisa雖被門框裁切仍可辨，lisa_simpson由no改yes，Bart保留，原選集補列Lisa；保留既有Lisa框，不是多標，身份差異結案、框品質待驗收。本次僅上述三個欄位變更，其他角色、圖片、集合及場景保護組不變。

最新來源reports/private/S3_2026-10-27_review_progress_v5/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining42_excel.csv、audit.json及update_records.py；入口reports/private/LATEST_IDENTITY_RECORDS.json已更新，歷史快照保留。Excel最新v6位於outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v6.xlsx，原49列不刪，804／953備註已結案。剩42筆尚未定案，528及530另待新匯出驗收，身份結案不等於框品質通過。

最新train560＝502正例＋58負例，五類Homer／Marge／Bart／Lisa／Maggie圖片數299／156／203／154／64，任一502、至少兩位199、五位全部30。全選集800＝718正例＋82負例，五類427／224／289／220／90，任一718、至少兩位285、五位全部42。此次整理前輪判讀，新增審圖0張；本次804及953共2張，五類0／0／1／1／0、任一1、至少兩位1、五位全部0。已定案範圍302／528／530／569／692／804／953共7張去重舊圖，五類3／4／3／3／2、任一5、至少兩位4、五位全部1，該範圍身份／同框待辨識0／0，不包含597等未定案圖片。來源累計2469張不增加，歷史全量未重審；未改CVAT、原圖或舊匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，692牆照Bart確認

已依使用者要求將圖片692／CVAT frame480的bart_simpson由no更正為yes；Homer／Marge／Lisa原yes保留，Maggie仍no。牆照左側Bart可辨，應保留既有Bart標註，不是多標；只框可見角色，不含相框、不推補遮擋部分，框品質另驗收。本次唯一身份欄位變更為692的Bart，302／528／530／569處置保留，597未定案且未更改。

最新選集／訓練集與49筆狀態見reports/private/S3_2026-10-27_review_progress_v4/內split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining44_excel.csv、audit.json及update692.py；最新入口reports/private/LATEST_IDENTITY_RECORDS.json已更新，歷史版本保留。Excel核對表最新v5：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v5.xlsx；保留49列與原選集歷史對照，692註明已結案。剩44筆未逐張定案，528／530另待新匯出驗收。

統計更正後train560仍503正例＋57負例，五類圖片數Homer／Marge／Bart／Lisa／Maggie＝300／156／203／153／64、任一503、至少兩位198、五位全部30；全選集800仍719正例＋81負例，五類428／224／289／219／90、任一719、至少兩位284、五位全部42。圖片、集合指派、場景保護組與val／test不變。此次只有紀錄更新，新增審圖0；本張沿前輪判讀五類1／1／1／1／0、任一1、至少兩位1、五位全部0。已定案覆核範圍302／528／530／569／692共5張去重舊圖，五類3／4／2／2／2、任一4、至少兩位3、五位全部1，該範圍身份／同框待辨識0／0（不含尚未定案的597）；累計來源2469張無新增，歷史全量未重審。未改CVAT、原圖或匯出，未訓練或Git提交。

## 最新選集修正｜2026-10-27，569牆照Maggie確認

使用者要求修正原選集，已將圖片569／CVAT frame203的maggie_simpson由no改為yes，保留Homer、Marge；最新確認三類Homer／Marge／Maggie。牆照角色可辨識，應依規範標註人物可見範圍，不框整個相框；既有Maggie框不是多標，不重複加框。此筆身份差異已結案，框品質仍未驗收。302負例更正、528已補Marge及530五類確認皆保留。

最新原選集／身份快照位於reports/private/S3_2026-10-27_review_progress_v3/：split800_corrected_excel.csv、train560_corrected_excel.csv、review49_latest_excel.csv、remaining45_excel.csv、audit.json及update569.py；reports/private/LATEST_IDENTITY_RECORDS.json指向本版，舊快照保留歷史。Excel最新v4位於outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v4.xlsx，保留49列、原選集歷史對照，569備註已結案。剩45筆未逐張核對，528及530另待新匯出驗收，不把使用者已完成誤記為未處理。

本次唯一身份欄位變更是569的Maggie；圖片、集合指派及場景保護組完全不變。train560仍503正例／57負例；五類圖片數300／156／202／153／64，任一503、至少兩位198、五位全部30。全選集800仍719正例／81負例；五類428／224／288／219／90，任一719、至少兩位284、五位全部42。此次只有紀錄更新，新增審圖0張；本批302／528／530／569累計去重4張，五類2／3／1／1／2、任一3、至少兩位2、五位全部1，身份／同框待辨識0／0。來源累計2469張不增加，歷史全量未重新判讀。未更動CVAT框線、原圖或舊匯出，未訓練或Git提交。

## 最新覆核進度｜2026-10-27，530五類確認、528已補框

使用者確認圖片530／CVAT frame373的Lisa與Maggie背面應標註，並回報已標註、要求修改原始紀錄。已將530的lisa_simpson、maggie_simpson由excluded_policy改為yes；Homer／Marge／Bart原yes保留，最新確認五類均出現。精確而言舊清單是「排除標註」而非單純空白漏記，本次人工確認取代該舊處置；不得再依舊清單要求刪除Lisa／Maggie。使用者也已回報528／frame307補標左側Marge，中央人物維持不標，更新為使用者已完成、待新匯出驗收，不再要求重做。302／frame254更正負例維持。

最新身份資料以reports/private/S3_2026-10-27_review_progress_v2/的split800_corrected_excel.csv、train560_corrected_excel.csv為準；同目錄review49_latest_excel.csv保留原49筆並附狀態、remaining46_excel.csv列尚未逐張覆核的46筆、confirmed_updates_excel.csv記528與530、audit.json與update_records.py保留來源／產物雜湊及重現方式。最新入口亦記於reports/private/LATEST_IDENTITY_RECORDS.json。原始選集、切分v1與前次更正快照保留歷史，往後身份及正負例統計不得只讀舊版。

最新Excel為outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v3.xlsx；保留49筆、五欄、原選集對照，302已結案、528與530已由使用者完成但待新匯出。其餘46筆待人工核對；「待新匯出驗收」與「未處理」分開，不能因本地舊匯出而再次要求已完成的補框。

train仍560張＝503正例＋57負例；五類圖片數Homer／Marge／Bart／Lisa／Maggie＝300／156／202／153／63，任一503、至少兩位198、五位全部30。800張選集＝719正例＋81負例，五類428／224／288／219／89、任一719、至少兩位284、五位全部42。集合指派、場景保護組、val／test與圖片內容不變。

本次僅更新既有判讀及使用者完成回報，新增審圖0張。本批已覆看302、528、530累計去重3張，五類出現圖數1／2／1／1／1，任一2、至少兩位1、五位全部1，本批身份／同框待辨識0／0；累計來源2469張不增加，未全量重新審圖。未連線或改CVAT、未改原圖／舊匯出、未訓練或Git提交；新框品質與實際匯出仍須後續驗收。

## 最新身份覆核｜2026-10-27，圖片302已更正；528定位澄清

使用者要求核對並修改紀錄，避免下次重複誤判。**302／CVAT frame 254：原Marge、Lisa身份紀錄錯誤；左側Donna、右側Tammy均非五主角，改列negative，五類均no，維持無框，不需補框，已結案。** 原2026-10-25「302為Marge／Lisa特殊造型」等結論撤回，僅保留歷史追溯，不能再據此要求補框。

**528／CVAT frame 307：中央黑髮、紅蝴蝶結人物不是五主角，不標；原Marge紀錄實際指左側藍色高髮、側臉及身體裁切片段。** 本輪綜合可見特徵判讀保留正例／marge_simpson，建議框左側可見範圍，不含中央人物或刻意外擴書本道具；CVAT歸檔本張仍無框，框線處理尚未完成。中央人物不標不等於全圖無主角。使用者此輪未再回覆本次528左側判讀，不冒稱其已另行核准補框或負例變更；本次未操作CVAT。

最新身份中繼資料為reports/private/S3_2026-10-27_identity_correction302_v1/split800_corrected_excel.csv及train560_corrected_excel.csv；決定紀錄decisions41_corrected_excel.csv、49筆最新狀態review49_latest_excel.csv、其餘48筆remaining48_latest_excel.csv、audit.json及followup_review528.json。原始選集、切分v1、41張決定表及匯出均保留不可變歷史；往後身份／正負例統計須用本次更正快照，正式集合與場景保護組完全不變。528只澄清定位，沒有改動角色／正負例欄位。差異核對表最新v2：outputs/01a170ac-7c08-7462-a08f-f6c1da62d91e/CVAT_Job4_49筆差異核對表_2026-10-27_v2.xlsx，保留49列；302註明已結案、528註明中央非主角及左側Marge需處理，其餘47列不改。表內「原選集紀錄」保留歷史對照，以備註及最新更正CSV判讀現況。

更正302後train仍560張＝503正例＋57負例；Homer／Marge／Bart／Lisa／Maggie圖片數300／156／202／152／62，任一503、至少兩位198、五位全部29。全選集800張＝719正例＋81負例；五類428／224／288／218／88，任一719、至少兩位284、五位全部41。val／test與圖片總數、切分歸屬、場景保護不變。原49張差異中302已結案，48張仍需後續處理（包含528框線差異），不把本次誤判更正當成已完成所有框品質驗收。

本批覆看302、528共2張去重舊圖，沒有新增來源；本批五類出現圖片數0／1／0／0／0、任一1、至少兩位0、五位全部0，本批身份／同框待辨識0／0（528框線尚待處理）。累計來源去重2469張不增加，其他歷史全量身份統計未重審訂正。未修改原圖、CVAT標註、既有原生匯出，未訓練或Git提交。

## 人工訓練標註歸檔｜2026-10-27，560張／848框

使用者表示訓練集人工標框完畢並授權下載歸檔，稍後告知已下載至專案目錄。已辨識train560_manual_2026-10-27_cvat_v1.zip為本次Task #4／subset=train的CVAT for images 1.1匯出（臺灣時間10:41:58）；原始ZIP留原位，複製及XML歸檔於annotations/cvat/train560_manual_2026-10-27_v1/。歸檔SHA-256與下載檔一致，560檔名／尺寸符合正式train及本地副本，無多漏重複、無val／test檔名混入，848框皆為五類矩形且座標有限、正面積、位於影像範圍。沒有更改人工框或Job狀態（UI仍in progress，assignee summer），沒有訓練、Docker或Git提交。

歸檔及結構驗收PASS，框品質尚未覆核。五類框數Homer／Marge／Bart／Lisa／Maggie＝295／149／199／147／58；有框圖片483、空框圖片77。與既有選集比較有49張類別出現紀錄不同，包含22張原正例目前無框、1張原負例有框；只是待核對差異，不自動判定漏標或修改。現階段只有CVAT原生格式，YOLO格式尚未下載，不能宣稱YOLO類別ID已實際驗收。預定ID仍為0 Homer、1 Marge、2 Bart、3 Lisa、4 Maggie。

私密稽核reports/private/S3_2026-10-27_train_annotation_archive_v1/含audit.json、frames560_excel.csv、selection_differences_excel.csv、archive.py及export_finished.jpg；archive.py預設乾跑，--write僅新增或驗證同內容、異內容停止。乾跑、正式寫入及同內容重跑通過，原圖與舊專案不變。伺服器原圖SHA未驗證，匯出不含圖片。

本次新增視覺審圖0張，只重算560筆標註：依已標類別計算Homer／Marge／Bart／Lisa／Maggie出現圖片291／148／197／145／57，任一483、至少兩位192、五位全部29，非身份重新確認。選集既有800張／累計來源2469張去重範圍不變；原身份／同框疑義隊列0／0不代表本次框品質差異已結案。下一步先核對上述差異與框線品質，再取得YOLO匯出及驗證集人工成果；本次未授權直接訓練。正式訓練仍由Codex提供程式、使用者執行、Codex判讀。

## 最新下載驗收｜2026-10-25，Task #4訓練集逐檔核對PASS

使用者已手動下載至tmp_download/train560_upload_verification_no_annotations.zip。ZIP CRC通過，內含annotations.xml；匯出時間為臺灣時間2026-10-25 16:38:52。Task #4／YOLOv7_Simpsons_train560_v1、subset=train、560張／frame 0～559皆符合；560檔名與正式train及上傳前清單完全一致，多檔／漏檔／重複均0，無val／test混入。560張尺寸符合本地副本，本地SHA-256仍全符；五個rectangle類別正確，預定YOLO ID依Homer／Marge／Bart／Lisa／Maggie為0～4。匯出時標註總數0，正式YOLO類別表仍待實際匯出驗收。

最新私密證據：reports/private/S3_2026-10-25_train_upload_verification_v2/內REPORT.md、audit.json、frames560_excel.csv、verify_export.py；程式預設乾跑，--write僅新增或驗證同內容，禁止異內容覆寫。已完成乾跑、保存及同內容重跑驗收。來源ZIP留原位；舊v1下載失敗／未驗證紀錄保留，以下相關待下載敘述為歷史狀態。

範圍：ZIP不含圖片，伺服器原圖SHA-256仍未驗證；XML未提供Project ID，Project #2歸屬沿用先前UI證據。零標註只代表匯出時點，不能當正式人工成果或把560張當負例。本次沒有新增審圖，僅核驗560筆；沿既有訓練集角色圖片數300／157／202／153／62、任一504、至少兩位199、五位全部29，已知身份／同框隊列0／0。既有選集800張與累計來源2469張去重範圍不變，未重新判讀身份。

訓練集上傳與檔名／尺寸驗收已完成。接續人工標框及覆核依現行v0.4規則討論安排，人員與第4人角色仍待確認；未重新上傳、建立任務、分派、標框、操作Docker、訓練或Git提交。正式訓練維持Codex提供程式、使用者執行、Codex判讀。

## 驗收下載重試｜2026-10-25，既有匯出完成，待手動下載檔案

使用者同意重試既有Task #4的空標註驗收匯出下載。本次沒有重建任務、重新上傳圖片或新增匯出。Requests仍為Export Annotations／CVAT for images 1.1／Finished 100%，原560張上傳與核心驗收完成的狀態不變。

瀏覽器頁面實際下載連結已讀取，但downloadMedia因隱藏連結／工具逾時未取得檔案；對同一端點不帶登入資訊的直接HTTP GET回應401。這只證明直接請求需要認證，不能據此判定已登入瀏覽器的下載失敗原因，也沒有提取憑證或變更權限。已保留Requests的Download入口供使用者手動下載，建議存為reports/private/S3_2026-10-25_train_upload_v1/train560_verification.zip。

最新重試紀錄為同目錄download_retry_audit.json及download_retry_ready.jpg；舊completion_audit.json與REPORT.md保留。取得ZIP後只解析XML，比對560檔名、無重複／漏檔、無val／test混入、五類及零標註；尚未取得檔案前維持未驗證，不能宣稱逐檔驗收通過。此次沒有新增審圖、標框、訓練、Docker操作或Git提交。

## 最新CVAT訓練任務｜2026-10-25，560張已上傳，Task #4／Job #4

使用者明確授權上傳訓練集，Chrome檔案權限重設並重新連線後已完成。既有Project #2下新任務YOLOv7_Simpsons_train560_v1（http://localhost:8080/tasks/4），subset=train，1個Job #4（http://localhost:8080/tasks/4/jobs/4），560張／frame 0～559，stage=annotation、state=new、未分派人員。五類完整，標註統計總數0；工作區圖片可正常載入，未匯入AI框或開始人工框選。

核心驗收PASS：560張來源（504正例＋56負例）與正式切分／副本SHA-256一致，無多漏檔或val／test混入；表單560 files selected，CVAT建立請求Finished 100%、Task／Job張數範圍／集合／五類／零標註皆核對。segment size560、overlap0、檔名排序，品質100不等於來源／預覽位元完全一致。私密紀錄reports/private/S3_2026-10-25_train_upload_v1/，最新completion_audit.json及REPORT.md，完成畫面task_created.jpg、job_info.jpg；upload_status.json留作歷史，不再代表目前待上傳。

未驗證：伺服器端560檔名逐一比對及原檔SHA-256。瀏覽器直接讀meta端點HTML為500，但工作區正常；另產生不含圖片的CVAT 1.1空標註驗收匯出，Requests顯示Finished，下載未正常回傳檔案，未取得XML，不能宣稱遠端逐檔比對通過。該空標註匯出不是正式人工成果。此次新增審圖0張；560張角色紀錄300／157／202／153／62，任一504、至少兩位199、五位全部29，已知疑義隊列待處理0／0，沒有重新判讀身份或框品質。

可由使用者進入Job #4手動標框，依現行v0.4規則及既有疑義結案處置；負例亦須逐張確認。覆核與人員尚待安排，未上傳val／test、未分派、未操作Docker／既有Overhead Person、未更改原圖或切分、未訓練或Git提交。下方「尚無Tasks／Jobs」「等待上傳權限」為歷史狀態。正式訓練繼續遵守Codex提供程式、使用者執行、Codex判讀。

## 訓練集上傳待續｜2026-10-25，已授權，尚未建立任務／上傳0張

使用者明確要求將訓練集上傳既有本機CVAT Project。已核對Project #2、五類及Chrome登入，當時No tasks found；560張（504正例＋56負例）來源／副本雜湊全符，沒有val／test混入。私密前置驗收reports/private/S3_2026-10-25_train_upload_v1/preflight.json，待續狀態upload_status.json。

新任務表單已填YOLOv7_Simpsons_train560_v1、subset=train、Project五類、品質100、segment size560、overlap0、檔名排序；尚未提交。filechooser確認可多選，但Chrome擴充功能未允許存取檔案網址，setFiles被擋；原生Chrome選檔控制逾時，後續瀏覽器回報Debugger unattached。實際Task未建立、上傳0張，不宣稱完成。使用者需在Chrome擴充功能詳細資料開啟Allow access to file URLs；此為新增本機檔案存取權限，不由Codex自行更改。

恢復後先重新連接Chrome並核對Project／任務清單，避免重複建立；依已驗收清單選取560張，再提交並核對圖片數／檔名、subset及五類、Job與未標註狀態，保存截圖與稽核。CVAT將自動產生Job，暫不分派人員、不匯入AI框、不動val／test、不操作Docker或既有Overhead Person。最高品質100不代表預覽影像與原JPEG位元完全相同，後續驗收須區分來源檔案與CVAT預覽。此次未新增審圖或開始訓練。

## 最新小組CVAT文件｜2026-10-25，版本與操作統一標準v1.0

使用者要求準備可提供組員的文件，已新增`docs/CVAT_TEAM_STANDARD.md`。包含CVAT v2.76.0、Docker／Compose版本區別、Windows 11＋WSL 2／Ubuntu／Linux容器需求、新電腦固定release的安裝參考、唯讀版本核對、五類及YOLO 0～4、現行v0.4框選摘要、匯出建議、環境驗收與組員回報模板。可單獨提供給組員，未含帳密或原圖。

本機最新唯讀API查詢Server為2.76.0、HTTP 200；UI／Server映像v2.76.0為2026-10-23既有盤點，未冒稱本次重新檢查全部容器。組員Windows實機尚未驗收。建議小組固定CVAT v2.76.0，Docker Desktop依各OS支援版本選擇，不強求Mac／Windows同版；Win ARM另核對。官方來源連結與v2.76.0 Compose映像定義已核對，安裝指令只寫入文件，未執行。

文件不等於已建立Tasks／Jobs或核准分工／上傳。新環境安裝前先盤點，已有CVAT、固定容器名稱／8080衝突者先停下回報，主機既有服務與Overhead Person不動。YOLO 1.1為建議匯出規格，首次實際匯出仍待任務核准後驗收；帳密不回報，來源匯出保留。各人的localhost不會同步，Project／Label內部ID可不同，最終YOLO ID必須按名稱核對。

此次僅文件及交接更新，沒有Docker／CVAT操作、安裝、上傳、標框、運算測試或Git提交。下一步取得組員環境回報，再確認人員、工作量與覆核及正式任務。正式訓練仍遵守Codex提供程式、使用者執行與Codex判讀的分工。

## 最新訓練須知｜2026-10-25，流程與調參規劃已整理，未開始訓練

使用者同意先準備訓練須知，已新增`docs/TRAINING_GUIDE.md` v1.0，包含開跑條件、Codex提供程式／使用者執行／Codex判讀的分工、3～5 epochs試跑及每組30 epochs比較規劃、超參數與資料增強、固定評估協定、結果檔案清單、回報模板及調參判讀方式。

30輪是比較預算，不代表必定收斂，也不是現在開跑的授權；正式尺寸、batch、學習率、最佳化器、最終輪數及完整訓練程式／data.yaml仍待準備確認。A／B／C由相同官方權重重新開始，不無紀錄接續試跑或前組模型；訓練／驗證資料先人工標框及匯出驗收，test留到最終評估。基線CPU／FP32／loss_ota=0不變，MPS尚未整合正式入口。

每組保留設定、版本、種子、日誌、曲線、每類指標與權重狀態，由使用者提供目錄後Codex判讀；每輪先說目的、流程、預期輸出與驗收，再提供下一版。未自行執行訓練、續跑或批次調參。此次僅新增須知與同步交接，沒有模型運算、圖片審查、環境／資料／CVAT／Docker更動或Git提交。

下一步仍回到人工標框安排：先確認人員、三集合工作量及覆核，再另核准CVAT Tasks／Jobs與上傳；不是立刻開始3～5或30 epochs訓練。

## 最新執行分工｜2026-10-25，Codex提供程式，使用者執行訓練

使用者明確指定後續訓練原則：「你來提供python程式碼，我來執行後，你來進行報告判讀與超參數優化建議」。此為後續訓練與調參的執行分工，不是現在開始訓練的指令。

1. Codex先說明每輪目的、操作流程、預期輸出與驗收，提供可重現的Python程式、參數設定及執行指令。
2. 使用者在本機自行執行訓練／後續調參實驗；Codex不自行啟動、續跑、重跑訓練或批次超參數搜尋。若日後希望改變此分工，需使用者另行明確指示。
3. 使用者執行後提供結果位置或輸出；Codex讀取訓練日誌、曲線、評估指標與錯誤，區分實測證據及推論，整理報告與超參數優化建議。
4. 每輪保留設定、程式版本、資料版本、種子、權重來源及結果路徑，說明調整依據與成功標準，再由使用者執行下一輪。調參使用train／val，不以test反覆選參；test留作最終評估。

人工標框與YOLO匯出驗收尚未完成，正式訓練與超參數仍未開始／定案。本次僅記錄分工，沒有新增程式運算、審圖、模型訓練、CVAT／Docker操作或Git提交。先前環境與權重的合成驗收為歷史準備工作，不能據此推定使用者同意Codex自行跑後續訓練。

## 最新權重與裝置｜2026-10-25，官方訓練權重已驗收，CPU為目前基線

使用者授權完成預訓練權重及裝置確認。weights/pretrained/yolov7_training.pt已由官方v0.1下載，75,628,875 bytes，SHA-256為54c0651ef2d866584f9dcdcbd2a60c9f8fb0ee9e444af3dfd67b8c1e023f75f4；API未提供digest，這是本機完整性基準，不是獨立簽章驗證。80類模型成功轉移555／566項到五類，輸出層新初始化，未訓練成五主角模型。

CPU／MPS均通過320合成正、負例的標準損失、反向、參數更新及原生NMS；MPS需驗證程式搬移快取，尚未整合正式入口。兩者OTA全負例均因寫死cuda:0失敗。選定CPU、FP32、loss_ota=0作目前基線；CPU另通過640／batch 1合成驗收。configs/yolov7_runtime.yaml及hyp.cpu.compat.yaml保存設定；正式學習率、輪數、batch等仍未定案，不宣稱正式訓練流程或效能已驗收。

新版PyTorch載入官方舊checkpoint需明確weights_only=False；本專案YOLOv7副本修正train.py兩處、models/experimental.py與utils/general.py各一處，共3檔4處。來源與修改前後雜湊、差異檔保留，另105檔上游不變。實際官方載入／融合／前向與暫存副本strip_optimizer通過；此類入口只載入可信權重，未設定全域停用保護。原權重不變。

重點：人工標框尚未開始！本次僅用程式生成的數字張量、虛構測試座標及空目標，沒有讀取800張圖片、沒有產生正式標註，記憶體模型做單步更新後丟棄，沒有保存訓練成果。Apple GPU確實參與驗收，但尚未加入正式train.py入口；完整MPS訓練不適用目前基線。

完整說明docs/YOLOV7_PRETRAINED_DEVICE.md，稽核reports/private/S4_2026-10-25_pretrained_device_v1/，重測src/check_pretrained_device.py。下一步回到人工標框安排，先確認三位人員、工作量與覆核，再另核准CVAT任務／上傳；標框及匯出驗收、超參數確認後才正式訓練。未安裝新套件、修改資料／原圖／舊專案／Docker／CVAT或Git提交。下方「未下載權重」「108檔未修改」「僅MPS前向通過」為歷史狀態。

## 最新YOLOv7環境｜2026-10-25，主程式與CPU基礎驗收完成

使用者授權環境／安裝作業，並明確選擇沿用既有Python、不建立虛擬環境。已下載官方WongKinYiu/yolov7固定commit a207844b1ce82d204ab36d87d496728d3d2348e7至vendor/yolov7，108個上游檔案逐一與ZIP一致，無修改。新增TensorBoard 2.20.0、IPython 9.17.1及依賴共19個套件，既有套件變更0個；沿用Python 3.13.7、torch 2.14.0、torchvision 0.29.0、NumPy 2.3.5、OpenCV 5.0.0.93、protobuf 5.29.6。沒有直接安裝上游不適合本機的舊requirements.txt。

PASS：三個主程式--help、五類隨機模型CPU前向、CPU NMS、合成ComputeLoss／反向（optimizer更新0次）、pip check、既有套件版本未變、官方來源逐檔雜湊。MPS沙箱外可用；原始模型直接移到MPS會因CPU網格快取失敗，驗證程式明確搬移快取後MPS前向PASS。此有限測試不等於官方訓練程式已支援MPS，select_device仍只有CPU/CUDA；完整MPS訓練、OTA流程、正式資料、效能及預訓練權重載入未驗證。未下載權重、未開始正式訓練。

完整說明docs/YOLOV7_ENVIRONMENT.md；實測版本configs/requirements-macos-py313.txt；重測src/check_yolov7_environment.py；稽核reports/private/S4_2026-10-25_environment_v1/。.gitignore新增/vendor/yolov7/，未暫存／提交／推送。舊專案、原圖、800張切分、CVAT與Docker不變；沒有新增審圖。

下一步仍先確認人員及正式標註／覆核、CVAT Tasks／Jobs與上傳安排。標框完成並驗收後，另確認訓練裝置、參數與預訓練權重；本次環境授權不代表上述工作已開始。下方「未下載／未安裝YOLOv7」等為歷史狀態。

## 最新圖片目錄｜2026-10-25，800張已複製並全量驗收

使用者明確同意複製圖片並保留原圖，已依正式切分v1完成實體目錄：

- `data/datasets/simpsons800_split_v1/images/train/`：560張（504正例＋56負例）。
- `data/datasets/simpsons800_split_v1/images/val/`：120張（108正例＋12負例）。
- `data/datasets/simpsons800_split_v1/images/test/`：120張（108正例＋12負例）。

保留原檔名，原圖仍在data/candidates/jerrymo且內容不變；沒有建立標註TXT或CVAT任務。新副本共45,591,202 bytes。切分清單仍以`reports/private/S2_2026-10-25_split_v1/split800_excel.csv`為準，原path欄位保留來源追溯；實際副本位置見`reports/private/S2_2026-10-25_materialized_v1/copy_manifest_excel.csv`的destination_path。

PASS：乾跑800張來源雜湊吻合且目的無衝突，正式複製後800組來源／副本逐檔SHA-256一致，560／120／120張、三集合互斥、沒有額外或遺漏檔案、不是符號或硬連結；753個保護組／754個已知場景組不跨集合，1194／2393及781／1129仍各自在train，17張受限圖片未進test。獨立驗收及同內容重跑均通過，重跑新增複製0張，沒有覆寫。audit.json、REPORT.md及copy_images.py在同一私密紀錄目錄；程式預設乾跑不建立圖片或稽核產物，--write才建立或驗證同內容，異內容停止。

沒有新增審圖或重判角色，僅檔案核驗與重算既有800筆。Homer／Marge／Bart／Lisa／Maggie仍428／225／288／219／88，任一720、至少兩位285、五位全部41，已知身份／同框隊列待處理0／0；累計來源2469張，歷史全量數字未重新審查訂正。圖片內容品質、未知場景關聯及人工框線等原有未驗證事項不因本次複製解除。

下一步先確認三位標註人員、560／120／120工作量與覆核安排，再另行核准CVAT Tasks／Jobs及上傳；第4人角色尚未定案。舊專案、原圖、既有清單與前版產物不變；未安裝、操作Docker／CVAT、上傳或Git暫存／提交／推送。下方「尚未分目錄」等敘述為歷史狀態。

## 最新正式切分｜2026-10-25，70／15／15已執行，560／120／120張

使用者明確回覆「比例OK，直接進行資料切分」，並指示先跳過共同試標。已依場景分組v2的753個切分保護組完成集合指派，不再只是比例提案。最新正式清單為`reports/private/S2_2026-10-25_split_v1/split800_excel.csv`，各集合清單為同目錄train_excel.csv、val_excel.csv、test_excel.csv；統計split_summary_excel.csv、說明REPORT.md、稽核audit.json、重現程式build_split.py。原圖仍位於原路徑，未複製或移動；歷史scene_grouping_v2的split=unassigned保持原樣，最新集合以本次清單為準。

| 集合 | 圖片 | 正例／任一確認主角 | 負例 | Homer | Marge | Bart | Lisa | Maggie | 至少兩位 | 五位全部 |
|---|---|---|---|---|---|---|---|---|---|---|
| train | 560 | 504 | 56 | 300 | 157 | 202 | 153 | 62 | 199 | 29 |
| val | 120 | 108 | 12 | 64 | 34 | 43 | 33 | 13 | 43 | 6 |
| test | 120 | 108 | 12 | 64 | 34 | 43 | 33 | 13 | 43 | 6 |
| 合計 | 800 | 720 | 80 | 428 | 225 | 288 | 219 | 88 | 285 | 41 |

方法為固定種子20261025，整組分配並在24個候選及等大小同正負群組交換中平衡既有角色／同框分布，沒有依模型評分挑測試集。原有excluded_policy欄位值完整保留，不把排除標註解讀為確認非主角。

驗收PASS：800張來源SHA-256全部吻合；三集合聯集完整、ID／內容唯一、互斥；753個保護組及754個初步場景組皆不跨集合；1194／2393在train、781／1129在train。17張AI試做及相關場景為train 13張、val 4張、test 0張。正負配額精確達成，非split欄位均與來源相同，5份CSV BOM、來源／程式／產物雜湊、獨立核對與同內容重跑通過。build_split.py預設乾跑不寫清單，--write只建立或驗證同內容，禁止異內容覆寫。

沒有新增審圖，僅重算上述800筆；角色圖片數可重疊，非框數，已知身份／同框隊列待處理0／0。累計去重來源2469張，歷史全量角色712／424／504／408／234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。本次切分不等於全量品質驗收：未知場景關聯、80負例現行規則與兩張替換圖驗收、全解析度身份／品質、正式人工框線、YOLO實際匯出仍未驗證，不能宣稱已保證零洩漏。若後續確認跨集合場景關聯，須建立新版本並在訓練前重新驗收。

下一步先討論並確認三位各負責一個集合的具體人員、標註／覆核與工作量（560／120／120不平均），再另行核准CVAT Tasks／Jobs與圖片上傳。第4人角色尚未定案。共同試標先跳過；若恢復，從train及相關場景選圖，避免test參與規則練習或調參。現有CVAT Project #2與五類不變，尚無Tasks／Jobs。未安裝、操作Docker／CVAT、上傳、修改舊專案或原圖、Git暫存／提交／推送。下方「正式比例未確認」「未切分」等為歷史狀態。

## 最新CVAT設定｜2026-10-25，YOLOv7_Simpsons Project #2已建立

使用者明確授權建立Project並設定五個角色類別，登入後已在既有本機CVAT建立新Project：`http://localhost:8080/projects/2`。建立前清單僅有Overhead Person Detection Practice，未修改該既有專案。本次為獨立核准的專案容器設定，不代表S2正式切分或S3分工、任務與標註已完成。

| 最終YOLO ID | CVAT類別名稱 | 本機CVAT內部類別ID |
|---|---|---|
| 0 | homer_simpson | 3 |
| 1 | marge_simpson | 4 |
| 2 | bart_simpson | 5 |
| 3 | lisa_simpson | 6 |
| 4 | maggie_simpson | 7 |

五類皆為rectangle（矩形框）、無額外屬性，順序及名稱與既有規範一致；建立後讀回Raw設定核對通過。內部ID 3～7不可直接寫入YOLO標註；最終YOLO ID依名稱對應0～4。此為固定目標對照，首次實際匯出時仍須核對obj.names／資料集YAML與標註class_id；本次沒有Task或資料集，匯出端到端驗證列為未驗證，不宣稱已通過。

私密建立紀錄：`reports/private/S3_2026-10-25_cvat_project_v1/project_audit.json`及同目錄`project_created.jpg`。驗收：Project名稱、五類名稱／順序／矩形類型、無額外屬性及No tasks found均PASS；沒有建立Tasks／Jobs、上傳圖片、分派人員、修改原圖或舊專案，沒有安裝、Docker操作或Git暫存／提交／推送。本次沒有新增審圖。

下一步仍先提出三位共同手動試標的目的、選圖、差異對齊與驗收方案，經使用者確認後再安排。場景分組v2與800張split=unassigned不變；正式比例、第4人角色、交叉覆核及Tasks／Jobs另行確認。下方「CVAT尚未建立」等舊記錄僅為歷史狀態。

## 最新場景核准｜2026-10-25，781／1129保守同切分保護組，待處理0

使用者引用781／1129完整問題並明確回覆「同意 ！！」，核准兩張保守同切分保護組LG_0781，日後不得跨集合。scene_group_id仍為SG_0781與SG_1129分開；不宣稱已確認同一連續場景，不需要為此反覆等待身份證明。此項保守處置已結案，未藉此宣稱全部場景真值或零洩漏已證明。

最新入口`reports/private/S1_2026-10-25_scene_grouping_v2/index.html`；同目錄scene_groups800_excel.csv、group_summary_excel.csv、pair_reviews_excel.csv、pending_pairs_excel.csv（標頭保留、0筆）、external_relations_excel.csv、protection_approval_excel.csv、audit.json、record_approval.py。v1與90張支援圖原狀保留，v2直接連結既有證據，不重複複製原圖或支援圖。最新流程狀態以v2為準，下方1對待確認為歷史。

800張仍有754個初步場景群組（44個多圖群組涵蓋90張、710個單張群組）及753個切分保護組；781／1129的requires_user_scene_confirmation=False，pending_user_pairs=0。1194／2393同組及既有18筆關聯保留。AI試做15張及相關場景共17張仍exclude_from_final_test=True，未來共同試標及相關場景亦須排除最終測試集。全部split=unassigned，沒有正式集合、比例或任務。

本次只記錄核准，新增審圖0張。核准配對2張沿既有確認角色Homer/Marge/Bart/Lisa/Maggie為0/1/1/2/0，任一2、至少兩位2、五位全部0，已知身份／同框待處理0，場景保護待辦0。本輪先前800張去重場景篩查角色仍428/225/288/219/88，任一720、至少兩位285、五位全部41，已知身份／同框待處理0／0；沒有重新審圖或重判角色，未改原800張選集。角色圖片數可重疊，不是框數。

累計去重來源2469張、新增來源0；歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正，不能與本輪已結案範圍混用。單張群組僅表示未發現連結，全量品質／身份、80負例現行規則驗收、兩張新補圖驗收及正式框線品質仍未由本次核准完成。

PASS：800筆完整唯一、754／753群組不變、僅781／1129人工確認旗標改變且保護同組、其餘欄位不變、待處理0、17張測試排除限制保留、6份CSV BOM、801圖片與全部頁面連結、來源／產物SHA-256、乾跑與同內容重跑。record_approval.py預設乾跑不寫產物，--write僅建立或驗證同內容，異內容禁止覆寫。v1、原圖、舊專案及前批產物不變；未安裝、下載、操作Docker／CVAT、上傳或Git暫存／提交／推送。

下一步提出三位共同手動試標具體方案，先確認數量、開發場景、差異對齊與覆核方式再安排；尚未挑圖、指派姓名或建立CVAT任務。正式切分比例、第4人角色、交叉覆核及CVAT仍另確認。本次只核准781／1129保守處置，不推定為後續操作的概括授權。

## 最新場景分組｜2026-10-25，800張草案完成，1對場景關聯待確認

使用者同意全800張場景分組方案，本輪已執行來源核驗、近似候選搜尋、全量縮圖篩查及原圖對照，未執行正式切分。最新入口`reports/private/S1_2026-10-25_scene_grouping_v1/index.html`。主產物：scene_groups800_excel.csv、group_summary_excel.csv、pair_reviews_excel.csv、pending_pairs_excel.csv、external_relations_excel.csv及audit.json；程式prepare_review.py、render_evidence.py、build_groups.py；人工身份決策仍以最後9張結案目錄的完整41筆為準。

800張來源大小／尺寸／SHA-256及內容唯一通過，720正例＋80負例不變。12,067組候選經SIFT幾何比對；Codex逐格查看20張縮圖頁涵蓋800張、65組強候選配對、202組補充配對縮圖，以及55組原始像素對照。46組強候選具同場景／近似畫面證據，18組拒絕連結（含字幕誤配），1組待使用者確認；補充202組未增加同組連結，其他低覆蓋分數不等於已視覺證明不同場景。

初步場景群組754個：44個多圖群組（42個雙圖、2個三圖，涵蓋90張）及710個單張群組。單張只表示本輪未發現同組連結，不代表已證明獨立場景。保留既有18筆關聯，其中8筆兩端在選集、10筆涉及未入選來源；1194／2393同組，1173／1818等外部關聯保留。新群組為Codex視覺覆核草案，不冒稱使用者逐組核准或零洩漏保證。

唯一待確認781／1129：都在棕色沙發前，但缺少充分獨特場景／連續鏡頭證據。scene_group_id暫保留SG_0781、SG_1129分開；leakage_group_id保守同為LG_0781，並標requires_user_scene_confirmation=True；共753個提議切分保護組。建議使用者接受保守同切分保護組，不把它說成已確認同場景，確認前不能繞過此關聯跨集合。

AI試做15張及已知相關場景共17張標exclude_from_final_test=True，新增傳播1193、1270。共同手動試標尚未挑圖，未來相關場景也須排除最終測試集。全部800張split仍unassigned，未指定比例、人員、CVAT任務或開始正式標註。

本輪場景篩查去重800張，角色沿v3加已核准41筆身份決策：Homer/Marge/Bart/Lisa/Maggie為428/225/288/219/88，任一720、至少兩位285、五位全部41，已知身份／同框待處理0／0；另外場景關聯待確認1對、2張。這是縮圖全量場景篩查與局部原圖對照，不是800張全解析度身份／品質或框線驗收，未新增身份判讀。累計去重來源2469張、新增來源0；歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖數可重疊，不是框數。

PASS：800唯一完整歸組、群組大小一致、46連結與既有關聯不跨群、1194／2393、781／1129保守保護、17張開發場景限制傳播、5份CSV BOM、801個圖片引用及全部頁面連結、來源／產物及90張支援圖雜湊、build_groups同內容重跑、render_evidence同內容重現。FAIL項目0；781／1129場景身份待確認，完整無洩漏保證及正式切分未驗證。原圖、舊專案、800張選集與前批產物不變；未安裝、下載、Docker／CVAT操作、上傳或Git暫存／提交／推送。新資料產物與清單位於Git忽略的reports/private。

重現順序：專案根目錄執行本目錄prepare_review.py、render_evidence.py、build_groups.py，均預設乾跑不寫產物；--write建立或驗證同內容，異內容禁止覆寫。prepare建立scan與全量／強候選縮圖，review_decisions.json固定本輪視覺判讀，render_evidence重現補充與原像素對照，build_groups合併證據產生草案與稽核。不能將重新運算誤當成重新視覺審圖。

下一步先確認781／1129的保守切分保護建議並驗收群組草案，再提出三位共同手動試標具體方案。原圖品質、80張負例與兩張新補圖驗收仍須後續安排；正式切分比例、姓名、第4人角色、交叉覆核及CVAT另確認。

## 最新結案｜2026-10-25，41張身份／18張同框疑義處置全部完成

使用者對合併最後9張建議回覆「全部同意」。1870、1889、2193、2206、2216、2339、2368、2370、2432指定疑義部分均依v0.4不新增標註，其他已確認主角正常標註，圖片保留決定不變。已知隊列41／41張全部核准處置，原18張同框疑義亦全數處置，身份／同框待處理0／0。此歸零只指本次已知疑義隊列，不宣稱800張每個人物已完成全量品質驗收，亦不是所有排除片段都辨識出真實身份。

唯一最新疑義結案入口`reports/private/S1_2026-10-25_identity_review_final9/human_decisions_v1/index.html`；同目錄有decisions9_excel.csv、decisions41_excel.csv、review_queue41_status_excel.csv、audit.json、record_decisions.py。完整41張決定為四批8張＋最後9張，前批與原提案保留歷史。新增確認角色只有94 Maggie、302 Lisa、925牆照Lisa、1046 Homer特殊造型；925另一小相框人物不標，917既有Bart／Lisa照片及1383既有Lisa照片仍各自標註。所有其他證據不足的指定片段依規範排除，不等於確認非主角，不宣稱YOLO會自動忽略未標區域。

本次僅記錄使用者決定，新增審圖0張。末組去重9張Homer/Marge/Bart/Lisa/Maggie為5/3/2/6/4，任一9、至少兩位6、五位全部0、身份／同框待處理0。本輪累計去重41張為22/17/19/22/7，任一41、至少兩位24、五位全部1、身份／同框待處理0。角色圖片數可重疊，不是框數。

原v3加完整41張決定後800張有效角色為428/225/288/219/88，任一720、至少兩位285、五位全部41、已知身份／同框待處理0。原選集仍720正例＋80負例，原v3清單沒有覆寫或另建新版，讀取現況須合併本次決策。1194／2393同組同集合要求保留。累計去重來源2469張、新增來源0；歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正，不能與本次結案範圍混用。

PASS：最後9筆與完整41筆決定唯一完整、41筆最新隊列全結案、4項新增角色與925混合處置一致、來源／產物SHA-256、CSV BOM、9原圖連結、乾跑及同內容重跑；異內容禁止覆寫。record_decisions.py預設乾跑不寫產物，--write僅建立或驗證同內容。未新增正式框或匯出，框線品質未驗收；PDF及AI試做維持v0.2歷史版本。原圖、800張選集及前批紀錄未改，未安裝、操作Docker／CVAT、上傳或提交Git。

下一步：提出全800張場景分組具體方案供確認，納入既有關聯、近似候選、人工作證及開發／試標場景限制；本次核准疑義處置不等於授權執行分組、正式切分、共同試標或CVAT任務。全量品質及80張負例依現行規則的驗收仍須後續安排，身份結案不代替上述驗收。

## 最新覆核｜2026-10-25，最後9張合併建議待使用者確認

使用者要求「最後9張一起確認」，不再拆成8＋1。已逐張原圖覆看1870、1889、2193、2206、2216、2339、2368、2370、2432，完整涵蓋剩餘9張身份及3張同框疑義。入口`reports/private/S1_2026-10-25_identity_review_final9/index.html`；同目錄final9_recommendations_excel.csv、audit.json、build_review.py。全部人工決定仍pending，未自行結案。

建議本批指定疑義部分均不新增標註：1870綠裙腿部、1889照片右下小人物、2193左下髮頂、2206照片小嬰兒與未確認片段、2216前景兩個後腦、2339無頭白衫成人、2368左側無頭成人及唱片封面小人物、2370特殊造型肖像及未確認小照、2432疑似已裁出畫面的Bart。其他已確認主角照常標註。2370尖耳長鼻戴帽肖像不能僅靠藍色蝴蝶結確認Maggie；2368不靠唱片名稱或劇情常識補判小人物；2432左緣可見手部與Lisa身體相接，不另推定Bart。不標註是v0.4政策排除，不表示確認非主角。

本批去重覆看9張，既有確認角色Homer/Marge/Bart/Lisa/Maggie為5/3/2/6/4，任一9、至少兩位6、五位全部0、身份待確認9／同框待確認3。本輪身份覆核累計去重41張（前四批核准決定加本批既有確認）為22/17/19/22/7，任一41、至少兩位24、五位全部1，身份待確認9／同框待確認3。隊列41張現已全部覆看，但已結案仍32張；不得將已看41張稱為已結案41張。

800張有效角色仍428/225/288/219/88，任一720、至少兩位285、五位全部41、身份9／同框3（原v3加前四批決定，未覆寫選集）。720正例＋80負例、1194／2393同組同集合要求不變。累計去重來源2469張、新增來源0；歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：9筆唯一完整、與前32張無重複、來源SHA-256／大小、CSV BOM、9張原圖與前批連結、產物雜湊、乾跑及同內容重跑；異內容禁止覆寫。build_review.py預設乾跑不寫產物，--write僅建立或驗證同內容。原圖、800張選集及前批紀錄未變；未產生正式框、分組、切分或CVAT任務，未安裝、操作Docker、上傳或Git提交。下一步等待最後9張一併同意或逐張修正後另版結案；之後先整理疑義總結，再提出全量場景分組方案供確認，不直接執行分組或正式切分。

## 最新結案｜2026-10-25，第四批8張已核准，累計32張結案

使用者對第四批完整建議回覆「同意」。1273右下蝴蝶結頭部片段、1346右下手掌、1380裁切牆照、1383右上藍衣嬰兒身體、1797舊紀錄疑似Marge小照、1836臂側小頭、1860前景巨人、1864左側無頭成人均依v0.4不新增標註；其他已確認主角照常標註，1383左上已確認Lisa照片仍標。圖片保留決定不變，不標註是政策排除，不等於確認非主角。

最新入口`reports/private/S1_2026-10-25_identity_review_batch4/human_decisions_v1/index.html`；同目錄decisions8_excel.csv、decisions32_excel.csv、review_queue41_status_excel.csv、audit.json、record_decisions.py。8筆本批及32筆累計決定完整，41筆隊列現剩9張身份／3張同框疑義。原提案及前批產物維持歷史，不再將本批解讀為pending。身份片段決策結案不等於正式框線品質驗收，未實際畫框或匯出。

本次只記錄使用者決定，新增審圖0張。本組去重8張Homer/Marge/Bart/Lisa/Maggie為6/4/3/5/0，任一8、至少兩位5、五位全部0、身份／同框待確認0。本輪累計去重32張為17/14/17/16/3，任一32、至少兩位18、五位全部1，已看32張內疑義全結案；其餘9張本次未新增審圖。

原v3加四批決定後800張有效角色仍428/225/288/219/88，任一720、至少兩位285、五位全部41，身份9／同框3；未覆寫原800張選集。720正例＋80負例、1194／2393同組同集合要求不變。累計去重來源2469張、新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：8與32筆核准決定唯一完整、41筆最新隊列與9／3剩餘、CSV BOM、來源／產物SHA-256、8原圖連結、乾跑及同內容重跑；異內容禁止覆寫。本批record_decisions.py預設乾跑不寫產物，--write只建立或驗證同內容。原圖、800張選集及前三批紀錄未改；未安裝、操作Docker／CVAT、上傳或Git提交。下一步按逐批授權覆核第五批8張及末批1張，提供標註／不標註建議後再確認；場景分組、共同試標、正式切分與CVAT仍另確認。

## 最新覆核｜2026-10-25，第四批8張建議待使用者確認

使用者要求繼續第四批；已逐張原圖覆看1273、1346、1380、1383、1797、1836、1860、1864。入口`reports/private/S1_2026-10-25_identity_review_batch4/index.html`；同目錄batch8_recommendations_excel.csv、audit.json、build_review.py。全部human_identity_decision仍pending，未自行結案。

本批明確建議指定疑義部分均不標註：1273右下蝴蝶結與頭部邊緣、1346右下手掌、1380頂端牆照片段、1383右上藍衣嬰兒身體、1797舊紀錄疑似Marge小照、1836臂側小頭、1860前景巨人、1864左側無頭成人。其他已確認主角照常標註，1383原確認左上照片Lisa仍標。1797左側為拱門後廚房／窗簾區，本圖未見可可靠辨識Marge的相片人物，不能沿用舊文字新增框。不標註是v0.4政策排除，不表示確認非主角或整圖不標。

本批去重8張Homer/Marge/Bart/Lisa/Maggie為6/4/3/5/0，任一8、至少兩位5、五位全部0、身份待確認8／同框待確認3。本輪身份覆核累計去重32張（前三批決定加本批既有確認數）為17/14/17/16/3，任一32、至少兩位18、五位全部1，已覆看範圍身份待確認8／同框待確認3；已結案仍24／41。其餘9張本次未新增審圖。

整體仍剩17張身份／6張同框疑義；800張有效角色428/225/288/219/88，任一720、至少兩位285、五位全部41（v3加前三批決策，未覆寫選集）。720正例＋80負例、1194／2393同組同集合要求不變。累計去重來源2469張、新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：第四批8筆唯一與順序、與已結案24張無重複、8張來源SHA-256／大小、CSV BOM、原圖與前批連結、產物雜湊、乾跑及同內容重跑；異內容禁止覆寫。本批build_review.py預設乾跑不寫產物，--write只建立或驗證同內容。原圖、800張選集、前三批提案／結案產物均未改；未產生正式框、分組、切分或CVAT任務，未安裝、操作Docker、上傳或提交Git。下一步等待第四批「全部同意」或逐張修正，再另版記錄，不提前扣除本批疑義。

## 最新結案｜2026-10-25，第三批8張已核准，累計24張結案

使用者對第三批完整建議回覆「同意」。917右上相框衣物片段不標，原已確認中央照片Bart／Lisa各自標註；925左側牆照標註Lisa、右邊小相框人物不標；1046標註Homer特殊造型；998前景手掌、1010左下髮頂、1013右緣手掌、1115前景腿部、1176右下綠裙手臂不標。其他已確認主角照常標註，圖片保留決定不變；不標註仍是v0.4政策排除，不等於確認非主角。

最新入口`reports/private/S1_2026-10-25_identity_review_batch3/human_decisions_v1/index.html`；同目錄有decisions8_excel.csv、decisions24_excel.csv、review_queue41_status_excel.csv、audit.json、record_decisions.py。第三批8筆與累計24筆核准決定完整，41筆隊列現剩17張身份／6張同框疑義。前批與本批原提案保留歷史，最新流程狀態以本版為準。尚未實際畫框或正式匯出，不表示框線品質已驗收。

本次只記錄使用者決定，新增審圖0張。本組8張Homer/Marge/Bart/Lisa/Maggie更新為6/2/5/4/1，任一8、至少兩位5、五位全部0、身份／同框待確認0。本輪累計去重24張更新為11/10/14/11/3，任一24、至少兩位13、五位全部1，已看24張內疑義全部結案；其餘17張本次未新增審圖。

原v3加三批核准決定後800張有效角色為428/225/288/219/88，任一720、至少兩位285、五位全部41、身份17／同框6；未覆寫原800張清單。720正例＋80負例及1194／2393同組同集合要求不變。累計去重來源2469張、新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：8與24筆決定唯一完整、925同圖標註／不標註分別記錄、1046類別、41筆隊列與17／6剩餘、來源／產物SHA-256、CSV BOM、8張原圖連結、乾跑與同內容重跑；異內容禁止覆寫。record_decisions.py預設乾跑不寫產物，--write僅建立或驗證同內容。原圖、800張選集及前批版本不變；未安裝、操作Docker／CVAT、上傳或Git提交。下一步依逐批授權整理第四批8張，提供明確標註／不標註建議，不自行結案；全量場景分組、共同試標、正式切分及CVAT另確認。

## 最新覆核｜2026-10-25，第三批8張建議待使用者確認

使用者要求繼續第三批；已原圖覆看917、925、998、1010、1013、1046、1115、1176。入口`reports/private/S1_2026-10-25_identity_review_batch3/index.html`；同目錄batch8_recommendations_excel.csv、audit.json、build_review.py。所有人工決定仍pending，原圖、v3選集及前兩批提案／結案產物維持原狀。

明確建議：917右上只露衣物相框片段不標，既有中央照片Bart與Lisa各標；925最左牆照新增Lisa標註，右邊較小相框人物不標；998前景手掌、1010左下髮頂、1013右緣手掌、1115前景腿部、1176右下綠裙手臂均不標；1046成人依可見面部組合建議標註Homer特殊造型，含可見穿戴高帽、假髮鬍鬚及衣服，不刻意包入長棍包袱。以上均待使用者確認，不提前增列角色或解除疑義。

本批去重8張，沿用已確認角色Homer/Marge/Bart/Lisa/Maggie為5/2/5/3/1，任一8、至少兩位5、五位全部0、身份待確認8／同框待確認3。本輪身份覆核累計去重24張（前兩批核准決策加本批原欄位）為10/10/14/10/3，任一24、至少兩位13、五位全部1，已看範圍身份待確認8／同框待確認3；已結案仍16／41張。其餘17張本次未新增審圖。

整體剩25張身份／9張同框疑義；800張有效角色仍427/225/288/218/88、任一720、至少兩位285、五位全部41，正負720＋80不變。這些有效統計為v3加前兩批決定，未覆寫原選集。1194／2393同組同集合要求保留。累計去重來源2469張、新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：第三批8筆唯一及順序、與已結案16張無重複、8張來源SHA-256／大小、CSV BOM、原圖及前批連結、產物雜湊、乾跑與同內容重跑；異內容禁止覆寫。本批build_review.py預設乾跑不寫產物，--write僅建立或驗證同內容。沒有新標框、場景分組、切分或CVAT任務，未安裝、操作Docker、上傳或Git提交。下一步等待本批「全部同意」或逐張修正，再另版記錄，不自行結案。

## 最新結案｜2026-10-25，第二批8張已核准，累計16張結案

使用者對第二批完整8張建議回覆「同意」。403、480、494、495、530、639、781、865的指定疑義片段全部依v0.4不標註，其他已確認主角照常標註；不標註是證據不足的政策排除，不是確認非主角。圖片保留決定不變，沒有產生正式框或匯出。下方第二批待確認文字為歷史狀態。

最新入口`reports/private/S1_2026-10-25_identity_review_batch2/human_decisions_v1/index.html`；同目錄有decisions8_excel.csv、decisions16_excel.csv、review_queue41_status_excel.csv、audit.json、record_decisions.py。8筆本批決定、16筆累計決定與41筆最新隊列一致；首批結果完整保留，當前隊列以本版為準。累計結案16／41，剩25張身份疑義、9張同框疑義（同框疑義仍包含於身份隊列），不是還剩33／13。

本次只記錄既有原圖覆核結果的人工決定，新增審圖0張。本組8張Homer/Marge/Bart/Lisa/Maggie為1/5/5/3/1，任一8、至少兩位4、五位全部0，身份／同框待確認0。本輪累計去重16張為5/8/9/7/2，任一16、至少兩位8、五位全部1，已覆看16張內疑義均結案。其餘25張本次未新增審圖。

800張有效統計為427/225/288/218/88，任一720、至少兩位285、五位全部41、身份25／同框9；依原v3加兩批決定計算，未改寫選集。720正例＋80負例、1194／2393同組同集合要求不變。累計去重來源2469張、新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：8筆及16筆決定唯一完整、41筆流程狀態與25／9剩餘、來源／產物SHA-256、CSV BOM、8張原圖連結、乾跑與同內容重跑；異內容禁止覆寫。record_decisions.py預設乾跑不寫產物，--write僅建立或核對同內容。原圖、800張選集、首批及第二批原提案均原狀保留；未安裝、操作Docker／CVAT、上傳或提交Git。下一步依逐批授權整理第三批8張並提供明確標註／不標註建議，未自行結案；場景分組、共同試標、正式切分及CVAT仍另確認。

## 最新覆核｜2026-10-25，第二批8張明確建議待使用者確認

使用者要求「繼續」，依v0.4處理第二批8張403、480、494、495、530、639、781、865，已逐張覆看原圖。入口`reports/private/S1_2026-10-25_identity_review_batch2/index.html`；同目錄batch8_recommendations_excel.csv、audit.json、build_review.py。首批8張結案版本保持原狀，第二批全部human_identity_decision仍pending；此次不自行結案或製作標框。

本批建議：403右緣手掌、480車內局部人物、494無頭綠裙成人、495右緣手掌、530兩個星形頭頂／後腦、639右緣部分眼鼻人物、781左側白衫藍褲人物片段、865左緣手掌與極小臉部，均因證據不足建議不標註指定疑義部分；其他既有確認主角照常標註。639原紀錄疑似藍髮不能直接採用，藍色塊與背景灌木相連；不能據此確認Marge。不標註是政策排除，不表示確認非主角，更不代表整張圖不標註或替換。等待使用者同意或逐張修正後才另版記錄。

本批去重原圖覆看8張，依現有確認角色Homer/Marge/Bart/Lisa/Maggie為1/5/5/3/1，任一8、至少兩位4、五位全部0，身份待確認8／同框待確認4。這一輪身份覆核累計去重16張（首批決定加第二批既有確認數）為5/8/9/7/2，任一16、至少兩位8、五位全部1，已看範圍身份待確認8／同框待確認4；不是已結案16張。其餘25張本輪未新增審圖。

整體仍已結案8／41張，剩33張身份／13張同框疑義；800張有效確認數維持427/225/288/218/88，任一720、至少兩位285、五位全部41（v3加首批決策，未改寫選集）。原v3仍720正例＋80負例，1194／2393同組同集合要求不變。累計去重來源仍2469張、新增來源0，歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正。角色圖片數可重疊，不是框數。

PASS：第二批8筆順序與唯一性、與首批無重疊、來源SHA-256與大小、8筆CSV BOM、原圖與首批連結、產物雜湊、乾跑及同內容重跑。重現：本批build_review.py預設乾跑不寫產物，--write僅建立或核對同內容，異內容禁止覆寫。原圖、800張選集與首批產物雜湊未變；未新增正式框、分組、切分、CVAT任務，未操作Docker、安裝、上傳或提交Git。下一步等待第二批「全部同意」或逐張標註／不標註修正，未獲確認前不得自行記為已結案。

## 最新結案｜2026-10-25，證據不足不標註規則與首批8張已核准

使用者指出反覆待確認無法結案，要求明確建議標註／不標註，並對完整新規則及首批8張決定表回覆「同意」。現行規則更新為v0.4：能依可見特徵可靠辨識角色且定位者標註；僅有手掌、髮尖、無頭身體或不可可靠辨識的特殊造型等，經本輪覆核決定證據不足者，記錄理由後依規範排除標註並結案。排除不等於確認非主角；其他可辨識主角照常標註，整張圖不因這些已結案片段暫緩匯出。三集合須一致使用，報告須說明不可辨識片段排除的資料集限制；不宣稱YOLO會自動忽略未標區域。

此規則取代歷史v0.3「身份片段未確認即暫緩整圖匯出」的處置；其餘固定ID、緊貼可見範圍、遮擋裁切、照片／電視／鏡面、小目標與品質／格式驗收維持。本次只將已覆核且獲同意的8張結案，不把新規則自動套用到未覆核33張。

首批決定：94疑義人物標註Maggie；302右側特殊造型標註Lisa；26左側無頭人物、27左緣片段、170異形嬰兒、213左下髮尖、244右下手臂、294白袖手掌不標註。全部是疑義片段處置，圖片保留決定及其他已確認角色不變。入口`reports/private/S1_2026-10-25_identity_review_batch1/human_decisions_v1/index.html`，同目錄decisions8_excel.csv、review_queue41_status_excel.csv、audit.json、record_decisions.py。先前覆核頁及v3清單保留歷史，讀取現況須合併本次決定，不再將首批8張解讀為pending。PDF及AI試做v0.2未改版。

原41張身份疑義已結案8張，剩33張；原18張同框疑義已結案5張，剩13張，均仍包含於身份疑義隊列。沒有正式畫框或匯出，不代表框線品質已驗收；尚未場景分組、共同試標或正式切分，未建立CVAT任務。

本次僅記錄已看圖片的使用者決定，新增審圖0張。本組8張依決定更新Homer/Marge/Bart/Lisa/Maggie為4/3/4/4/1，任一8、至少兩位4、五位全部1、身份／同框待處理0。v3加本次決定的800張有效統計為427/225/288/218/88，任一720、至少兩位285、五位全部41、身份33／同框13；這是決策疊加統計，沒有覆寫或另建800張選集，原v3的427/225/288/217/87及41／18仍為歷史欄位。正負例仍720＋80＝800。角色圖片數可重疊，不是框數。

累計去重來源仍2469，新增來源0；歷史全量712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68未全量重審訂正，不以本次局部決定冒充全量重算。

PASS：8筆決定及類別、41筆流程狀態與33待處理、剩餘同框13、來源／產物SHA-256、CSV BOM、8個原圖連結、乾跑及同內容重跑，異內容禁止覆寫。record_decisions.py預設乾跑，不寫產物；--write僅建立或驗證同內容。原圖、選集及原覆核產物不變；未安裝、操作Docker／CVAT、上傳或提交Git。下一步整理第二批8張的原圖及明確標註／不標註建議，逐批確認；不自行將後續圖片結案。

## 最新覆核｜2026-10-25，身份疑義首批8張建議待人工確認

使用者明確同意開始疑義處理，並要求同時提供Codex判讀與建議。此次授權是整理疑義去重清單及首批原圖覆核，不重做43張收錄投票，不授權全量場景分組、共同試標、正式切分或CVAT任務。下方較早「疑義流程尚未核准」為歷史狀態。

核對最新v3：41張身份疑義包含全部18張同框疑義，去重聯集41張。首批依ID排序26、27、94、170、213、244、294、302，均已覆看原圖。入口`reports/private/S1_2026-10-25_identity_review_batch1/index.html`；同目錄有review_queue41_excel.csv、batch8_recommendations_excel.csv、audit.json、build_review.py。完整隊列41張；其餘33張本輪只整理既有紀錄，未新增審圖。

Codex建議：94傾向Maggie、302傾向Lisa特殊造型，均待人工確認；26無頭成人、27左緣微小片段、170異形嬰兒、213髮尖、244右下手臂、294白袖手掌，目前證據不足，建議暫緩身份結案。所有human_identity_decision保持pending，不能將建議當成使用者決定，不能把未確認片段視為已確認非目標；疑義未結案的圖片暫緩正式匯出。

本批原圖覆看去重8張，沿用v3已確認角色口徑Homer/Marge/Bart/Lisa/Maggie為4/3/4/3/0，任一8、至少兩位3、五位全部0、身份8／同框5；未將本輪建議計入確認數。完整41張隊列僅重算既有紀錄：21/17/19/20/6，任一41、至少兩位23、五位全部0、身份41／同框18。角色圖片數可重疊，不是框數。

累計去重來源仍2469張，新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68，未全量重審訂正。選集v3仍720正例＋80負例＝800，角色427/225/288/217/87、任一720、至少兩位284、五位全部40、身份41／同框18。1194／2393同組同集合要求維持。

PASS：41張來源SHA-256與大小、41／18去重範圍、首批ID順序、41及8筆CSV BOM、8個原圖連結、產物與清單雜湊、乾跑與同內容重跑；異內容禁止覆寫，路徑限制在本專案且拒絕符號連結。重現：專案根目錄執行本批build_review.py預設乾跑，--write建立或驗證同內容。乾跑不寫資料或稽核檔；寫入模式才輸出本批四份產物。人工身份及框線品質仍未驗證，未產生任何標註框或改動原圖／選集。

下一步等待使用者對首批8張回覆「同意建議／修正身份與理由／待議」，再依授權範圍記錄新版本。未操作舊專案、Docker／CVAT、安裝、下載、上傳或Git暫存／提交／推送。PDF與AI試做維持v0.2原狀。

## 最新確認｜2026-10-25，統一標框規則與驗收已核准

使用者在本輪完整規則與驗收提案後明確回覆「同意 !!」，確認統一標框規則v0.3及本輪具體說明。現行規則見`docs/ANNOTATION_GUIDELINES.md`最上方核准節；下方2026-10-24「規則待確認」為歷史狀態。

照片／電視／鏡面中身份可辨且框界可靠者也標；小目標不預設固定像素門檻；特殊造型可靠辨識後沿用原類別；遮擋／裁切只框所有可見部位，不補不可見肢體。身份不明片段共同覆核，未結案的圖片暫緩正式匯出，不默默當背景。

本次核准不包含執行疑義覆核、全量場景分組、共同試標、正式切分或建立CVAT任務；下一步先提出前三項具體流程供確認。三集合各1人自行標框方向維持，第4人角色、姓名、比例及交叉覆核未定。選集v3仍720正例＋80負例＝800張，41張身份／18張同框疑義未解除；1194與2393必須同組同集合。PDF v0.2保留歷史草案文字，尚未改版；AI試做維持v0.2參考版。

本次僅記錄政策決策，新增審圖0張，沒有重算角色統計或圖片雜湊；未改原圖、選集、舊專案，未操作Docker／CVAT、安裝、上傳或提交Git。

## 收工交接｜2026-10-24，明日從規範確認接續

今天工作告一段落，停止專案操作；沒有排程或背景續跑。本次只做收工文件整理與既有產物核對，新增審圖0張。下方各次「最新」標題為歷史時點，現況以本節為準。

### 已完成與唯一最新入口

- S0完成，S1選圖草案800張已補齊：720正例＋80負例，負例10%，數量缺口0。不是800個獨立場景，也不是已完成正式標註。
- 最新選集：`reports/private/S1_2026-10-24_selection800_v3/index.html`；完整清單同目錄`selection800_excel.csv`，另有正例720、負例80、場景關聯CSV、audit.json及重現程式。v1/v2原狀保留，不使用舊版當最新。
- 原43張人工收錄決定：41保留、2替換、0收錄待議／未回覆。最終決定總表`reports/private/S1_2026-10-24_discussion5/human_decisions_v1/decisions43_excel.csv`；2450→2393、1328→1194均已落實。原圖保留，兩張新補圖是Codex選入草案，未宣稱小組已逐張驗收。
- 目前Homer/Marge/Bart/Lisa/Maggie圖片數427/225/288/217/87，任一720、至少兩位284、五位全部40；仍有41張額外身份疑義、18張同框疑義。收錄待議歸零不等於身份與框線已驗收。角色圖片數可重疊，不是框數。
- 團隊自行正式標框。分工方向已確認：訓練集、驗證集、測試集各由1人負責。第4人角色、三位姓名、正式集合比例／數量、試標方式與交叉覆核未定；不自行補定。尚未正式分組切分、分派帳號或建立CVAT任務。
- 規則提案：`docs/ANNOTATION_GUIDELINES.md`最新v0.3節。新PDF `output/pdf/五主角辨識與六種標註情境範例_v0.2.pdf`共7頁，第6、7頁加入標框規則，已逐頁渲染檢查；v0.1保留。PDF v0.2與規則草案v0.3是不同文件的版本，均不代表規則已核准。
- AI標框試做維持`annotations/drafts/2026-10-24_ai_pilot_v0.2/`，15張34框，只是參考。ID28 Marge漏腳、Maggie框偏寬、ID115 Homer右界等未產生修框v0.3；使用者改以自行標框，不繼續自動修框或批次匯入。

### 明天順序與確認界線

1. 先讀README、AGENTS、本節、TODO、規範與最新PDF；只讀核對版本、800筆及停止點。不要重做83張回補或43張逐批投票。
2. 先請使用者確認統一標框規則：固定類別ID、緊貼所有可見部位、裁切／遮擋不補不可見肢體、特殊造型、小目標，以及照片／電視／鏡面可辨識者是否標。身份不明不能默默當負背景；YOLO匯出前要有一致的結案方式。加入PDF的要求不等於同意正式政策。
3. 規則確認後，提出41張身份／18張同框疑義的逐圖處理流程，另核對兩張新補圖的特殊年齡造型；保留圖片不直接推定疑義人物身份。若再剔除須補數並另立選集版本。
4. 提出全量800張場景分組方案、證據及驗收，說明後取得確認再執行；近似線索不能當完整群組真值。1194與2393必須同組同集合；1173／1818未入選但關聯需保留。試做及未來共同試標圖連同相關場景排除最終測試集。
5. 提出三位共同手動試標方案，討論樣本數、邊界差異與覆核標準；確認後才安排。試標只用開發圖片，不預先把圖指定成最終測試集。場景分組完成後才討論正式切分比例／數量與三位責任人；原560/120/120僅歷史提案，不是定案。
6. 規範、群組、試標對齊與正式切分方案獲確認後，再討論各機CVAT一致Labels、匯出／合併與交叉覆核。未獲相應核准不得建立Tasks/Jobs、操作Docker或開始訓練。

### 保護與驗收證據

最新v3已核對800張來源大小／尺寸／SHA-256、內容唯一、720／80與負例原狀、兩次指定替換及其餘欄位、最新41保留決定同步、CSV BOM／原圖連結、乾跑與同內容重跑。既有18項測試曾通過；收工沒有重跑測試，不把它當成本次新測試結果。PDF7頁及雜湊已再次核對。本日圖片檢查口徑各批留在下方日誌與對應audit，不將重看數直接相加；累計去重來源仍2469，新增來源0，歷史全量統計712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258／同框68，未全量重審訂正。

舊YOLO_CVAT唯讀，原圖不動；未安裝、下載、操作Docker/CVAT、上傳、Git暫存／提交／推送。資料、圖片、PDF與私密清單維持Git忽略。每個下一步先說目的、流程、輸出及驗收；新對話的第一輪先核對與提案，不以本交接當成對後續所有操作的概括授權。

## 最新文件｜2026-10-24，辨識／情境PDF加入標框規則

依使用者要求將統一標框規則加入原辨識與六情境範例，交付`output/pdf/五主角辨識與六種標註情境範例_v0.2.pdf`共7頁，原v0.1共5頁保留。前5頁沿用辨識與六情境示例，更新日期、三集合各1人分工方向、負例與規範說明；新增第6頁類別／可見範圍／裁切遮擋／身份／特殊造型、第7頁照片電視鏡面／小目標／疑義／負例／共同試標與驗收。全檔標示討論草案，照片與鏡面等政策仍待確認，不能解讀為規則已核准或正式標註已開始。

製作來源`reports/private/build_reference_pdf_v0.2.py`，使用既有Codex runtime的ReportLab與系統中文字型，不安裝套件；逐圖來源雜湊核對，原圖未修改。禁止覆寫已有PDF，重製需另立版本。來源／產物雜湊與檢查紀錄`reports/private/reference_pdf_v0.2_audit.json`；Poppler渲染至系統暫存，7頁均逐頁視覺檢查，文字抽取、頁碼、字型、內容邊界無溢出／重疊通過。本次文件更新，新增審圖0張，800張v3選集與身份統計不變；未建立框、切分或操作CVAT。

## 最新討論｜2026-10-24，統一標框規則提案待確認

使用者同意接續規範討論，已在`docs/ANNOTATION_GUIDELINES.md`新增v0.3提案，涵蓋固定五類ID、緊貼可見範圍、遮擋／裁切、特殊造型、照片／電視／鏡面、小目標、疑義與負例。不是核准規則，也未開始標框。特別待確認：可辨識的畫中畫／鏡面也標；身份不明片段先共同覆核，不默默當背景，正式YOLO匯出前需結案，不能假設CVAT忽略標記可直接帶入YOLO訓練。

現分工方向是三個集合各1人標框，第4人角色未定；下方四人共同10張與循環覆核僅歷史提案。本次建議三位先用同一小批開發圖片手動試標，數量及姓名待確認；規範及試標方式需使用者確認後才落實。原圖／800張v3草案／CVAT均未改，沒有新增審圖、框或正式切分。下一步先確認規則，後續場景分組及正式切分另按授權範圍執行。

## 最新替換｜2026-10-24，1194取代1328，800張草案v3

使用者同意補替代圖後，Codex原圖確認1194的Homer及幼年Bart頭臉可辨，取代1328。最新版`reports/private/S1_2026-10-24_selection800_v3/index.html`，同目錄有selection800、positive720、negative80、scene_relations四份BOM CSV、audit.json及build_replacement.py。先前2450→2393保留；本次只出1328、入1194，其餘799張原欄位不變，僅版本與最新人工決定欄位更新。歷史v2及原圖保留，負例80CSV與v1逐位元相同。

數量恢復720正例＋80負例＝800，缺口0；H/M/B/L/G圖片數427/225/288/217/87，任一720、至少兩位284、五位全部40、身份疑義41、同框疑義18。原43張決定41保留、2替換、0收錄待議；兩張替換均已落實。2393／1194由Codex選入草案，仍待團隊品質驗收與自行標框；保留圖片不解除額外身份疑義。

**1194與2393同場景、不同眼睛及表情，日後必須同集合，不增加獨立場景數。** 1173是1194同畫面比例版本，未入選，亦記錄關聯。1194與v2全800張以SIFT400／384／ratio0.7仿射3px比對，唯一達門檻為2393，原圖對照確認上述關聯。證據`reports/private/S1_2026-10-24_replacement2_inspection/feature_scan1194.json`及scan1194.py；近似線索不是完整分組或無洩漏保證。正式場景分組尚未完成。

本次候選與原圖比較去重3張（1194、1173、2393），H/M/B/L/G為3/0/3/0/0，任一3、至少兩位3、五位全部0、身份／同框疑義0；1194本次原圖確認，其餘沿既有確認。累計去重來源仍2469，新增來源0；歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68未全量重審訂正。角色圖片數可重疊且不是框數。

PASS：800張來源大小／尺寸／SHA-256與唯一性、720／80、指定替換、799張原欄位、最新41保留決定同步、無收錄待議或替換圖殘留、負例逐位元相同、BOM／連結、乾跑及同內容重跑。專案根目錄執行本版build_replacement.py預設乾跑，加--write建立或驗證同內容，異內容不覆寫。未正式切分、標框、分派帳號或操作CVAT。下一步討論一致框選規則，再完成全量場景分組；三集合各1人標框方向維持。下方為歷史。

## 最新人工決定｜2026-10-24，待議歸零，1328待替換

使用者明確確認302、1046、1860、1889保留；1328替換。5張決定與最新43張總表在`reports/private/S1_2026-10-24_discussion5/human_decisions_v1/`（index.html、decisions5_excel.csv、decisions43_excel.csv、audit.json）。本節與本版總表取代先前5張待議狀態，歷史紀錄保留。原43張現41保留、2替換（2450、1328）、0待議、0未回覆；保留不代表額外身份／同框疑義已解除。

2450已由2393替換；**1328尚未補替代正例，缺口1張**。原圖與歷史v2清單800張原狀，1328不再視為核准保留；扣除後有效草案719正例＋80負例＝799張，尚未產生下一版800張清單。下方「800缺口0、5張待議」為此前歷史。下一步從既有未入選池找1張替代正例，驗證身份、品質、重複及場景關聯後另建版本，再討論一致標框規則與全量場景分組。

本次只記錄決定，新增審圖0張；本組去重5張既有角色H/M/B/L/G仍3/1/1/2/0，任一5、至少兩位2、五位全部0、身份疑義5、同框疑義3。這是原5張範圍統計，非扣除1328後重算。累計去重來源仍2469，歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68未重算。角色圖數可重疊且不是框數。

驗證：5筆回覆一一對應、43筆唯一完整、41保留／2替換／0待議，來源與原圖／產物SHA-256、BOM、連結及同內容重跑通過。三個集合各1人標框方向不變；未正式切分、標框或操作CVAT。下方為歷史。

## 最新隊列｜2026-10-24，5張待議集中覆核

使用者同意接著處理5張待議，已將ID302、1046、1328、1860、1889整理在`reports/private/S1_2026-10-24_discussion5/index.html`，附discussion5_excel.csv與audit.json。保留原回覆「待議」，followup_decision全部pending，逐張列既有疑義與收錄決定重點；未新增身份判讀或自行決定保留／替換。

本次僅整理，新增審圖0張。5張去重角色H/M/B/L/G為3/1/1/2/0，任一5、至少兩位2、五位全部0、身份疑義5、同框疑義3；沿用新版800張角色欄位，不是框數，角色可重疊。累計去重來源仍2469，歷史全量角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68未重算。

新版800張仍720正例＋80負例，2393已取代2450，5張待議仍在草案；不能把保留圖片解讀為疑義人物身份或標框政策已解決。5張與人工決定／新版選集一致、來源／圖片雜湊、BOM、連結、乾跑及同內容重跑核對通過。未正式切分、標框或操作CVAT。下方為歷史。

## 最新替換｜2026-10-24，2393取代2450，恢復800張草案

使用者同意補替代正例後，Codex從既有未入選池選入ID2393（Homer特殊髮型抱Bart，兩者臉部可辨），取代使用者要求替換的2450。新版`reports/private/S1_2026-10-24_selection800_v2/index.html`，同目錄含selection800、positive720、negative80、scene_relations四份BOM CSV、audit.json及build_replacement.py。舊版與原圖原狀保留；新800張只更換2450→2393，其餘799張原有欄位保留（版本欄位更新），負例80份CSV逐位元相同。

恢復720正例＋80負例＝800，正例缺口0。H/M/B/L/G圖片數427/225/287/217/87、任一720、至少兩位283、五位全部40，身份待確認42、同框待確認19。原43張決定仍是37保留、5待議、1替換；替換現已落實，新圖為Codex選入草案，不宣稱使用者已逐張驗收2393。5張待議仍302、1046、1328、1860、1889，不因補數而解除。額外人物身份／框選政策待對齊，未正式標框。

本次新候選2393原圖確認1張：H/M/B/L/G為1/0/1/0/0、任一1、至少兩位1、五位全部0、身份／同框疑義0。原圖與近似比較去重範圍20張，既有角色欄位＋2393訂正統計10/4/13/7/1、任一19、至少兩位11、五位全部1、身份／同框疑義0；不是20張全面身份重判或人工真值。累計去重來源仍2469、來源新增0，歷史全量統計712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68未重算。角色圖片數可重疊且不是框數。

比較295/276、334/311、2342/1389、2398/744、326/259、2386/859、2393/1818、255/123；前幾組多為同畫面裁切／比例版本，不補入。2393的近似1818也未入選；兩張眼睛／嘴型不同，但仍記同場景關聯，日後1818引入需同組。與原800張SIFT400／384比例0.7仿射3px檢查唯一達門檻1012，原圖為不同畫面；另看高內點2188、964、68也不同。證據`reports/private/S1_2026-10-24_replacement1_inspection/`含原圖比較、feature_scan2393.json及scan2393.py。這是近似線索，不保證找出所有同場景，完整場景分組未完成。

PASS：800張來源SHA-256／大小／尺寸、800唯一、只出入指定2張、正負數量／交集、5待議保留、負例逐位元相同、其餘799張欄位核對、BOM與全部連結、乾跑與同內容重跑。重現：專案根目錄執行新版build_replacement.py預設乾跑，加--write建立或驗證同內容；異內容不覆寫。不新增框、不正式切分、不分派帳號或操作CVAT。三集合各1人標框方向不變；下一步處理5待議與框選規則，再全量場景分組。下方為歷史。

## 最新人工決定｜2026-10-24，43張已回覆，2450待替換

最後一批使用者確認：2370、2432保留；2450替換，未提供其他理由。記錄與43張總表在`reports/private/S1_2026-10-24_pending43_batch6/human_decisions_v1/`（index.html、decisions3_excel.csv、decisions43_excel.csv、audit.json、record_decisions.py）。六批43張全部回覆且ID唯一：保留37、待議5（302、1046、1328、1860、1889）、替換1（2450）、未回覆0。

**替代圖尚未選定，需補1張正例。** ID2450不再視為核准保留；原圖與歷史800張清單保留，不破壞舊版稽核。扣除2450後的有效草案為719正例＋80負例＝799張，包含5張待議，不能稱為已驗收799張；尚未產生新版800張選集。下方「800不變／缺口0」是此前歷史。下一步先找替代正例並驗證未入選、身份、品質、重複與場景關聯，另處理5張待議及統一標框規則；不直接切分或建立CVAT任務。

本次只記錄人工決定，新增審圖0張。最後批次去重3張角色H/M/B/L/G仍3/2/0/1/1，任一3、至少兩位2、五位全部0、身份疑義3、同框疑義1。43張既有角色23/18/19/20/6、任一43、至少兩位24、五位全部0、身份43、同框19，僅為覆核原範圍，非扣除2450後重算；保留不解除額外身份／同框疑義。累計去重來源2469，歷史角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正。角色圖片數可重疊且不是框數。

驗證：最後3筆決定及六批43筆完整性、37保留／5待議／1替換、來源及產物雜湊、CSV BOM、原圖連結、乾跑及同內容重跑通過。三個集合各1人標框方向維持；未正式切分、標框或操作CVAT。下方為歷史。

## 最新隊列｜2026-10-24，第六批最後3張

使用者要求繼續最後3張，已列既有清單第41～43筆：ID2370、2432、2450。入口`reports/private/S1_2026-10-24_pending43_batch6/index.html`，同目錄附review3_excel.csv與audit.json。僅列出既有判讀，新增審圖0張；不更動身份判定與800張選集。

本批去重3張，H/M/B/L/G角色圖片數3/2/0/1/1，任一3、至少兩位2、五位全部0、身份疑義3、同框疑義1；角色數可重疊且不是框數。累計人工回覆40／43：保留35、待議5（302、1046、1328、1860、1889）、未回覆3（本批）。本批回覆後仍須處理待議圖及一致標框規則，不能說43張疑義全部解除。

累計去重來源2469，歷史角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正。來源／產物雜湊、43筆唯一及最後3筆位置、BOM、連結、乾跑及同內容重跑通過。800張仍720正例＋80負例；未正式切分、標框或操作CVAT。下方為歷史。

## 最新人工決定｜2026-10-24，第五批7張保留、1889待議

使用者逐張確認ID1864、1870、2193、2206、2216、2339、2368保留；ID1889待議，未提供其他理由。另存`reports/private/S1_2026-10-24_pending43_batch5/human_decisions_v1/`（index.html、decisions8_excel.csv、audit.json、record_decisions.py），原版不覆寫。

累計已回覆40／43：保留35、待議5（302、1046、1328、1860、1889）、替換0、未回覆3。待議圖仍在800張草案，不自動剔除；保留不等於疑義身份與標框政策已確認。800張仍720正例＋80負例；下一步可列出最後第六批3張。

本次僅記錄決定，新增審圖0張；第五批去重8張角色H/M/B/L/G仍3/2/2/6/3，任一8、至少兩位5、五位全部0、身份待確認8、同框待確認3。累計去重來源2469，歷史角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正；角色圖片數可重疊且不是框數。

驗證：第五批8個ID與回覆一致、7保留／1待議；跨五批40筆唯一，35保留／5待議，來源及產物SHA-256、BOM、原圖連結、乾跑及同內容重跑通過。三集合各1人標框方向維持；未正式切分、標框或操作CVAT。下方為歷史。

## 最新隊列｜2026-10-24，列出第五批8張

使用者要求繼續，列出既有疑義清單第33～40筆：ID1864、1870、1889、2193、2206、2216、2339、2368。入口`reports/private/S1_2026-10-24_pending43_batch5/index.html`，同目錄附review8_excel.csv與audit.json。沿用既有判讀，新增審圖0張，不補身份、不改800張草案。

本批去重8張，H/M/B/L/G角色圖數3/2/2/6/3，任一8、至少兩位5、五位全部0、身份疑義8、同框疑義3；角色數可重疊，不是框數。累計人工回覆32／43：保留28、待議4（302、1046、1328、1860）、未回覆11（含本批），本批回覆後另有第六批3張。

累計去重來源仍2469，歷史角色712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正。來源／產物雜湊、8筆唯一、BOM、連結、乾跑及同內容重跑核對通過；未正式切分、標框或操作CVAT。下方為歷史。

## 最新人工決定｜2026-10-24，第四批6張保留、2張待議

使用者逐張明確回覆：ID1273、1346、1380、1383、1797、1836保留；ID1328、1860待議，未提供其他理由。另存`reports/private/S1_2026-10-24_pending43_batch4/human_decisions_v1/`（index.html、decisions8_excel.csv、audit.json、record_decisions.py），原版不覆寫。

累計43張收到回覆32：保留28、待議4（302、1046、1328、1860）、替換0、未回覆11。待議圖仍在800張草案內；保留不等於額外人物身份或框選政策已確認。800張仍720正例＋80負例，未剔除或補數。下一批為第5批8張，最後第6批3張，尚未列出新的批次。

本次僅記錄決定，新增審圖0張；第四批去重8張角色數H/M/B/L/G仍7/4/3/4/0，任一8、至少兩位5、五位全部0、身份疑義8、同框疑義3。累計去重來源2469；歷史角色712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正。角色圖片數可重疊且不是框數。

驗證：8個ID與使用者回覆一致、6保留／2待議、來源及產物SHA-256、BOM、原圖連結、乾跑與同內容重跑通過。三個集合各1人標框方向維持；未正式切分、標框或操作CVAT。下方為歷史。

## 最新人工決定與隊列｜2026-10-24，第三批已回覆、列出第四批

第三批ID917、925、998、1010、1013、1115、1176保留，ID1046待議；使用者逐張明確回覆，未提供其他理由。另存`reports/private/S1_2026-10-24_pending43_batch3/human_decisions_v1/`（index.html、decisions8_excel.csv、audit.json、record_decisions.py），原版保留。累計回覆24／43：保留22、待議2（302、1046）、替換0、未回覆19。待議圖仍在800張草案內，不自動剔除；保留不代表疑義身份或標框政策已確認。

依使用者指示列出第四批8張：入口`reports/private/S1_2026-10-24_pending43_batch4/index.html`，附review8_excel.csv、audit.json。ID為1273、1328、1346、1380、1383、1797、1836、1860。僅整理既有紀錄，新增審圖0張；本批角色圖數H/M/B/L/G為7/4/3/4/0，任一8、至少兩位5、五位全部0、身份疑義8、同框疑義3。第三批既有統計5/2/5/3/1、任一8、至少兩位5、五位全部0、身份8、同框3不變。角色圖片數可重疊，不是框數。

累計去重來源2469，歷史角色712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68；未全量重審訂正。800張仍720正例＋80負例。ID／筆數／決定、雜湊、BOM、連結及同內容重跑核對通過；未正式切分、標框或操作CVAT，三集合各1人標框方向不變。下方為歷史。

## 最新人工決定與隊列｜2026-10-24，第二批全保留、列出第三批

第二批ID403、480、494、495、530、639、781、865經使用者逐張確認全部保留。決定留在`reports/private/S1_2026-10-24_pending43_batch2/human_decisions_v1/`（index.html、decisions8_excel.csv、audit.json、record_decisions.py），原版不覆寫。累計收到16／43張回覆：保留15、ID302待議、替換0、未回覆27。保留不等於身份疑義已解除；800張仍720正例＋80負例，ID302未剔除。

依使用者要求列出第三批8張：入口`reports/private/S1_2026-10-24_pending43_batch3/index.html`，同目錄CSV及audit.json。僅列出既有紀錄，新增審圖0張。第三批ID：917、925、998、1010、1013、1046、1115、1176。角色圖片數H/M/B/L/G為5/2/5/3/1；任一8、至少兩位5、五位全部0、身份疑義8、同框疑義3。角色可重疊、不是框數。第二批8張角色仍1/5/5/3/1、任一8、至少兩位4、五位全部0、身份8、同框4。

累計去重來源仍2469，歷史角色712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審。來源／產物雜湊、決定筆數與HTML連結核對，乾跑及同內容重跑通過。未改選集或身份判讀、未正式切分、未新增標框或操作CVAT；三個集合各1人標框方向維持。下方為歷史。

## 最新人工決定｜2026-10-24，第1批7張保留、302待議

使用者逐張明確回覆：ID26、27、94、170、213、244、294保留；ID302待議；替換0張。已另存`reports/private/S1_2026-10-24_pending43_batch1/human_decisions_v1/index.html`、decisions8_excel.csv、audit.json及record_decisions.py；先前Codex覆看版與原43張清單原狀保留，讀取最新決定須以本版為準。

43張進度：收到回覆8／43，明確保留7／43、待議1、未回覆35；收錄決定已完成7張。ID302保留在800張草案中待議，未剔除、不需補數。保留圖片不代表疑義身份、同框或正式框選規則已確認；不將任何疑似角色加入確認數。三個集合各1人標框方向不變，尚未正式切分或建立任務。

本次僅記錄人工決定，新增審圖0張；第1批去重8張角色數H/M/B/L/G仍4/3/4/3/0，任一8、至少兩位3、五位全部0、身份待確認8、同框待確認5。累計去重來源2469張，歷史角色712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68；未全量重審，角色圖片數可重疊且不是框數。800張仍720正例＋80負例。

驗證：8筆ID與使用者回覆一一對應、7保留／1待議／0替換，來源及產物SHA-256、BOM、原圖連結與同內容重跑通過。從專案根目錄執行本版record_decisions.py預設乾跑，加--write僅建立或核對同內容。下方為歷史。

## 最新覆看｜2026-10-24，43張疑義第1批8張

使用者同意開始後，Codex覆看ID26、27、94、170、213、244、294、302原圖的等比例雙圖頁（不超過原尺寸），8張建議保留草案，額外身份疑義全部保留；替換建議0張。人工決定仍pending，不能視為團隊驗收。入口`reports/private/S1_2026-10-24_pending43_batch1/index.html`，附review8_excel.csv、audit.json及可重現build_review.py；原43張覆核清單、800張選集均未改。

本批去重覆看8張，Homer/Marge/Bart/Lisa/Maggie為4/3/4/3/0，任一8、至少兩位3、五位全部0，身份待確認8、同框待確認5；角色數沿用既有確認，覆看未新增身份確認。43張隊列目前Codex覆看8／43，剩35；小組人工決定0／43。無頭成人、邊緣手掌／髮尖、異形與特殊造型均不憑衣色或情境補身份，是否保留圖片與如何處理疑義標框須分開確認。

累計去重來源仍2469張，新增來源0。全量歷史口徑H/M/B/L/G為712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68，未全量重審訂正；角色圖片數可重疊、不是框數。來源與產物雜湊、8筆唯一、CSV BOM與HTML連結通過，乾跑及同內容重跑通過；這是技術核對，非人工品質驗收。

正式標框仍依三個集合各1人方向，姓名／比例及第4人角色待定；本批未切分、未新增標框、未操作CVAT。重現：從專案根目錄執行`python3 reports/private/S1_2026-10-24_pending43_batch1/build_review.py`乾跑，`--write`僅建立或驗證同內容；異內容不覆寫。下方為歷史。

## 最新決策｜2026-10-24，三個集合各1人標框及43張疑義覆核

使用者確認調整分工方向：**1人負責訓練集、1人負責驗證集、1人負責測試集的標框作業**，正式標框由團隊自行執行。團隊原為四人，第4人的角色、三位負責人的姓名、集合比例／數量、交叉覆核與CVAT任務尚未指定；不可自行補定。本決策取代較早「分工方向尚未討論」的狀態，但不代表已產生集合或建立任務。先完成疑義覆核與場景分組，防止同場景跨集合；三位須使用一致類別與框選規則，避免個人標法差異造成集合偏差。

使用者同意接續建議第1項：整理新增83張中的43張額外身份／片段疑義供人工覆核。入口`reports/private/S1_2026-10-24_pending43/index.html`，同目錄`review43_excel.csv`及`audit.json`。依sample_id排序、每批8張、末批3張；第1批ID為26、27、94、170、213、244、294、302。保留原圖、既有判讀與800張清單；所有人工決定維持pending。暫留正例草案並保留疑義，若人工決定剔除需另補數；尚未決定忽略、標註或剔除哪個疑義人物。

本次僅整理／重算既有紀錄，**新增審圖0張**。43張去重清單Homer/Marge/Bart/Lisa/Maggie為23/18/19/20/6，任一43、至少兩位24、五位全部0、身份待確認43、同框待確認19。第1批8張為4/3/4/3/0，任一8、至少兩位3、五位全部0、身份8、同框5；皆未開始人工決定。累計去重來源仍2469張，歷史全量角色口徑712/424/504/408/234，任一1096、至少兩位498、五位全部155、身份258、同框68，並非本次全量訂正。角色出現圖數可重疊，不是框數。

程式`src/build_pending_review_queue.py`預設乾跑，`--write`建立或核對同內容；來源／43張圖片SHA-256、唯一性、BOM、連結及同內容重跑核對。800張草案仍720正例＋80負例，未改選圖、未正式切分、未分派帳號或操作CVAT。下方為歷史，以本節為準。

## 最新停止點｜2026-10-24，先完成83張回補，現為800張草案

- 使用者明確確認「差額回補」就是83張正例，先完成此事；並表示正式標框仍由團隊自行執行。已新增83張選圖，**637＋83＝720正例，保留80負例，合計800張、負例10%、正例缺口0**。沒有再擴大AI標框。
- 新版入口`reports/private/S1_2026-10-24_selection800/index.html`；同目錄含additions83、positive720、negative80、selection800、ledger2469及scene_relations共六份BOM CSV與audit.json。正式報告`reports/audits/S1_2026-10-24_replenish83.md`及JSON。程式`src/build_replenished_selection.py`預設乾跑，`--write`只建立或核對同內容，異內容停止。
- 新增83張H/M/B/L/G出現圖數46/31/41/34/12，任一83、至少兩位40、五位全部3、額外身份／片段疑義43、同框待確認19。合併800張H/M/B/L/G為427/226/286/217/87，任一720、至少兩位283、五位全部40，身份／片段疑義43、同框待確認19。角色圖數可重疊，不是框數；不明片段未計確認角色。
- 本輪篩看／原圖／近似對照去重408張，H/M/B/L/G為186/126/132/125/62，任一283、至少兩位140、五位全部36、身份待確認69、同框待確認25；角色沿用歷史並以112筆原尺寸觀察訂正，非全量人工真值。這些圖片都在原2469張內，累計去重來源仍2469，新增來源0；歷史全量角色口徑仍712/424/504/408/234、任一1096、至少兩位498、五位全部155、身份疑義258、同框疑義68，不與本輪相加。
- 83張採任一主角確認即可列入正例原則；43張額外片段／小照仍待人工處理，不能宣稱全圖身份已解決。人工覆核若剔除圖片，仍須另外回補。原637張角色數沿用舊選圖，本輪未全量重新原圖審核。
- dHash/RGB加既有OpenCV SIFT／仿射RANSAC找裁切／拉伸線索，235池197組匹配、114張有線索；視覺排除同畫面副本，保留15筆不同動作／已知場景關聯。尚未完成全量分組，不得宣稱800個獨立場景或直接隨機切分。
- PASS：全量2469張來源雜湊／大小／尺寸、800內容唯一、正負無交集、舊717與80負例保留、六CSV BOM、瀏覽連結、乾跑／重跑／Git忽略及18項測試。固定決策、判讀、近似對照與來源雜湊留`reports/private/S1_2026-10-24_replenish83/`；initial_*欄位保留舊判讀，舊CSV原狀。
- 暫停AI草稿修框，仍為v0.2。使用者提出ID28 Marge漏腳、Maggie右框偏寬，ID115 Homer右界等意見；只做初步原圖放大檢查，未產生v0.3，不得說已修好。正式人工標框規範及四人方案仍須討論確認。
- 下一步：團隊檢視800張與疑義、對齊角色／框選規範、完成場景分組；正式切分及四人分工仍依使用者指示暫緩。未改原圖、舊專案、Docker／CVAT，未安裝、下載、上傳、暫存或提交。

下方「仍缺83張」為歷史，以本節為準。

## 最新修正｜2026-10-24，v0.2固定預覽類別ID

使用者指出各圖類別編號不一致，查明v0.1預覽誤用每圖框序號，TXT的0～4類別始終一致。已修正為0:Homer、1:Marge、2:Bart、3:Lisa、4:Maggie；入口更新為`annotations/drafts/2026-10-24_ai_pilot_v0.2/index.html`。v0.1保留不改；v0.2只是顯示修正，15份TXT逐位元相同，未完成人工修框。新增預覽順序獨立性測試，12項測試、乾跑／重跑、新舊雜湊核對及Git忽略檢查通過。報告`reports/audits/S1_2026-10-24_ai_pilot_v0.2.md`。

沒有新增審圖；15張34框與下方角色統計不變。下一步由人類從v0.2覆核品質與實測時間，修正版再另立版本。637＋80＝717、缺83正例、未切分／分工／操作CVAT等限制不變。下方v0.1為歷史版本，產生程式目前預設v0.2。

## 最新接續｜2026-10-24，AI標框試做v0.1完成技術驗收

- 使用者同意15張流程後，已從既有正例草案逐張覆看15張原圖，產生15份同名YOLO TXT、34框、15張疊框預覽、總覽、HTML入口及來源／疑義CSV。未使用既有來源框或預訓練偵測器，框為Codex視覺估定。
- 入口：`annotations/drafts/2026-10-24_ai_pilot_v0.1/index.html`；逐圖清單`manifest_excel.csv`、總覽`contact_sheet.png`及逐檔稽核`audit.json`同目錄。固定觀察在`reports/private/S1_2026-10-24_ai_pilot_v0.1_observations.json`。私密產物不納入Git。
- 類別暫用0 Homer、1 Marge、2 Bart、3 Lisa、4 Maggie；可見範圍外接框，含穿戴衣帽，不推補不可見肢體，不為持有道具外擴。此為技術試做規則，團隊正式規則未定案。
- 本批去重15張，H/M/B/L/G為8/8/7/6/5，任一15、至少兩位8、五位全部2；身份／同框疑義0，全部15張仍待人工品質覆核。累計去重來源仍2469張；歷史H/M/B/L/G為712/424/504/408/234，任一1096、至少兩位498、五位全部155，身份疑義258、同框疑義68，未全量訂正。
- PASS：來源雜湊／大小／尺寸、TXT類別／有限數值／邊界、TXT反算預覽、乾跑無產物、寫入同內容重跑及11項測試。AI自查總覽15張並放大5張複雜情境，非獨立人工驗收。報告：`reports/audits/S1_2026-10-24_ai_pilot_v0.1.md`及同名JSON。
- 待完成：人類逐圖覆核、記錄漏框／錯類／邊界修正與實測時間，向授課單位確認AI輔助是否符合自行標註。`human_review=pending`、修正分鐘留空；人工修正版另存新版本，不覆寫v0.1。
- 637正例＋80負例＝717張草案不變，正例缺83張。僅重算台帳確認未入選初審正例459張＝視覺暫緩156＋未進短名單303，未新增審查這459張，不能保證補足。維持800或調整總量／負例比例仍待決。
- 全部試做圖標開發用途候選、split=unassigned；日後場景分組需連同相關場景排除最終測試集。尚無正式切分、四人分工、CVAT任務或訓練；舊專案、原圖及Docker／CVAT未變，未安裝或上傳。

下方「尚未開始試做」為2026-10-23歷史狀態，以本節為準。

## 收工交接｜2026-10-23，明日可由新對話接續

- 今天停止工作，只更新文件；沒有背景續跑或產生 YOLO 標框檔案。
- 使用者已同意下一次先做 **10～20 張代表圖片的 AI 輔助標框試做**，交付同名 YOLO `.txt` 草稿、框線／角色名稱預覽圖、身份／遮擋／框線疑義紀錄。此方向已核准，不需重問是否願意試做；執行前仍須依 AGENTS.md 說明具體流程與驗收。
- 這是技術試做，尚未執行，不等於正式四人共同試標、分工或課程可接受的人工標註。課程要求「自行標註」，AI 草稿經人工修正是否符合要求仍須向授課單位確認；草稿不得直接視為正式真值。
- 明日先讀 README.md、AGENTS.md、本檔、TODO.md、當日日誌、DATASET_AUDIT.md、ANNOTATION_GUIDELINES.md 與選圖報告。從現有草案挑代表情境，先核對既有暫定類別 ID、可見部分／遮擋／裁切規則，再提出具體試做流程。優先涵蓋五類、單人／多人、不同尺度及遮擋；不宣稱已完成選圖或標框。
- **必追蹤：補足83張正例，或調整資料總量。** 現有637正例＋80負例＝717張；原720正例＋80負例＝800張尚未達成。最終負例比例與 train/val/test 數量均未定案，不能直接套用560/120/120。
- 試做須保留來源 sample_id、檔名、尺寸、SHA-256、草稿版本與疑義；預覽另存，不改原圖。驗收為影像與TXT對應、類別／數值／邊界合法、預覽與TXT一致、疑義可追溯，並由人工評估品質及修正時間。試做影像先標記為開發用途候選，日後場景分組時避免落入最終測試集造成洩漏。
- 舊YOLO_CVAT、既有Docker／CVAT與原圖保持不動；不安裝、不上傳。正式分工與CVAT任務仍須另討論確認。
- 新對話應在同一專案目錄開始，以本節為最新授權與停止點；下方保留歷史。不必假設新對話已讀過舊對話。

 
## 最新進度｜2026-10-23 選圖草案，待使用者確認

使用者同意由 Codex 先挑選。已覆核793張正例短名單、100張負例短名單，暫留 **637正例＋80負例＝717張**；原720正例目標差83張，未為湊數放回問題圖片。負例目前佔11.16%，最終總量與比例待確認。Homer/Marge/Bart/Lisa/Maggie **381/195/245/183/75**，至少兩位 **243**、五位全部 **37**；角色數沿用入選圖初審欄位，經聯絡表覆核，非人工框數真值。初審疑義不作負例；覆核發現的歷史誤判疑義另存決策檔，未覆寫歷史初審表。

報告 `reports/audits/S1_2026-10-23_selection.md`；合併草案 `reports/private/S1_2026-10-23_selection_draft_excel.csv`，另附正例、負例、2469筆完整台帳與決策JSON。四份CSV皆為UTF-8 BOM，包含檔名／相對路徑、大小、雜湊、角色、選圖理由；新台帳已補齊前600張尺寸，歷史CSV原狀保留。2469張圖片大小與SHA-256重驗通過，選圖717張唯一且正負無交集。可用 `python3 src/build_selection_draft.py` 乾跑，`--write` 僅建立或驗證同內容產物，禁止異內容覆寫。

本輪僅聯絡表逐格覆核，未完成全解析度人工確認或完整場景分組；不能直接隨機切分。下一步先確認草案、補足83張或調整總量，再完成身份／場景覆核；正式試標、四人分工、框選規則及CVAT任務須另討論確認。未搬移或修改原圖、舊專案、Docker／CVAT；未切分、標框、安裝或上傳。下方為歷史時點。


## 最新停止點｜全量2,469張初審完成

第十二批200張 H/M/B/L/G 56/36/43/38/17，任一主角87、至少兩位42、五位全部13；第十三批69張20/12/20/17/11，任一主角28、至少兩位22、五位全部7。本次269張任一主角115、至少兩位64、五位全部20。全量2,469張 H/M/B/L/G **712/424/504/408/234**，任一主角 **1,096**、至少兩位 **498**、五位全部 **155**；身份疑義258、僅疑似150、同框疑義68。

全量2,469張重新核對大小及SHA-256，總計112,490,333 bytes，CSV與來源集合完全相等，未檢核0張；前2,200筆全欄不變、歷史訂正保留、十三批加總與重跑通過。2,400／1,068及2,469／1,096筆清單各附UTF-8 BOM Excel版，內容一致。 最新報告 `reports/audits/S1_2026-10-23_review2469.md`、覆蓋證據 `reports/audits/S1_2026-10-23_review2469_coverage.json`；完整／候選 `reports/private/S1_2026-10-23_review2469_review_excel.csv`、`reports/private/S1_2026-10-23_review2469_candidates_excel.csv`。

全量視覺初審完成並停止；S1品質／身份／場景覆核仍未完成。1,096是初審候選，比800目標多296，不是正式選集；僅疑似150張另列。前600張尺寸待補，560/120/120尚未切分。下一步先討論品質與特殊圖政策，再規劃疑義覆核、場景分組及選圖；正式試標、分工與CVAT任務須先確認。 未改原圖、舊專案或Docker／CVAT，未安裝、切分、分工、標框或上傳。下方批次停止點皆為歷史。


## 最新停止點｜第十、十一批完成，累計 2,200 張

第十批 H/M/B/L/G 53/26/34/30/16，任一主角 86、至少兩位 36、五位全部 7；第十一批 53/35/30/33/17，任一主角 83、至少兩位 33、五位全部 14。本次合計 400 張，任一主角 169、至少兩位 69、五位全部 21。累計 2,200 張 H/M/B/L/G **636/376/441/353/206**，任一主角 **981**、至少兩位 **434**、五位全部 **135**；身份疑義 234、僅疑似 140、同框疑義 62。

兩批新 400 張雜湊／大小／尺寸、觀察完整、2,200 筆唯一連續、前 1,800 筆全欄不變、歷史訂正繼承、十一批加總及重跑通過。2,000／898 與 2,200／981 筆清單均附 UTF-8 BOM Excel 副本，內容一致。 報告 `reports/audits/S1_2026-10-23_review2000.md`、`reports/audits/S1_2026-10-23_review2200.md`；最新清單 `reports/private/S1_2026-10-23_review2200_review_excel.csv` 與 `reports/private/S1_2026-10-23_review2200_candidates_excel.csv`。

本次授權兩批後統一回報，已完成並停止於第十一批，未抽第十二批。981 是初審候選，比 800 目標多 181；品質／場景與特殊圖政策尚待覆核，尚非正式選集。來源剩餘 269 張未初審；前 600 張尺寸待補。560/120/120 未切分，共同試標、分工與標框需先討論。 未改原圖、舊專案或 Docker／CVAT，未安裝、分工、標框或上傳。下方停止點為歷史。


## 最新停止點｜第八、九批完成，累計 1,800 張

第八批 H/M/B/L/G 60/27/28/20/14，任一主角 82、至少兩位 31、五位全部 7；第九批 53/38/40/35/20，任一主角 85、至少兩位 35、五位全部 19。本次合計 400 張，任一主角 167、至少兩位 66、五位全部 26。累計 1,800 張 H/M/B/L/G **530/315/377/290/173**，任一主角 **812**、至少兩位 **365**、五位全部 **114**；身份疑義 196、僅疑似 114、同框疑義 53。

本次兩批 400 張雜湊／大小／尺寸、觀察完整、1,800 筆唯一且連續、歷史欄值不變、訂正繼承、九批加總及重跑通過。1,600／727 與 1,800／812 筆清單均附 UTF-8 BOM Excel 版，內容相同。 兩批報告 `reports/audits/S1_2026-10-23_review1600.md`、`reports/audits/S1_2026-10-23_review1800.md`，最新完整／候選 `reports/private/S1_2026-10-23_review1800_review_excel.csv`、`reports/private/S1_2026-10-23_review1800_candidates_excel.csv`。

使用者授權連續兩批後統一回報，本次已完成並停止於第九批，未抽第十批。812 是初審候選，比 800 目標多 12，尚非正式合格選集；品質與場景覆核可能減少可用數。560/120/120 尚未切分，標框／共同試標／分工須先討論。來源仍有 669 張未初審，前 600 張尺寸待補。 未變更原圖、舊專案、Docker／CVAT，未安裝、分工、標框或上傳。下方停止點均為歷史。


## 最新停止點｜第 7 批完成，累計 1,400 張

本批 H/M/B/L/G 48/39/41/31/19，任一主角 85、至少兩位 37、五位全部 13。累計 1,400 張 H/M/B/L/G 417/250/309/235/139，任一主角 645、至少兩位 299、五位全部 88；僅疑似 93、同框門檻疑義 44。

前 1,200 筆逐欄不變，沿用 201 訂正；新批雜湊／大小／尺寸、ID、七批加總、重跑及 BOM 副本驗證通過。完整 1,400／候選 645 筆 CSV 均附 _excel.csv。 報告 `reports/audits/S1_2026-10-23_review1400.md`，完整／候選清單位於 `reports/private/` 同前綴。

第七批完成後停止，未抽第八批，等待使用者確認才繼續。645 是全體候選，不是已切出的訓練集；800 張目標及 560/120/120 尚未正式切分。前 600 張尺寸待補，身份／品質／場景與標框政策待覆核。 未變更原圖、舊專案或 CVAT，未安裝、分工、標框或上傳。下方各停止點為歷史。


更新基準：2026-10-23。

## 最新停止點｜第 6 批完成，累計 1,200 張

- 使用者核准第六批 200 張；已完成並停止，未抽第七批，等待確認才繼續。下方 1,000 張停止點為歷史。
- 本批 H/M/B/L/G 60/31/41/37/22，任一主角 93、至少兩位 45、五位全部 14。
- 累計 H/M/B/L/G **369/211/268/204/120**，任一主角 **560**、至少兩位 **262**、五位全部 **75**；僅疑似無確認主角 79，同框門檻疑義 37。560 是候選總數，並非已切出的訓練集。
- 前 1,000 筆全欄不變，201 的既有 Bart→Lisa 訂正與理由完整繼承；第 2 批仍為 Bart 38、Lisa 33。新批大小／雜湊／尺寸、ID／觀察、六批累加與重跑通過。
- 報告 `reports/audits/S1_2026-10-23_review1200.md`；Excel 完整表 `reports/private/S1_2026-10-23_review1200_review_excel.csv`、候選 `reports/private/S1_2026-10-23_review1200_candidates_excel.csv`；統計 `reports/audits/S1_2026-10-23_review1200_batches.json`。
- CSV 附 UTF-8 BOM 副本，內容相同；601～1200 有尺寸，前 600 張仍待補。視覺初審非框真值，S1 未完成，尚無正式切分、標框、分工或 CVAT 任務。

## 最新停止點｜第 5 批完成，累計 1,000 張

- 使用者核准第五批 200 張；已完成並停止，未抽第六批，等待確認才繼續。下方 800 張停止紀錄為歷史。
- 本批 H/M/B/L/G 61/36/39/33/16，任一主角 89、至少兩位 45、五位全部 11。
- **歷史訂正：201 原圖是 Lisa 滑雪，先前誤記 Bart。本批對照 836 後開兩張原圖確認；新彙總將第 2 批 Bart 39→38、Lisa 32→33，註記理由，舊原始檔不覆寫。**
- 訂正後累計 H/M/B/L/G **309/180/227/167/98**，任一主角 **467**、至少兩位 **217**、五位全部 **61**；僅疑似無確認主角 70，同框是否達兩位待確認 32。均為出現圖片數，非框數或正式選集。
- 本批大小／雜湊／尺寸、1,000 筆無重複、觀察與五批累加核對通過；前 800 筆僅 201 三欄訂正，其餘不變。
- 最新報告 `reports/audits/S1_2026-10-23_review1000.md`；Excel 完整表 `reports/private/S1_2026-10-23_review1000_review_excel.csv`、467 筆候選 `reports/private/S1_2026-10-23_review1000_candidates_excel.csv`；統計／訂正 `reports/audits/S1_2026-10-23_review1000_batches.json`。
- 原始 CSV 與 BOM 副本分開保留；新批已記寬高，前 600 張尺寸仍待補。S1 未完成，尚無正式切分、標框、分工或 CVAT 任務。無精確對話 token 用量工具；等待使用者確認，不自動續查。

## 最新停止點｜第 4 批完成，累計 800 張

- 使用者核准再查 200 張，完成後等待其確認 token 用量；**已停止於 800 張，不可自動進行第 5 批**。下方 600 張停止點為歷史，並非仍待執行本批。
- 第 4 批 H/M/B/L/G 57/33/48/29/18，任一主角 90、至少兩位 43、五位全部 11。
- 累計 800 張 H/M/B/L/G **248/144/189/133/82**，任一主角 **378**、至少兩位 **172**、五位全部 **50**；僅疑似無確認目標 51，同框是否達兩位待確認 22。是出現圖片數，非框數。
- 已保存四批歷史與累加，無重複、ID／觀察完整，前 600 筆原有欄位未變。新增 200 張另記寬高，前 600 張未補尺寸。
- 使用者回報 CSV 中文亂碼；原文 UTF-8 合法但無 BOM，另附 UTF-8 BOM `_excel.csv`，原始稽核 CSV 不改。600 張時點兩份與本輪 800／378 筆兩份已處理，欄位內容一致，使用者 Excel 實際顯示仍待其確認。
- 最新報表 `reports/audits/S1_2026-10-23_review800.md`；Excel 完整表 `reports/private/S1_2026-10-23_review800_review_excel.csv`、候選 `reports/private/S1_2026-10-23_review800_candidates_excel.csv`；統計 `reports/audits/S1_2026-10-23_review800_batches.json`。
- 已檢查 800 不代表已選出 800；目前確認候選 378，含品質／特殊情境待議圖。訓練／驗證／測試 560/120/120 為目標，沒有正式切分、分工或標框。續查需等使用者確認；無精確對話 token 計數器。

## 目前停止點｜600 張初審完成，等待使用者確認

- 使用者要求第 3 批完成後停止，確認前不得新增審圖或抽樣；已完成並停止，沒有背景續跑。
- 三批各 200 張：H/M/B/L/G 分別為 76/49/51/34/32、61/23/39/32/9、54/39/51/38/23。
- 累計 600 張：H/M/B/L/G **191/111/141/104/64**，任一主角 **288**，至少兩位 **129**，五位全部 **39**；僅疑似無確認主角 37，同框是否達兩位待確認 16。均為出現圖片數，非框數。
- 三批與累加統計已保存，600 張大小／SHA-256、連續 ID、不重複與重跑核對通過；候選 CSV 保留品質與特殊形式註記。
- 報告 `reports/audits/S1_2026-10-23_review600.md`；完整表／候選 `reports/private/S1_2026-10-23_review600_review.csv`、`review600_candidates.csv`（同前綴 `S1_2026-10-23_`）。統計 `reports/audits/S1_2026-10-23_review600_batches.json`。
- 800 張及 560/120/120 為已同意的工作目標，尚無正式切分或標框。下一步方向等待確認；正式試標、分工及任務須另行討論。Token 採精簡與批次控制，無本對話精確用量計數器。
- 下方 400／200 張為歷史時點，不能當作現在仍在續審。

## 最新進度｜累計 400 張，續審到 600 張

使用者同意累計先查 600 張（追加兩批各 200）；最終選圖目標 800，預計 train/val/test 560/120/120，未實施切分。每 200 張即回報，包含歷史各批與累加欄位。

第 2 批完成：H/M/B/L/G 61/23/39/32/9，任一主角 94、至少兩種 31、五位全部 7。累計 400 張：137/72/90/66/41，任一主角 198、至少兩種 84、五位全部 24；僅疑似無確認目標 27、是否達兩種待確認 12。400 張大小與雜湊驗證通過。第 3 批續審中，未標框或分工。報告 `reports/audits/S1_2026-10-23_review400.md`；前述 200 張統計保留歷史，不是目前累計。

## 固定回報要求｜每次圖片檢查皆列統計

使用者要求每次回報檢查總數、五類各自出現圖片數、至少兩位不同主角同框數及五位全部同框數。區分本批與累計去重數，沒有新增審圖須明示；同框不是列入門檻。已加入 AGENTS 第 13 條與統計程式。

目前重算既有 200 張，沒有新增審圖；累計 200 張，H/M/B/L/G 為 76/49/51/34/32，至少兩位 53 張，五位全到 17 張，任一主角 104 張。29 張有某個身份／片段未定（其中 17 張仍有其他已確認主角，12 張僅疑似），7 張是否達兩種主角待確認；這些疑義數不能直接相加。

## 最新決策｜任一主角出現即先列入

- 使用者明確指示：只要有任一五主角就先列入，不要求兩人以上。200 張已初審圖中先列入 **104 張**，身份未定且無已確認目標者另列 12 張，未確認目標且無疑義標記者 84 張。
- 104 張內 H/M/B/L/G 出現圖片數為 76/49/51/34/32。同圖可多類，不是框數。
- 低品質、裁切、海報、拼貼、相框或特殊造型仍保留原問題註記，不因此排除已確認有主角的圖片；小組正式標框政策、切分與分工仍待確認。
- 最新名單 `reports/private/S1_2026-10-23_any_target_candidates.csv`（104 筆）；全 200 筆狀態表 `reports/private/S1_2026-10-23_any_target_review.csv`。`inclusion_any_target` 是目前列入依據，舊 `selection_triage` 僅為先前品質草案紀錄。
- 重現 `src/select_any_target_review200.py`；統計 `reports/audits/S1_2026-10-23_any_target_summary.json`。舊 59 張品質候選不是目前列入總數；下節保留歷史。

## 最新交接｜200 張初審完成

- 使用者核准多人清楚圖優先、單人補充，特殊／不明圖暫緩；沿用昨日 100 張，追加隨機 100 張，沒有正式選集或標註。
- 200 張：53 張確認至少兩種主角（26.5%）、140 張未達、7 張同框待確認。辨識不確定範圍 26.5%～30.0%，不是訓練合格率。
- 選圖草案：多人優先 25、單人補充 34、暫緩 59、暫不採用 82。59 張候選內 H/M/B/L/G 出現圖片數為 40/27/28/20/17；不是框數或正式名單。
- 逐張 CSV、統計 JSON、近似畫面提醒已完成；200 張大小／SHA-256、乾跑及重跑一致，圖片與 CVAT 未改動。
- 報告 `reports/audits/S1_2026-10-23_review200.md`；逐張表 `reports/private/S1_2026-10-23_review200.csv`；程式 `src/summarize_review200.py`。
- 下一步先討論暫緩圖收錄原則，再決定擴大審查、角色補充及數量。800 張與切分仍為提案；全量場景未驗收，正式分工與 CVAT 任務未開始。其他三台環境待提供。
- S0 完成、S1 部分完成；下方「200 張未核准」是舊時點，已由本節取代。

## 最新交接｜2026-10-23 協作方向與本機環境確認

- 使用者已選定：**四人統一使用 CVAT，各自在個人電腦安裝**。不再將共用一套服務或混用不同標註軟體列為目前待選方案；下方 10-22 紀錄保留為歷史。
- 使用者表示自己的環境已安裝，並授權唯讀確認；實測 Mac16,10／Apple M4／24 GiB、macOS 27.0（26A428）、arm64、Docker 用戶端與 daemon 28.4.0、Compose v2.39.2-desktop.1。
- 18 個 CVAT 相關容器均執行中；UI／Server 及工作容器映像為 v2.76.0。`http://localhost:8080/` 回傳 200、HTML；`/api/server/about` 回傳 200 與版本 2.76.0。使用者本機不需重新安裝 CVAT。
- `127.0.0.1:8080` 首頁及版本 API 回傳 404，`localhost:8080` 正常；記錄可用主機名稱入口，不修改代理或 Compose。
- 本次只確認安裝、容器及 HTTP 回應；未登入、建立 Project／Task／Job、操作既有標註、測試匯入／匯出或重啟服務。現有 Overhead Person 完全不變更。
- 其他三位組員的作業系統、安裝狀況及 CVAT 版本仍待提供；不能假設四台皆已完成。
- 下一步依「四套本機 CVAT」準備一致的版本建議、五類 Labels 與匯出驗收提案；先取得其他三台基本環境，再提出對應步驟。不自行安裝或直接分包。
- S0 完成、S1 部分完成；正式選圖、資料量、切分、試標、人員分派及覆核仍須先與使用者討論確認。
- 證據：`reports/audits/S1_2026-10-23_local_environment.md`；今日紀錄：`docs/worklog/WORKLOG_2026-10-23.md`。

## 今日收工交接｜2026-10-22

使用者要求今日告一段落，預計 2026-10-23 繼續。本節為目前狀態；下方各階段敘述是歷史時點紀錄，若有差異，以本節及最新 TODO 為準。

### 已完成與驗證
- **S0 完成；S1 部分完成。** 新專案已初始化，`main` 無提交、無暫存內容、無遠端；資料、含圖片範例及 PDF 被 Git 忽略。
- 核對舊 JerryMo／Norod78 共 3,240 個 JPG，唯一內容 2,469 份；Norod78 唯一內容全部包含於 JerryMo。經核准，已將 2,469 張 JerryMo 代表圖複製到 `data/candidates/jerrymo/`，112,490,333 bytes；來源／目的 SHA-256 一致，六項安全測試與重跑乾跑通過。不需因資料缺失重新下載。
- 固定種子 100 張隨機抽樣初審完成：29 張確認至少兩種主角、66 張未達、5 張待確認。29% 是樣本確認比例，非全量普查或合格訓練率；辨識不確定範圍 29%～34%。
- 五主角辨識、六種標註情境與文字草案完成。組員用單一 PDF：`output/pdf/五主角辨識與六種標註情境範例_v0.1.pdf`，5 頁、853,254 bytes，已逐頁核對；僅需提供該 PDF，未代寄。
- 已說明 train／val／test 的用途；要做定量評估，三者均需自行標框。未標框圖僅可作推論展示。

### 最新討論與尚未定案事項
- 使用者原先考慮將訓練集分四份，由四人在自己的電腦建置 CVAT；也詢問是否可使用不同標註軟體。這是待討論方案，尚未實施。
- 目前建議統一 CVAT；共用一套服務或四台各自安裝仍待確認。不同軟體可以評估，但必須先驗證五類對照、座標／檔名、匯出及合併；未核准四種軟體混用。
- 分工需涵蓋最終選定的所有待標圖片，不只訓練集；正式場景分組切分後再分派，工作量考慮人物框數、難度與場景群組，不直接用圖片總數除以四。
- **正式試標、類別與框選政策、四人名單／帳號、Tasks／Jobs、覆核及時程，必須先與使用者討論確認。** 不因指南完成而自動開始。
- 總量約 800、560／120／120 及先審查 200 張均為建議，未核准；正式 train／val／test 或 train／val 方案、課程最低數量也未定案。
- 原圖全量品質、五類實例分布、近似場景群組可靠性仍待審查；JerryMo 授權說明不足、Norod78 宣告 CC BY-NC-SA 4.0 的來源限制保留。

### 明天接續順序
1. 讀取本節、TODO 與當日日誌；先討論成員偏好的軟體、電腦環境及是否需要各自離線作業，不直接部署。
2. 與使用者確認選圖政策（單人／多人、拼貼、相框、扮裝、裁切與負樣本），再提出下一批候選審查計畫。
3. 確認資料量、集合用途與場景切分方案；再討論共同試標、格式相容測試、正式分包與交叉覆核。
4. 每個實際操作前說明目的、流程、產出與驗收；尚未核准的分工或部署必須先確認。

### 檔案入口與保護界線
- 今日完整紀錄：`docs/worklog/WORKLOG_2026-10-22.md`；技術操作：`docs/TECHNICAL_MANUAL.md`。
- 候選、抽樣與交付證據：`reports/audits/S1_2026-10-22_import.md`、`S1_2026-10-22_quality_review.md`、`S1_2026-10-22_delivery.md`；逐檔 CSV／JSON 在 `reports/private/`。
- 僅文字草案：`docs/ANNOTATION_STANDARD_EXAMPLES.md`；含圖片 HTML：`reports/private/annotation_reference.html`（單獨寄出會缺相對路徑圖片）。
- 舊專案僅唯讀取用，未修改／搬移／刪除；未安裝套件、未操作 CVAT／Docker 服務、未建正式任務、未訓練、未提交或上傳。今天最後僅更新文件，不新增資料操作。
- 本次收工文件雜湊：`reports/audits/S1_2026-10-22_dayend.sha256`；之前雜湊保留為各階段歷史快照，不覆寫。

## 小組閱讀用 PDF 已完成
- 使用者要求寄給組員的單一檔案，已產生 `output/pdf/五主角辨識與六種標註情境範例_v0.1.pdf`，5 頁、853,254 bytes，圖片內嵌，可獨立開啟，不需附 Dataset 或 HTML。
- 以現有 ReportLab／字型產生、Poppler 逐頁渲染並視覺檢查、pypdf 驗證文字與圖片；沒有安裝套件、沒有代寄郵件。PDF 所在目錄已被 Git 忽略。
- PDF 是討論草案，包含五角色與六種情境，不是正式真值。標註方案、共同試標與四人分工仍須先與使用者討論確認。
- 使用者詢問 train／val／test 用途：訓練集學權重；驗證集評分供選 checkpoint／設定；測試集只在方案確定後做最終評分。定量評估的 val／test 都需人工框真值，未標框圖僅可作推論展示。三份切分仍未定案。

## 最新交接｜辨識／標註草案與 100 張隨機抽樣
- 候選已引入；2,469 是 JerryMo 去重數，也是兩來源合併去重數，Norod78 無新增唯一內容。
- 使用者確認先隨機抽樣 100 張。固定種子 20261022、不放回抽樣，Codex 逐張視覺初審：29 張確認至少兩種主角、66 張未達、5 張待確認；樣本確認比例 29%，辨識不確定範圍 29%～34%，不是全量普查或合格訓練率。
- 已確認比例的近似 95% Wilson 區間 21.0%～38.5%；辨識、特殊造型及近似場景仍需小組覆核。完整限制見 `reports/audits/S1_2026-10-22_quality_review.md`。
- 建議工作目標為約 800 張審查／自行標註完成的總量（暫擬 560 train／120 val／120 test）；先審查 200 張確認五類與品質，再決定 600～800 張總量。是假設採預訓練微調的建議，不是最低要求或保證；尚未正式切分。
- 已提供五角色辨識與六種情境示意：`reports/private/annotation_reference.html`；辨識預覽 `character_reference.png`、同框示意預覽 `annotation_family_example.png` 同在該目錄。文字草案 `docs/ANNOTATION_STANDARD_EXAMPLES.md`。含圖片資料皆被 Git 忽略，僅本機使用，HTML 需保留相對目錄讀圖。
- **本輪只準備辨識與規範草案，未正式試標、分派人員或建立 CVAT 任務。** 正式試標、分工與框選規則須先與使用者討論確認。下列內容為歷史時點，以本節為準。

## 目前進度｜候選圖片已引入，分工前須討論確認
- 使用者核准依清單乾跑、複製及驗證；JerryMo 的 2,469 張唯一候選已複製至 `data/candidates/jerrymo/`，共 112,490,333 bytes。來源與目的逐檔 SHA-256 一致。
- 六項安全測試通過；首次乾跑 2,469 張待複製，實際複製 2,469 張，重跑乾跑全部驗證後略過。圖片及逐檔私密稽核皆被 Git 忽略；舊來源未寫入。
- 四人課程報告必須自行標註。**進入分工與標框標註階段前，先與使用者討論並確認方案，才能設定人員、CVAT Tasks／Jobs、共同試標及覆核分配。** 目前沒有成員指派或標註任務。
- 討論時需確認：成員與帳號、類別及框選準則、共同試標方式、依場景與物件工作量分配、覆核責任及時程；不得先假設每人固定張數。既有十張試標與循環覆核均待該次討論確認。
- 使用者希望依圖片品質建議訓練資料量，並回報助教建議可用驗證集；下一步進行解析度盤點與原圖抽樣，提出數量及切分建議，不直接正式切分。
- S1 整體仍未完成：原圖品質、可用數量、類別分布與場景群組可靠性尚待確認。以下各節為先前時點紀錄，以本節為準。
- 稽核見 `reports/audits/S1_2026-10-22_import.md`；程式 `src/import_candidates.py` 預設乾跑，僅加 `--apply` 才複製。

## 最新決策｜課程用途與自行標註
- 使用者確認為 YOLOv7 課程研究期末報告，只用於學術報告、不對外公開，且必須自行標註；不匯入既有角色框。
- 已查本機來源資料卡、線上首頁及 CC 官方條款：JerryMo 授權未確認；Norod78 宣告 CC BY-NC-SA 4.0，不推論全部影像權利已確認。
- 候選引入提案為 JerryMo 的 2,469 份唯一內容，112,490,333 bytes；保留 Norod78 重複來源追溯，尚未複製。
- 證據：`reports/audits/S1_2026-10-22_sources.md`；本機候選清單在被忽略的 `reports/private/S1_2026-10-22_import_proposal.csv`。
- 下一步確認本機候選引入範圍後先做複製乾跑，通過再複製＋驗證；不需重新下載。最低數量門檻、原圖品質與場景完整性仍待確認。

## 最新進度｜S1 唯讀盤點已完成，S1 整體未完成
- 使用者確認先查舊資料再決定下載；本輪僅唯讀盤點指定來源、讀取報告與重算 JPG 雜湊。
- JerryMo 2,485 張、Norod78 755 張；合計 3,240 張、唯一內容 2,469 份、額外重複 771。與舊清單雜湊集合／多重集合核對一致。
- P3 四個報告目錄存在；場景清單分布一致，但近似場景完整性未驗證。30 張複核僅是預覽初審。
- 無立即重新下載需求；新專案仍無圖片。未複製資料、未查線上授權、未操作 CVAT。
- 證據：`reports/audits/S1_2026-10-22_inventory.md`、同名 JSON；逐檔 manifest 位於被忽略的 `reports/private/`。
- 下一步先確認授權、課程要求及原圖品質，再提出資料引入清單；複製或補下載需另行確認。本節優先於下列 S0 時點的待辦描述。

## 本輪交接｜S0 已完成
- 使用者核准初始化計畫後，已建立標準空目錄、`.gitignore`、本地 Git `main` 分支、技術手冊與術語表，並補強資料保護規範。
- Git 無提交、無暫存內容、無遠端；所有專案檔案目前仍為未追蹤。提交需先依明確清單審查。
- 已實測 Apple M4、24 GiB、macOS 27.0、Python 3.13.7、Git 2.51.0、Docker 用戶端 28.4.0、Compose v2.39.2-desktop.1；版本證據見技術手冊。
- 忽略規則 34/34 敏感樣本、9/9 允許樣本通過；資料及產物目錄為空。
- 稽核：`reports/audits/S0_2026-10-22.md`；初始化前後文件雜湊各有清單。
- 未讀寫舊專案、未引入資料、未安裝套件、未連線或操作 CVAT 服務、未上傳。
- 下一階段為 S1 唯讀來源盤點；先提出來源範圍、流程、輸出與驗收，再執行。資料複製不包含於本輪核准。
- 歷史 M1／P3 統計、授權、CVAT 現況、五類與場景分組可靠性仍未重驗；不得視為本輪通過事項。

## 已確定決策
- 正式題目：基於 YOLOv7 與 CVAT 的辛普森家庭多角色物件偵測系統。
- 助教已同意 Simpsons Dataset 作為題材。
- 不再將新題目嵌入舊專案 `YOLO_CVAT/projects/simpsons_yolov7/`，改為新根目錄 `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/`。
- 舊專案完成 M1 邏輯隔離，最新 Dry Run 顯示 `Known source paths present: 10/10`、`New directory paths planned: 0`、`FINAL STATUS: DRY RUN PASS (no changes)`。
- M2 盤點程式已曾提供，但**未在本次對話證實 M2 本地執行完成**；M3 實體遷移不再作為新方案必經工作。
- 舊 CVAT Docker Compose 正確位置 `YOLO_CVAT/cvat/docker-compose.yml`；先前 `docker compose ls --all` 顯示 `cvat running(18)`，此為當時狀態，不保證現在仍相同。
- 舊 `YOLO_CVAT` 包含 Overhead Person 練習成果及 Simpsons 研究，均不可擅自刪除或遷移。

## 有價值的歷史研究
先前 2,469 份內容唯一候選及 P3-5～P3-10 報告，細節見 `docs/DATASET_AUDIT.md`。暫定五類角色，但尚未正式建置。

## Codex 第一次任務
1. 僅讀取本專案文件、確認工作目錄及檔案樹。
2. 輸出 S0 初始化計畫、`.gitignore` 提案、來源資料唯讀檢查計畫。
3. 不修改舊 `YOLO_CVAT`、不重啟 CVAT、不複製大量圖片、不安裝依賴；等待使用者核准後才變更。

## 更新規則
每次工作完成更新本檔、`TODO.md`、每日工作日誌；附可驗證輸出和下一步。
