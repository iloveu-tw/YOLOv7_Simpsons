# 專有名詞與縮寫

| 名詞 | 中文與本專案意義 |
|---|---|
| YOLOv7 | 本專題採用的物件偵測模型；環境相容性尚待驗證 |
| CVAT | Computer Vision Annotation Tool，電腦視覺標註工具 |
| Dataset | 資料集；候選資料不等於正式訓練資料 |
| Bounding Box | 邊界框；角色物件的位置標註 |
| YOLO TXT | 每個目標一行class_id、正規化中心x／y及寬／高；五類負例不新增第六類 |
| AI annotation draft | AI標註草稿；本次由Codex視覺估框，待人類覆核，不是正式真值 |
| xyxy | 左上與右下的連續像素邊界座標；本次可見範圍框不補全不可見部位 |
| round-trip check | 座標往返檢查；由像素框轉YOLO後反算，核對數值誤差與邊界 |
| coappearance | 同框出現；本次統計至少兩種不同目標角色，同角色重複不算兩種 |
| Wilson interval | Wilson 比例信賴區間；本次用於隨機抽樣確認比例，不能涵蓋角色誤判等非抽樣誤差 |
| amodal annotation | 完整物體推定標註，包含推定的不可見範圍；目前草案建議以可見範圍為準，待小組確認 |
| SHA-256 | 檔案內容雜湊，用於完整性及完全重複驗證 |
| dHash | 差異感知雜湊，用於近似影像候選搜尋，不能保證找出所有同場景影像 |
| SIFT | 尺度不變特徵轉換；本次用於搜尋裁切、拉伸與縮放相關影像線索，結果需視覺覆核 |
| RANSAC | 隨機抽樣一致性；本次用仿射幾何一致性篩出特徵匹配線索，不等於完整場景分組 |
| provenance | 來源追溯，記錄來源、處理步驟與衍生關係 |
| manifest | 清單，記錄影像識別碼、群組、切分與標註責任等欄位 |
| label schema | 類別結構，包含共同類別名稱及必要規則；不同工具的內部 ID 不一定相同 |
| class ID mapping | 類別編號對照，將各工具的類別對應到一致的最終 YOLO 編號，防止合併時錯類 |
| dry run | 乾跑，不變更預定資料；稽核輸出須事先列明 |
| scene-aware split | 依場景群組切分，同場景不得跨訓練、驗證、測試集 |
| train／val／test | 訓練集／驗證集／測試集 |
| Project／Task／Job | CVAT 專案／任務／工作；實際分配能力須現場驗證 |
| baseline | 基線，作為後續比較的固定參考 |
| checkpoint | 模型訓練檢查點；預設不納入 Git |
| PASS／FAIL／未驗證 | 檢查通過／檢查失敗／尚無足夠證據 |
| Precision／Recall | 精確率／召回率 |
| mAP | mean Average Precision，平均精度均值；評估時須記錄 IoU 條件 |
| IoU | Intersection over Union，交集與聯集比例 |
| Confusion Matrix | 混淆矩陣 |
| M1／M2／M3 | 舊專案邏輯隔離／盤點／實體遷移階段；歷史成果未在 S0 重驗 |
| P3-5～P3-10 | 舊專案 Simpsons 資料研究階段代號，詳見 DATASET_AUDIT |
| FLANN | 近似最近鄰搜尋函式庫；本輪用於SIFT描述子的候選配對投票，不直接判定同場景 |
| scene_group_id | 初步場景群組編號；單張群組僅表示本輪未發現連結，不代表已證明獨立場景 |
| leakage_group_id | 切分保護組編號；可暫將待確認關聯保守放在同組，防止正式切分時跨集合，不宣稱已證明同場景 |
| MPS | Metal Performance Shaders，Apple GPU運算後端；本機可用，但YOLOv7完整訓練仍需相容性驗證 |
| CUDA | NVIDIA GPU運算平台；Apple M4不使用CUDA |
| Epoch | 訓練輪；訓練集走過一遍，一次實驗可包含多輪 |
| Batch size | 批次大小；每批輸入圖片數，與梯度累積後的有效批次大小不同 |
| Run | 一次實驗；保留獨立設定、版本、日誌與輸出目錄 |
| Warmup | 暖身；訓練初期逐步調整學習率等設定，實際長度也受程式iteration限制 |
| Optimizer | 最佳化器；例如SGD或Adam，依梯度更新模型權重 |
| Hyperparameter | 超參數；訓練前設定的學習率、batch、資料增強等控制項目 |
| Gradient accumulation | 梯度累積；累積多個批次的梯度後再執行一次參數更新 |
| Docker Desktop | 提供本機容器執行環境的桌面軟體，版本號不等於CVAT或Docker CLI版本 |
| Docker Compose | 依Compose設定管理多個服務；本組採docker compose指令 |
| WSL 2 | Windows Subsystem for Linux 2，在Windows執行Linux環境，供Docker後端及Ubuntu工具使用 |
| Container image | 容器映像；CVAT UI與Server要核對v2.76.0標籤，其他服務有各自版本 |
| Input hyp／effective hyp | 輸入超參數／程式縮放後參數；B001沿用A001輸入，不能把effective再次縮放 |
| Cosine learning-rate schedule | 餘弦學習率排程；總epochs改變會拉長排程，所以B001前30輪不保證等同A001 |
| Best-epoch matrix | 最佳輪混淆矩陣；由該輪EMA驗證的原始計數製圖，與最後輪矩陣分開保存 |
| Program time／wall time | 程式計時／鐘錶經過時間；分別記錄，不假設相同，不當GPU忙碌時間 |
| Per-image diagnosis | 逐圖診斷；保存各張預測與真值匹配，才能定位漏抓，類別總表或矩陣不能取代 |
| Box geometry at 640 | 圖片長邊等比例縮放至640的框尺寸描述；不是實際訓練增強後大小，不能直接當錯誤原因 |
| Unmatched truth | 未匹配真值；本專案矩陣背景列的計數，與錯類分開，不能直接當AP操作點Recall |
| Diagnostic fingerprint | 診斷指紋；核對核心與新診斷程式、設定、環境、資料與權重，歷史GPU PASS不能取代新版驗收 |
| REPRODUCTION_MISMATCH | 重現不一致；保存診斷但不當PASS，先查差異，不靠改門檻消除 |
| Candidate hint | 候選線索；描述NMS後低信心、重疊或一對一競爭，不是人工確認的漏抓原因 |
| Instance／image／scene | 框實例／圖片／場景；本次22個未匹配Bart來自2張同場景圖，不是22張獨立圖片 |
| P／R operating point | 精確率／召回率操作點；本版取五類平均F1最高位置，各組不保證同一信心，不能與固定矩陣直接混算 |

## C001提案補充｜2026-10-30

- 超參數（hyperparameter）：訓練前設定的影像尺寸、學習率、batch或loss權重等；不限於hyp.yaml欄位。
- obj（objectness）：物件存在性損失係數。輸入hyp與實際值可能不同；沿用原公式，960的預期實際值為0.7×(960/640)²＝1.575，尚未實測。
- 完整輸入方案比較：本次提案同時以960訓練與驗證，含既有obj縮放連動；比較實用方案，不單獨隔離解析度因果。

## C001驗收補充｜2026-10-30

- 名義輸入尺寸與padding形狀：C001設定960；rect驗證在pad=0.5且stride32的方形批次可達992。驗收batch2以992覆蓋此成本，不把名義設定改為992。
- 驗收範圍（device profile）：除程式雜湊，也固定實測實驗、train／val張量形狀、batch、EMA與門檻；舊320合成PASS不能代替960驗收。

## D001學習率比較補充｜2026-10-31

- lr0：正式訓練的初始基準學習率。D001輸入0.005，與合成驗收optimizer的小學習率0.0001分開。
- lrf：相對末端學習率倍率，D001維持0.1；lr0×lrf是名義末端目標，實際最後輪依排程索引紀錄核對。
- warmup_bias_lr：bias組暖身起點，D001維持0.1；因此lr0減半不代表每個batch／組別全部精確減半。


## J001結案與指標白話補充｜2026-11-02

- scale（隨機縮放強度）：增強幾何變換的縮放抽樣範圍；不等於image_size。此版公式uniform(1−scale,1.1＋scale)，0.5為0.5～1.6倍，0.25為0.75～1.35倍。
- AP（Average Precision，平均精度）：PR曲線面積，不是固定門檻的Recall，也不是圖片全對比例。
- Macro average（類別等權平均）：本專案overall P／R與mAP按五類平均，不是把所有框合併計算。
- Sample SD（樣本標準差）：三seed結果分散程度，分母n−1；不是信賴區間或統計顯著性。
- 完整參數定義／功能、Precision／Recall／IoU／AP／mAP／F1／fitness與固定門檻、最終目標及最新D／J結果，見docs/TRAINING_METRICS_GUIDE.md。
