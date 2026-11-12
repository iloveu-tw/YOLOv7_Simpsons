# YOLOv7_Simpsons小組CVAT版本與操作統一標準 v1.0

日期：2026-10-25。供四人小組安裝、核對環境及對齊標註操作使用。本文件不包含姓名、密碼或原始圖片，可單獨提供給組員。

## 1. 小組先統一這些項目

| 項目 | 統一標準 |
|---|---|
| CVAT版本 | **Community自架版v2.76.0**；固定release，不使用develop／dev／latest代替 |
| CVAT原始碼／Compose | 使用v2.76.0標籤的版本 |
| CVAT UI與Server映像 | cvat/ui:v2.76.0、cvat/server:v2.76.0，包含同版Server工作程序 |
| Docker Desktop | 依作業系統選擇受支援的穩定版本，不必四人完全同版 |
| Docker Compose | 使用Compose v2的`docker compose`指令，能正確解析本版設定 |
| Windows執行方式 | Windows 11＋WSL 2＋Ubuntu＋Docker Desktop的WSL 2後端，使用Linux容器 |
| 瀏覽器 | Google Chrome |
| Project名稱 | YOLOv7_Simpsons |
| 標註方式 | 自行手動畫矩形框（Rectangle），圖片使用Shape方式逐實例標註 |
| 類別 | 固定五類及最終YOLO ID，見第5節 |
| 匯出 | 建議統一YOLO 1.1矩形偵測格式；第一次匯出需實測確認後固定選項 |

**目前主機已即時查詢確認CVAT Server為2.76.0**，2026-10-25版本API回應HTTP 200。UI與Server映像v2.76.0曾於2026-10-23唯讀盤點；本次最新API查詢只證明Server版本，不冒稱已重新盤點所有容器。其他組員的電腦尚待各自驗收。

Docker負責執行容器，CVAT負責標框，兩者版本號沒有相等關係。安裝相同Docker版本不代表CVAT版本相同，必須另核對CVAT。

## 2. Windows 11可以使用，先核對環境

| 核對項目 | 安裝前確認 |
|---|---|
| Windows | 版本、組建及更新狀態符合所選Docker Desktop的支援範圍 |
| 處理器 | 先回報Intel／AMD x64或Windows ARM；ARM需另核對映像及安裝器，不套用x64步驟保證成功 |
| 記憶體 | Docker官方列至少8 GB；本組建議16 GB以上較有餘裕，並非CVAT官方最低需求聲明 |
| 虛擬化 | BIOS／UEFI硬體虛擬化已開啟 |
| WSL | 使用WSL 2，版本符合Docker需求；目前官方列WSL至少2.1.5 |
| Linux發行版 | 本組建議Ubuntu，確認它執行在WSL 2 |
| Docker | WSL 2後端、Linux容器、Ubuntu的WSL Integration已開啟 |
| 空間與網路 | 有足夠空間下載容器與儲存圖片／標註，可連線官方下載來源 |

Windows與Mac可以共同採用相同標註規範，重點是CVAT版本、類別及匯出驗收一致。**人工標框階段不要求先安裝YOLOv7、CUDA或訓練權重。**

系統支援與需求可能更新，安裝當天應再看[Docker Windows官方需求](https://docs.docker.com/desktop/setup/install/windows-install/)，不要為了配合他人而盲目降版Docker。

## 3. 先盤點，再安裝

以下為組員自行檢查用的唯讀指令，於Windows PowerShell執行。本文件撰寫時未替組員執行。

```powershell
wsl --version
wsl -l -v
docker --version
docker compose version
docker info --format '{{.OSType}}'
docker ps --format '{{.Names}}\t{{.Image}}\t{{.Status}}'
```

驗收：Ubuntu在WSL 2；Docker daemon可連線；OSType為linux；Compose可用。`docker --version`顯示的是Docker CLI版本，Docker Desktop應另從About畫面記錄，兩者不要混填。

若已經有CVAT、其他Docker服務、相同容器名稱或8080被占用，先回報現況再決定安裝位置。另建一個資料夾不代表容器／資料庫已隔離；本版Compose有固定容器名稱，不能直接在同一Docker環境重複部署。

## 4. 新電腦的安裝參考流程

**僅供尚無CVAT服務、且已通過前述盤點的Windows組員使用。主機既有CVAT與Overhead Person專案維持原狀，不執行本節重裝。**

1. 依官方文件安裝WSL 2、Ubuntu及Docker Desktop，開啟Ubuntu的WSL Integration，再準備Git與Chrome。需重新開機時先完成重啟。
2. 開啟Ubuntu終端，將CVAT程式放在Linux家目錄中的新資料夾，固定v2.76.0。

```bash
cd ~
git clone --branch v2.76.0 --depth 1 https://github.com/cvat-ai/cvat.git cvat-simpsons-v2.76.0
cd cvat-simpsons-v2.76.0
export CVAT_VERSION=v2.76.0
git describe --tags --exact-match
docker compose config --images
```

3. 核對Git標籤為v2.76.0，CVAT的UI／Server映像為v2.76.0；其他資料庫等服務有自己的版本，不應全部改成2.76.0。只有核對無誤後，才在這個新安裝目錄執行：

```bash
docker compose pull
docker compose up -d
docker compose ps
```

4. 服務正常後，在同一Ubuntu終端建立自己的管理帳號。帳密互動輸入，不放進指令、群組訊息或回報文件。

```bash
docker compose exec cvat_server bash -ic 'python3 ~/manage.py createsuperuser'
```

5. 用Chrome開啟`http://localhost:8080/`，登入並執行第8節環境驗收。不要因為建立了帳號就直接上傳正式圖片或建立任務。

上述下載與啟動會更動組員的新電腦環境；它們是安裝說明，不是自動執行的程式。遇到錯誤先保留錯誤訊息，勿用刪Volume、清空Docker資料、重建資料庫來試錯。已有標註資料的環境升級前先另行規劃備份。

安裝依據：[CVAT官方安裝指南](https://docs.cvat.ai/docs/administration/community/basics/installation/)、[v2.76.0官方Compose](https://github.com/cvat-ai/cvat/blob/v2.76.0/docker-compose.yml)。

## 5. 五類名稱與最終YOLO ID

| 最終YOLO ID | CVAT Label名稱 | 角色 |
|---|---|---|
| 0 | homer_simpson | Homer |
| 1 | marge_simpson | Marge |
| 2 | bart_simpson | Bart |
| 3 | lisa_simpson | Lisa |
| 4 | maggie_simpson | Maggie |

名稱使用小寫與底線，依上表順序設定，形狀為Rectangle，不另外增加背景類或不明角色類，目前無額外屬性。各人新環境的Project ID與內部Label ID可以不同，**不能把資料庫Label ID當成YOLO ID**。即使建立順序相同，第一次匯出仍要按名稱核對obj.names及標註class_id。

主機已有YOLOv7_Simpsons Project #2、五類及矩形設定，尚無正式Tasks／Jobs；其他人不必追求Project ID也等於2。三集合各由一人自行標框的方向已確認，姓名、第4人角色、覆核安排與Tasks／Jobs尚未定案，先不要自行分派或上傳。

每台電腦的localhost只代表自己電腦，組員不會因為開啟localhost就看見主機的Project。各自安裝不會自動同步專案、圖片或標註，後續依核准的圖片清單與匯出清單交接。

## 6. 正式標框操作原則

任務及圖片清單核准後再開始。三集合維持train 560／val 120／test 120，不自行重新隨機切分或改檔名；同一保護組不得跨集合。1194／2393、781／1129各自維持同集合；AI試做與相關場景限制保留。

現行標註規則採已確認的v0.4，摘要如下：

| 情境 | 操作標準 |
|---|---|
| 一般角色 | 每個可辨識實例一框，類別正確；同角色多次呈現可有多框 |
| 框線 | 緊貼可見範圍，包含可見頭髮、手腳及穿戴衣帽；不刻意包入手持道具 |
| 遮擋／裁切 | 不推補看不見的身體；確定同一實例的分離可見片段合成一框，貼邊止於圖片邊界 |
| 照片／電視／鏡面 | 身份可辨且能定位者也標；只框角色，不框整個相框或螢幕 |
| 小目標 | 不設尚未驗證的固定像素門檻；原圖放大後身份與框界均可靠才標 |
| 特殊造型 | 換裝、幼年、扮裝等能可靠辨識時仍用原類別，不只憑衣色或位置猜測 |
| 身份或框界不明 | 提出具體疑義，覆核後明確決定標／不標並記理由，不自行猜類別 |
| 已核准排除片段 | 依既有結案紀錄不新增框，其他清楚主角照常標；不等於確認該片段不是主角，也不宣稱YOLO會自動忽略它 |
| 負例 | 全圖沒有符合規則的五主角才列負例；未完成標註不能冒充負例 |

原41張身份／18張同框已知疑義已有結案紀錄，不要重啟投票或擅自改寫處置；遇到新證據再依版本流程提出修正。AI框與既有來源框只作參考，不能當成自行標框成果批次匯入。

逐張完成後確認類別、漏框、重複框及框邊界，再按Save並確認儲存完成。重新開啟核對後才回報完成；是否標記Job完成、如何交叉覆核，依後續核准分工辦理。

完整規範與結案版本保留在專案文件；若轉發本文件，以上摘要可供組員先閱讀，正式作業時仍須取得指定圖片及其疑義處置清單。

## 7. 匯出與交接建議

建議統一CVAT的YOLO 1.1矩形偵測匯出；第一次由指定任務實際匯出後核對名稱、檔案結構與空標註行為，再固定選項。不假設選了YOLO就一定正確。[官方YOLO格式說明](https://docs.cvat.ai/docs/dataset_management/formats/format-yolo/)

- 儲存完再匯出，記錄CVAT版本、集合、Project／Task／Job名稱、圖片數與匯出時間。
- 保留CVAT原始匯出檔，彙整時再產生新版本，不覆寫原始交件。
- 核對五類順序與0～4 ID；每個目標的TXT列須為`class_id x_center y_center width height`五欄，座標正規化且框合法。
- 依圖片清單核對完整性；只有確認過的負例才可在彙整階段建立同名空TXT，缺檔不能直接視為負例。
- 提交的是指定集合的人工成果，不把train／val／test混成新集合，也不自行採用匯出工具產生的隨機切分。
- 本機原始碼、資料、標註、權重或憑證不放入公開Git。檔案以另行約定的管道交接，不在群組張貼帳密。

資料集ZIP匯出與CVAT Project／Task備份用途不同；是否包含圖片及是否另做備份，交件前統一確認。本次尚未建立任務或實測匯出，不能宣稱匯出驗收已完成。

## 8. 安裝後驗收與回報

使用Windows PowerShell唯讀查詢目前Server版本：

```powershell
(Invoke-RestMethod -Uri 'http://localhost:8080/api/server/about').version
```

若回應2.76.0，再核對容器映像及UI、登入狀態；API不能單獨證明所有服務都健康或匯出可用。故障時回報版本、錯誤與必要截圖，不提供密碼或完整環境變數。

- [ ] Windows版本、CPU架構、RAM已回報，WSL 2與Docker需求符合。
- [ ] Docker使用Linux容器，Ubuntu整合正常，Compose可用。
- [ ] Git標籤與CVAT UI／Server映像均為v2.76.0，服務啟動無持續重啟。
- [ ] Chrome可開啟localhost並登入，Server版本API為2.76.0。
- [ ] 沒有修改既有專案、清除Volume或因安裝遺失資料。
- [ ] 收到分工／任務核准後，才核對五類、圖片清單及開始手動標框。
- [ ] 首次標註儲存、重開與YOLO匯出驗收：待任務核准後執行，不填成已完成。

組員回報模板：

```text
組員姓名／代號：
Windows版本／組建：
CPU架構／RAM：
WSL版本／Ubuntu版本：
Docker Desktop版本／Docker CLI版本：
Docker Compose版本／容器類型：
CVAT原始碼標籤／UI映像／Server映像：
版本API結果：
Chrome登入是否成功：
既有服務、8080衝突或錯誤：
尚未完成的驗收項目：
```

## 9. 尚待確認的事項

其他組員的實際硬體及安裝結果、姓名分配、第4人角色、覆核方式、正式Tasks／Jobs、圖片上傳與交件方式仍待確認。三位共同試標目前先跳過；若恢復，從train開發用途場景選圖，不使用test練習或調參。

本文件是統一版本、操作及驗收的依據，不代表組員已安裝成功或已獲分派任務。這次只建立文件，沒有執行安裝指令、修改CVAT／Docker或開始標註。
