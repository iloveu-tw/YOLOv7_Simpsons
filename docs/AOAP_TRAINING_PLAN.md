# AO001／AP001：anchor_t配對門檻比較

## AO／AP新版GPU驗收核對PASS，可由使用者正式連跑｜2026-11-13

使用者完成AO001／AP001 device-check，Codex純CPU核對當前／封存指紋af5a84791de60fda502b92a2c88f623407f8866140ae1ccdcc014c8817ff41ef、116份程式快照、16份輸出SHA、官方權重及資料、兩組有效hyp與anchor配對數[15,15,20]／[15,25,35]、空例0、3種圖表釋放、640正空有限梯度與參數更新、SGD動量／衰減、672batch2 EMA2、NMS與原始矩陣、FP32存讀及兩合成權重ZIP CRC全部通過。MPS FP32／fallback0，每組2次合成更新、正式影像更新0。程式19.4106秒／鐘錶19.4078秒，合成0分不是模型品質成績。

AO001／AP001正式目錄及批次目錄確認不存在，30GiB空間門檻通過。使用者現在執行reports/private/S4_2026-11-13_AOAP_device_review_v1/training_command.txt即可依序兩組各60輪；anchor_t為3／5，沿用AL001（4）歷史對照，同seed20261029／640／平滑0／train v5 560圖913框60空／val v4 120圖246框12空，其餘設定固定。每組獨立從官方權重開始，不接合成／AL／前組權重；失敗停止，不覆寫、不隱含續訓、不轉CPU，不用test。預估合計約5小時，非保證。

驗收報告同目錄REPORT.md與audit.json；LATEST_ANCHOR_THRESHOLD_V4.json、LATEST_TRAINING_RECORDS.json與計畫已更新。正式成績目前仍空白，兩組完成後一次分析五角色與時間、更新兩Excel內三類表格。未新增審圖，Codex未import torch／執行模型或GPU，原run／資料／權重未變。

日期：2026-11-13。使用者選定兩組3／5，沿用AL001（4）對照；已準備CPU入口，尚未GPU驗收或訓練。

## 目的與單一變更

| 實驗 | anchor_t | 功能 | 對照 |
|---|---:|---|---|
| AL001（已完成） | 4 | 原有配對範圍 | val v4最佳EMA56，mAP50:95 64.72% |
| AO001（待驗收） | 3 | 收緊寬高比例配對，較相近的預設框負責學習 | AL001 |
| AP001（待驗收） | 5 | 放寬配對，增加可負責學習的預設框 | AL001 |

anchor_t不是信心分數、IoU門檻，也不會改動原anchors。實際ComputeLoss.build_targets以人物框與anchor寬高各自雙向倍率的最大值＜anchor_t篩選，再擴增鄰格。依據本地vendor/yolov7/utils/loss.py:500及[官方原始碼](https://github.com/WongKinYiu/yolov7/blob/main/utils/loss.py)。放寬可能增加正例與定位負擔；收緊可能減少不合適配對，也可能讓部分框缺少配對，結果待測，不能保證提升。

純CPU幾何檢查（train913框、640等比縮放、無增強）平均配對anchors：3為2.83、4為3.90、5為4.69。3有2個Homer框無配對，4／5為0；這不是實際mosaic訓練正例數或模型Recall。沒有依val／test幾何挑選這兩個值。

## 固定設定與資料

兩組60epochs／640／train batch1／val batch2／workers0／seed20261029／SGD lr0=.005、lrf=.1、momentum=.937、weight_decay=.0005、warmup3。box=.05、obj=.7、cls輸入.375（實際.0234375），loss_ota0、fl_gamma0、label_smoothing0。其餘資料增強與AL輸入hyp一致。train v5 560圖／913框／60空，val v4 120圖／246框／12空，切分及原anchors固定、不自動重估，EMA及既定fitness=.1×AP50+.9×AP50:95。AP conf.001、NMS IoU.6、v5_metric=False；矩陣conf.25、匹配IoU.45，列預測欄真值。

每組各從weights/pretrained/yolov7_training.pt重新開始，不使用AL／AO權重續訓。MPS FP32、fallback0，無MPS即停止。test不參與。

## 程式與版本驗收

入口src/run_anchor_threshold_v4.py，批次設定configs/ANCHOR_THRESHOLD_VAL_V4.json；單組configs/AO001.json、AP001.json，輸入hyp.AO001.yaml、hyp.AP001.yaml，只改anchor_t，不使用effective作輸入。

共用run_label_smoothing_v4入口新增指定流程派送與分組結案驗證；原AL／AM／AN的舊vendor檢查仍會拒絕新版程式。run_mps_pilot只加合成anchor配對探針。vendor/utils/metrics.py只有3處fig.savefig後加plt.close(fig)，不改矩陣、AP或訓練數值。原程式保存在本次準備目錄before/及各舊run快照。新版preflight逐字檢查metrics差異只包含這3處close，所有其他vendor來源仍與AL相符，並重新雜湊當前入口／設定。

上述修正使舊GPU報告失效；不改寫歷史PASS，不放寬指紋。新驗收需涵蓋兩組實際ComputeLoss.build_targets的合成正例／空例數、3種存圖釋放、640正空合成各1次更新、SGD動量／衰減、672 batch2 EMA驗證與FP32存讀。正式圖片optimizer更新必須0。

## 由使用者執行的順序

先執行下列GPU驗收，一個指令依序兩組；不是正式訓練：

```zsh
cd /Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons
/usr/bin/caffeinate -i /Users/mini_summer_x/.pyenv/versions/3.13.7/bin/python3 -B src/run_anchor_threshold_v4.py \
  --stage device-check \
  --execute \
  --run-dir runs/diagnostics/AOAP_device_2026-11-13_v1
```

完成回覆「GPU驗收完成」，Codex先核對report、console、快照與當前指紋、實際hyp、配對及存讀結果，再提供正式train串接指令。正式目錄預定runs/experiments/AO001、AP001；批次runs/batches/AOAP_training_2026-11-13_v1。任一路徑已存在即停止，不刪除、覆寫或隱含續跑；失敗需先檢查再另版。

預估兩組約5小時，依上一批約147分／組估算，非保證。正式連跑AO成功結案後才開始AP；任一失敗立即停止。兩組完成後一次分析與更新總表、角色並排及五個獨立分頁。

## 預期產物與判讀

每組保存指令、Python／套件／程式／資料／官方及產出權重SHA、輸入與有效hyp、原anchors、60輪指標、最佳／最後EMA權重、五角色四項成績、原始矩陣及曲線、console與成功或失敗報告。正式成績目前留空。

主要比較同val v4的最佳EMA mAP50:95，並檢查Bart Recall、Maggie AP／Recall、Lisa↔Maggie及時間成本。AL僅單seed歷史對照，且本批多了不改數值的繪圖釋放修正；小差距不直接歸因參數。初篩有改善才提配對seed複驗，不把選到的最好一組視作已證明優勝。AA既有v4重評67.54%保留參考，但不當本輪同步對照。

AA／AL差異CPU追查見reports/private/S4_2026-11-13_anchor_threshold_proposal_v1/audit.json：資料順序、前10個訓練預覽SHA、hyp與60輪lr／更新數一致，第一輪訓練loss已有小差異；原因未定，缺乏逐batch張量／RNG軌跡不能定位。這次不為該差距盲目重跑全部舊實驗。
