# 第08頁圖表說明｜cls三seed：為何採用0.375

## 圖表目的

三個配對seed的嚴格AP都提升，支持保留cls0.375，但不代表所有角色的Recall都提高。

## 圖表本體

![圖08-01](P08_cls_decision_F01_v1.png)

## 圖說與必要條件

L001與AA001同seed、train v5、舊val244框，各最佳EMA。Y軸由0起；三組平均差以未取位資料計算為＋1.68點。

## 讀圖方式

統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。

## 建議擺放方式

保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。

## 可編修檔案與數據

- [P08_cls_decision_F01_data_v1.csv](P08_cls_decision_F01_data_v1.csv)
- [P08_cls_decision_F01_v1.png](P08_cls_decision_F01_v1.png)
- [P08_cls_decision_F01_v1.svg](P08_cls_decision_F01_v1.svg)

## 來源與限制

- `AA_repeats`：[來源](../reference/reports/private/S4_2026-11-08_AA_repeats_review_v1/REPORT.md)
- `AA_hyp`：[來源](../reference/runs/experiments/AA001/hyp.yaml)
- `AA_effective`：[來源](../reference/runs/experiments/AA001/hyp.effective.yaml)

若時間充足可補樣本標準差：L0011.90／AA0012.13個百分點，描述seed間分散，不當信賴區間。
