# AL001／AM001／AN001：val v4標籤平滑三組訓練

## AL／AM／AN訓練完成、分析與表格驗收PASS｜2026-11-13

三組均60輪／33600 batch／625次optimizer更新，同seed20261029、train v5（560圖／913框／60空）與val v4（120圖／246框／12空），各自從官方權重新開始。標籤平滑0／0.05／0.10，最佳EMA56／58／58，嚴格mAP64.72%／62.61%／64.51%；AM比AL低2.11點、AN低0.22點，後者Bart／Lisa／Maggie Recall下降，本輪不採用平滑、維持0。單seed三設定不可平均當複驗。

AA001既有EMA在val v4重評67.54%，高於AL新版同步對照64.72%；相同seed／輸入hyp／官方起始權重／train資料與vendor依賴已核對，差異原因未定，不把AL自動升為最佳，也不全歸因val或MPS。下一步建議先做不載模型的AA／AL資料與逐輪差異追查，再另提調參方案；不直接啟動新訓練／test。Matplotlib圖形累積警告未使本批失敗；未證明完全無資源影響，未來存圖後close修正須保留舊快照並重新判定驗收，不只隱藏警告。

來源／180輪與900角色列／矩陣／4080資料副本檔案SHA／162程式快照／6權重SHA與ZIP CRC驗收PASS。程式與鐘錶均約441.13分鐘（7小時21分）。完整reports/private/S4_2026-11-13_ALAMAN_review_v1/REPORT.md、summary.json、source_audit.json與delivery_audit.json。

總表7頁113筆，其中正式訓練53、固定重評3；角色Excel6頁56筆／角色，角色歷史280筆，registry JSON／CSV／判讀與超參數說明已同步。112467個舊格讀回、新增192成績格與版面驗收PASS，歷史列逐筆保持，history及兩Excel 2026-11-13_v1保留。維持依val版本分開比較。本次沒有新增審圖，未執行torch／模型／GPU；未更動資料、舊run、權重、test、Docker／CVAT或Git。

## AL／AM／AN三組新版GPU驗收核對PASS，可由使用者正式連跑｜2026-11-12

使用者已完成三組device-check，Codex純CPU核對當前／封存指紋、全部程式與輸出SHA、官方權重／資料、有效hyp、平滑cp／cn=1／0、.975／.025、.95／.05、640正空有限梯度及各2次合成更新、SGD動量／衰減FP32緩衝、672batch2 EMA2、NMS／矩陣、FP32存讀及三合成權重ZIP CRC全部通過。MPS FP32／fallback0，正式影像更新0；程式26.8848秒／鐘錶26.8810秒，非辨識成績。

AL001／AM001／AN001與批次目錄核對皆不存在，空間30GiB門檻通過。使用者現在可執行reports/private/S4_2026-11-12_ALAMAN_device_review_v1/training_command.txt，單一命令依序三組各60輪／同seed20261029／640／train v5與val v4，唯一組間變更label_smoothing；每組從官方權重重啟，失敗即停止、不覆寫、不續訓、不轉CPU。完成後一次分析及更新表格。報告同目錄REPORT.md與audit.json，LATEST_LABEL_SMOOTHING_V4.json已更新；Codex本輪未執行模型／GPU或test，正式成績未產生。

日期：2026-11-12。使用者明確交由Codex統一規劃三組正式訓練，Codex選定一組新版對照與兩個尚未測過的平滑值。這不是剛完成的AA三組權重重評，也不啟動舊參數全量重跑。

## 三組方案

| 執行順序 | 實驗 | label_smoothing | BCE分類正／負目標 | 比較目的 |
|---:|---|---:|---|---|
| 1 | AL001 | 0 | 1／0 | 新版val v4全程選最佳EMA的對照 |
| 2 | AM001 | 0.05 | 0.975／0.025 | 相對AL001只改輕度平滑 |
| 3 | AN001 | 0.10 | 0.95／0.05 | 相對AL001只改中度平滑 |

此實作平滑的是五類BCE分類目標，不是修改人工標註、框座標或objectness目標。讓分類訓練目標不那麼極端，可能改變過度自信與錯認，但也可能使辨識界線變弱；不保證提升Bart或Maggie。fl_gamma維持0，不與之前Focal Loss同時變更。

三組均60輪、640、train batch1／val batch2、workers0、seed20261029，SGD、lr0.005、lrf0.1、momentum0.937、weight_decay0.0005、warmup3、loss_ota0、輸入cls0.375／有效cls0.0234375、box0.05、obj0.7，其餘AA001輸入hyp不變，原anchors且停用重估。沿用configs/hyp.AA001.yaml輸入，絕不用effective再縮放。

train v5為560張／913框／60空；val v4為120張／246框／12空。各組各自從官方yolov7_training.pt新開始，不載AA best／last、不接前一組、不得隱含續訓。EMA、既定fitness0.1×AP50＋0.9×AP50:95選各組最佳；AP conf0.001／NMS0.6／v5_metric=False，矩陣conf0.25／IoU0.45列預測欄真值。

AL001重跑的理由是建立全程用v4選輪次的新對照；既有AA最佳輪由舊v3選出，這次AA重評沒有重新選輪，不能冒充同協定新對照。相同seed重訓不保證每個batch完全相同，不能承諾MPS位元組重現。

## 比較與預算

比較各組最佳EMA的AP50:95，並列五角色P／R／AP50／AP50:95，檢查Bart Recall、Maggie AP／Recall、Lisa↔Maggie混淆與背景FP。若總分提高但弱類退步，列為取捨，不直接升級。初篩同seed仍只是一次結果；有改善再提其他seed配對複驗，尚未承諾後續訓練。

依AA歷史每組約149～152分鐘，三組估7.5小時；實際並列程式與鐘錶時間。每組33600訓練batch，預期625次optimizer更新，三組100800批／1875更新。結果加備份預留30GiB，執行前不足停止。沒有並行、自動重試或CPU fallback。

## 程式與驗收

新入口src/run_label_smoothing_v4.py、設定configs/LABEL_SMOOTHING_VAL_V4.json。舊run_mps_pilot只加三處相容擴充：val v4合成驗收走640／672 EMA路徑、直接核對ComputeLoss的cp／cn平滑目標，以及training_options讀取已固定的label_smoothing（舊呼叫預設0）。未改vendor損失公式、舊preflight或放寬舊資料雜湊。新入口從AA封存train v5與已接受val v4建立自己的全量指紋，不呼叫固定244框的舊preflight。

新版程式／設定／正式val皆不同，舊GPU PASS不適用，必須重新驗本批三組。每組使用640合成正／負例各一次更新（兩次合成更新），672 batch2 EMA驗證、NMS、矩陣方向、MPS FP32存讀與分類正負目標。合成驗收不讀正式影像做模型運算，不接續合成權重。

14項新CPU測試、21項總表回歸通過。三組預設乾跑驗證資料完全相同、只有平滑係數不同，opt選項與AA實際值除路徑及平滑外一致。真實680組資料副本乾跑通過560／913／60及120／246／12、逐檔SHA與無symlink；副本與快取均留新run。原圖／正式label／舊run／官方原權重／YOLO_CVAT不變。Codex未import torch、載模型或執行GPU。

## 第一步：使用者執行三組GPU驗收

以下一個命令自動依序驗收AL→AM→AN，任何錯誤停止：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_label_smoothing_v4.py \
  --stage device-check --execute \
  --run-dir runs/diagnostics/ALAMAN_device_2026-11-12_v1
```

完成回覆GPU驗收完成，由Codex核對指紋、cp／cn、動量、存讀與輸出SHA後，才執行正式訓練。若失敗請保留新目錄與日誌，不刪除／覆寫／手改report。

## 第二步：GPU經Codex核對後才正式連跑

尚未通過新版GPU驗收，現在不要執行這段：

```bash
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_label_smoothing_v4.py \
  --stage train --execute \
  --device-report runs/diagnostics/ALAMAN_device_2026-11-12_v1/report.json \
  --run-dir runs/batches/ALAMAN_training_2026-11-12_v1
```

這個入口先核對三組GPU驗收與所有正式run皆不存在，再依序建立runs/experiments/AL001、AM001、AN001，各60輪，組間不需等待總表。任一非零錯誤立即停止，不自動重啟。批次層指令／console／report存runs/batches，單組preflight／code_snapshot／opt／輸入及effective hyp／anchors／逐輪metrics／best及last／曲線／最佳矩陣／成功或失敗日誌存各自正式run。初始化資料副本、cache與標註均在該run內，不寫回來源。

每組訓練完成核對全60輪／33600批／625更新、最佳輪與兩權重EMA MPS讀回、輸入／有效hyp與anchors，並檢查各五類真值87／39／66／34／20。三組完成後Codex統一分析與更新總表7頁、角色並排／五角色獨立頁、歷史Markdown與registry JSON／CSV；保留history、新版本、來源SHA與讀回／版面驗收。不預填AL／AM／AN結果、不使用test。
