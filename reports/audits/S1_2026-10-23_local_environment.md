# 本機 Docker／CVAT 唯讀核對

日期：2026-10-23（Asia/Taipei）。使用者確認「四人各自在個人電腦使用 CVAT」，並授權唯讀確認自己的已安裝環境。

## 結論

**PASS：本機已安裝、Docker daemon 可連線、CVAT 容器執行中，首頁及版本 API 可回應。** 使用者本機無需重裝。這不代表登入、權限、標註或匯出合併已驗收；其他三台未確認。

| 項目 | 實測值 |
|---|---|
| 系統 | macOS 27.0，Build 26A428，arm64 |
| 機型／處理器 | Mac16,10／Apple M4 |
| 記憶體 | 25,769,803,776 bytes（24 GiB） |
| Docker 用戶端 | 28.4.0，build d8eb465 |
| Docker daemon | 28.4.0 |
| Docker Compose | v2.39.2-desktop.1 |
| 相關容器數 | 18，均 Up；其中一項另有 healthy 標示，不推定全部皆通過健康檢查 |
| UI／Server 映像 | cvat/ui:v2.76.0／cvat/server:v2.76.0 |
| localhost 首頁 | HTTP 200，text/html |
| localhost 版本 API | HTTP 200，version 2.76.0 |
| 127.0.0.1 首頁／版本 API | HTTP 404；不調整路由 |

CVAT 相關容器名稱：cvat_ui、cvat_vector、cvat_worker_chunks、cvat_worker_consensus、cvat_worker_export、cvat_worker_webhooks、cvat_worker_quality_reports、cvat_server、cvat_worker_annotation、cvat_worker_utils、cvat_worker_import、cvat_db、cvat_redis_inmem、traefik、cvat_grafana、cvat_redis_ondisk、cvat_clickhouse、cvat_opa。

容器列出代理連接埠 8080／8090，本輪只對 8080 的首頁與版本 API 發出 GET，未對 8090、資料庫或其他容器發起功能操作。

## 可重現查詢

```sh
sw_vers
uname -m
sysctl -n hw.model hw.memsize machdep.cpu.brand_string
docker --version
docker compose version
docker info --format '{{json .ServerVersion}}'
docker ps -a --format '{{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}'
curl --silent --show-error --connect-timeout 3 --max-time 8 --write-out '\nHTTP_STATUS=%{http_code}\n' http://localhost:8080/api/server/about
curl --silent --show-error --connect-timeout 3 --max-time 8 --output /dev/null --write-out 'HTTP_STATUS=%{http_code}\nCONTENT_TYPE=%{content_type}\n' http://localhost:8080/
```

## 邊界與未驗證事項

- 初次 sysctl／Docker socket 查詢被沙箱拒絕；初次 HTTP 連線失敗。取得允許後唯讀重試成功。未將初次空版本或 HTTP 000 當作未安裝。
- 改用 localhost 後 HTTP 200；127.0.0.1 的 404 僅記為主機名稱入口差異，不宣稱已檢查代理規則。
- 未讀取容器環境變數、憑證、Docker Compose 或 Volumes 內容，未登入、讀寫標註或操作 Overhead Person，未安裝／重啟／重新部署。
- 未驗證帳號、Simpsons 資源、Jobs、匯入、標註、匯出、四人合併或訓練；不推定其他成員已完成安裝。
- 決策與結果已記入當日日誌、HANDOFF、TODO 及技術手冊。正式分工仍須先討論確認。
