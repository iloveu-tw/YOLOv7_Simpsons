# 程式證據與原始目錄｜2026-11-15

行號以此處副本及SHA為準，不依賴未固定的GitHub main。副本保留原始內容，未執行程式或載入模型。

| ID | 來源副本 | 原始目錄 | 可定位項目與行號 |
|---|---|---|---|
| K01 | [副本](../../reference/vendor/yolov7/cfg/training/yolov7.yaml) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/cfg/training` | `backbone:`：13；`head:`：74；`SPPCSPC`：75；`RepConv`：135,136,137；`IDetect`：139 |
| K02 | [副本](../../reference/vendor/yolov7/models/common.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/models` | `class Conv(`：99；`class SPPCSPC(`：262；`class RepConv(`：463；`def get_equivalent_kernel_bias`：509,1301 |
| K03 | [副本](../../reference/vendor/yolov7/models/yolo.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/models` | `class IDetect(`：97；`class IAuxDetect(`：311；`class Model(`：508；`def fuse(self)`：178,401,703；`def parse_model`：746 |
| K04 | [副本](../../reference/vendor/yolov7/train.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7` | `nc = 1 if`：82；`model = Model(`：95,102；`compute_loss = ComputeLoss(`：316；`if 'loss_ota' not`：383；`model=ema.ema`：453 |
| K05 | [副本](../../reference/vendor/yolov7/models/experimental.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/models` | `def attempt_load`：247 |
| K06 | [副本](../../reference/vendor/yolov7/utils/general.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/utils` | `def non_max_suppression(`：609；`x[:, 5:] *=`：654；`c = x[:, 5:6]`：683,780 |
| K07 | [副本](../../reference/src/evaluate_aa001_test_v5.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/src` | `checkpoint=torch.load`：151；`model=checkpoint`：153；`with torch.no_grad`：179 |
| K08 | [副本](../../reference/vendor/yolov7/utils/datasets.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/utils` | `def letterbox(`：984；`# BGR to RGB`：194,257,338,626 |
| K09 | [副本](../../reference/vendor/yolov7/utils/loss.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/vendor/yolov7/utils` | `class ComputeLoss:`：422；`CIoU=True`：468,606,929,1231；`self.BCEcls`：446,479,578,617；`def build_targets`：500,638,961,1287 |
| K10 | [副本](../../reference/src/se_p3_runtime.py) | `/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/src` | `def attach_se`：25；`layer = model.model[102]`：27,47 |

另附[層級形狀CSV](LAYER_SHAPES.csv)、[靜態稽核](STATIC_AUDIT.json)及[公式推導程式](static_architecture_audit.py)。圖中的通道與形狀由YAML推導，參數總數已和既有AA001 console核對；沒有新forward。

官方交叉查閱：[模型設定](https://github.com/WongKinYiu/yolov7/blob/main/cfg/training/yolov7.yaml)、[模組](https://github.com/WongKinYiu/yolov7/blob/main/models/common.py)、[模型組裝](https://github.com/WongKinYiu/yolov7/blob/main/models/yolo.py)。線上main可能更新，本機訓練快照才是本專案版本依據。
