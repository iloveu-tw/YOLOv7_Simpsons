# K001提案：只提高obj損失權重

## K001已實作與CPU乾跑通過，待使用者新版GPU驗收｜2026-11-02（目前有效）

使用者已確認obj0.7→1.0及三seed各60輪預算。新增src/run_k001_obj.py、configs/K001.json、configs/hyp.K001.yaml，唯一輸入hyp差異obj，有效obj1.0／cls0.01875／box0.05；其餘保持D的640／lr0.005／scale0.5／mosaic1／原anchors及評估協定。固定20261029／20261102／20261103，配對既有三個D、不重跑D；每組同官方原權重重新開始，不接D／J／前組或合成權重續訓。

111項不同CPU測試（入口16＋總表20＋歷史75）、5個假命令控制流程、zsh語法、三組資料乾跑與來源快照讀回PASS。入口／乾跑未import torch；歷史CPU回歸含假張量／Fake輸出／最小假元件存讀，沒有YOLO權重載入、模型推論、GPU或optimizer更新。train560／890框／60空、val120／244框／12空，test封存；本次沒有新增審圖或標註稽核。

K001為既有51份核心加3份新入口／設定，共54份來源，三個獨立指紋已封存。共用run_mps_pilot、I／J入口、vendor及診斷保持；只對training_registry.py補K001固定trial／GPU ID辨識，collect與既有JSON逐值相同，CSV／Excel／review_notes及總表v2六頁36筆不變。歷史PASS保持原範圍，K001尚未MPS實測，不能用歷史GPU報告替代。

現在由使用者依docs/K001_TRAINING_PLAN.md第2步，以caffeinate啟動reports/private/S4_2026-11-02_K001_preparation_v1/run_device_checks.sh。先核對全部新目錄與三組當前／封存54份來源／資料完全相同，再依序三個合成GPU驗收，任一失敗立即停止。每組MPS FP32／fallback0，正空例640／有限loss梯度／兩次合成更新、EMA2、672 batch2驗證、實際有效obj1.0、NMS／原矩陣與FP32存讀；正式圖片更新0，合成分數不作正式成績。三個device及三個正式run交付時均未建立。

完成後Codex先純CPU核對新版GPU結果，才提供三組正式訓練連跑命令；約7.5小時／13.92GB另留緩衝僅為估計。正式全三組完成或中斷後統一分析更新總表，保留history與新版本、讀回與版面驗收。仍依提案六項配對條件及五類／Lisa↔Maggie／FP／空圖／時間判讀，obj改變後加權loss大小不直接作能力證據。本輪最多此一新方案／三seed，不自動追加參數／輪數／seed。

完整準備reports/private/S4_2026-11-02_K001_preparation_v1/REPORT.md及audit／preflight_summary／code_snapshot／launcher_tests／delivery_audit。D仍方案候選、未選最終checkpoint，K001成績空白，test不匯入／推論／選參數；原圖／人工label／身份／分組／原權重／舊run／YOLO_CVAT保持，沒有安裝、Docker／CVAT或Git提交上傳。以下提案待確認文字為歷史，已由本節取代。

狀態：PROPOSED_PENDING_APPROVAL｜2026-11-02。使用者要求接續前項作業，本輪完成具體提案；obj數值與三次訓練預算仍待確認，尚未實作、GPU驗收或啟動。沒有新執行指令。

## 目的與白話說明

以D為基準，測試唯一輸入變更obj 0.7→1.0，確認調整「物件存在判斷誤差在總loss的比重」是否能改善反覆出現的漏抓，同時保住整體與弱類表現。

像老師把「判斷這裡有沒有角色」這道題的扣分比重提高；不是調低推論conf門檻，不是把角色分類cls權重提高，也不是強迫所有預測信心變大。obj同時作用於正例與背景的objectness loss，透過共同網路參數也可能影響分類、定位及FP，方向須由實驗驗證。obj_pw仍維持1.0，不混入另一項正例加權。

1.0相較0.7是約42.86%的權重增幅，只是一次清楚可比的對照值，不是由診斷估計出的最佳值。程式為lobj *= hyp['obj']後與box／cls loss相加；已核對本機ComputeLoss及[官方損失程式](https://raw.githubusercontent.com/WongKinYiu/yolov7/main/utils/loss.py)。實作仍以本機封存原碼為準，不更新vendor或套件。

## 已有證據與尚未知的原因

D三seed逐圖診斷已結案：Bart66真值有26三次都未正確、21三次未匹配；801／180同場景22個Bart正確0／1／1，其中17三次皆未匹配。各seed有11／9／11個Bart未匹配真值保有足夠重疊但低信心同類候選；其餘也有未保存到符合重疊要求候選的情形。Maggie20個真值有5個三次皆未匹配、6個正確與否會變。

這支持測試一個尚未比較的loss面向，但沒有證明obj不足。存檔conf為objectness×class confidence，不能拆出是哪項偏低，也沒有NMS前／conf.001以下的原始輸出。對分類錯誤、局部外觀或定位不準，提高obj可能沒幫助，FP也可能增減。不把畫中畫／局部角色／背面誤抓當成label錯誤，不改label或切分。

來源：reports/private/S4_2026-11-02_D_seed_val_review_v1/REPORT.md與summary／audit；本提案不重跑診斷或新增審圖。

## 唯一變更與固定條件

| 項目 | D對照 | K001提案 |
|---|---|---|
| 輸入obj | 0.7 | 1.0 |
| 640／三層下有效obj | 0.7 | 1.0 |
| epochs／image_size | 60／640 | 相同 |
| SGD lr0／lrf | 0.005／0.1 | 相同 |
| 輸入box／cls | 0.05／0.3 | 相同 |
| 有效box／cls | 0.05／0.01875 | 相同 |
| obj_pw／fl_gamma | 1.0／0 | 相同 |
| scale／mosaic | 0.5／1.0 | 相同，不沿用J的scale0.25 |
| train batch／val batch／workers | 1／2／0 | 相同 |
| warmup_epochs／loss_ota | 3／0 | 相同 |
| anchors／autoanchor | 原anchors／停用重估 | 相同 |
| 執行環境 | 原Python3.13.7、MPS FP32、禁止CPU fallback | 相同 |

其餘D輸入hyp、cosine排程、資料增強與評估設定全部維持；兩方案同60輪，因此排程不主動變更。使用D的輸入hyp，僅改obj，不能用hyp.effective.yaml當輸入重複縮放。每次從同一官方weights/pretrained/yolov7_training.pt重新開始，不接D、J、先前seed或合成權重續訓。

train560／890框／60空TXT用於學習與更新；val120／244框／12空TXT用於每輪EMA驗證、選最佳及比較。身份、場景與1194／2393同集合保持。test120封存、不匯入正式labels/test、不推論／選參數。原圖、人工label、官方原權重、舊run及YOLO_CVAT不變。

## 三seed配對與時間預算

| 新trial（尚未建立） | seed | 直接沿用的D對照 |
|---|---|---|
| K001_S20261029 | 20261029 | D001最佳56輪 |
| K001_S20261102 | 20261102 | I001_D_S20261102最佳58輪 |
| K001_S20261103 | 20261103 | I001_D_S20261103最佳48輪 |

只新增三次獨立60輪，不重跑D、不換seed。seed是固定配對區組，實驗因素只有obj；同seed不保證MPS逐位一致。三次結果全列，不挑最高一次代表方案；原探索seed與後兩seed另列，三次不宣稱統計顯著。

參考既有640／60輪約150分鐘／次，三次約450分鐘（7.5小時），實際可能不同；GPU驗收與準備另計。原三個D run邏輯大小各約4.64GB，預估新三組約13.92GB另留驗收／備份緩衝，不刪舊權重。程式計時與鐘錶經過分列。使用者提供11月2日晚及11月3日白天可運算，實際開始以使用者執行時間為準，不因可用時段就改成更多輪或更多方案。

## 預定流程與產物（確認後才實作）

1. Codex準備獨立K001 Python入口、固定三trial設定、輸入hyp及測試，與D實際opt／hyp／effective／anchors／程式快照逐項比對。保留既有A～J及歷史報告，僅做必要變更，不直接改舊命令硬跑。
2. 先做不啟動模型的CPU測試與資料乾跑：唯一obj差異、有效obj1.0／cls0.01875、資料與seed、環境、權重SHA、不覆寫／symlink／不續訓保護。新run不預建，乾跑稽核存明列的新目錄。
3. 使用者執行新版MPS FP32合成GPU驗收：本trial的來源指紋、seed、正／空例loss與有限梯度、實際obj1.0、合成optimizer更新與EMA、640／batch2 padding、NMS／原矩陣、FP32存讀均須通過；合成成果不能作正式成績或正式起始權重。具體追蹤清單與合成細節實作後固定。
4. Codex核對報告後提供一條caffeinate命令，依三seed順序連跑正式訓練，任一失敗立即停止，不背景排程、不並行、自動重試、跳過或續訓。由使用者執行GPU，不需中途等待總表更新。
5. 完成或中斷後Codex一次核對已產生的來源／資料／權重SHA、環境版本、指令、輸入／有效hyp、anchors、逐輪／五類／曲線／最佳與最後權重／矩陣／時間與日誌，統一更新六頁總表、history與新版本，做讀回及版面驗收。不填未完成成績、不用0代替缺組。

原I／J訓練及D兩seed診斷的PASS只適用當時來源與有效hyp，不代表K的obj1.0已驗收。若實作改動追蹤檔，重新確認影響與新版驗收；不改舊報告、不放寬雜湊檢查。正式GPU／訓練不由Codex啟動。

## 評估與候選升級條件（先固定，後看結果）

每個run以既定fitness=0.1×mAP50＋0.9×mAP50:95選最佳EMA，非一律最後輪；三seed平均／樣本SD／範圍與逐對K−D差全列，不挑seed。AP conf=.001／NMS IoU=.6／v5_metric=False；矩陣conf=.25／匹配IoU=.45、列預測欄真值，保留原始計數，不能混算Recall。

沿用先前相對D的六項升級條件：三seed平均mAP50:95高於D、至少兩對提高、Bart Recall平均不低於D、Maggie AP50／AP50:95／Recall平均各不低於D。另檢視全部五類、Lisa↔Maggie、FP與空圖、變異及時間成本；達門檻也不自動選最終checkpoint。

D參考均值：mAP50:95約64.58%、Bart Recall56.57%、Maggie AP50 66.21%／AP50:95 47.05%／Recall59.99%。以上只供閱讀，實際用封存未四捨五入值比較，不是新設80%／90%的結束門檻。固定矩陣FP D為30／33／31，若新平均FP增加須明列代價，不自動視為可採用；不能只因Recall增加而忽略錯類與FP。

obj權重不同會直接改變加權train／val obj loss與總loss的數字，因此不能只比較加權loss高低判定優劣；主要依同協定AP、各類與原始矩陣。提高obj不保證predicted confidence單調增加，單一hyp變更亦可能改變分類／定位，應作完整方案比較。

## 停止條件與目前界線

本輪提議上限一個新方案／三seed；這個預算仍待使用者確認。技術失敗保留failed／console及部分成果並停止，先分析，不自動換seed／CPU／尺寸／batch補跑。三次完整比較未達條件，就保留D並停止本輪猜測式搜尋，不自動試obj中間值、再加輪或下一個參數。另有取捨時先報告，由使用者確認是否值得採用，不以test追分。

本輪只有提案、私密spec／來源稽核與交接更新；沒有建立configs/K001.json、hyp.K001.yaml或可執行入口，沒有GPU／正式run、沒有新成績。總表v2六頁36筆／registry保持。等待使用者確認obj0.7→1.0、三seed各60輪及約7.5小時／14GB預算後才實作。
