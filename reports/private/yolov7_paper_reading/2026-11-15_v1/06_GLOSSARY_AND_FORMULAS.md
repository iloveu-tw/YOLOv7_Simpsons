# 名詞、公式與推導

所有自行展開的代數標為【教學推導】，不偽稱主文印有相同式號。

## 常用名詞

| 英文 | 中文與用途 |
|---|---|
| Object detection | 物件偵測，分類與定位 |
| Real-time | 即時，需依應用延遲／吞吐要求判斷 |
| Backbone / Neck / Head | 骨幹／頸部／預測頭，功能分工 |
| Feature map / Channel | 特徵圖／通道 |
| Concatenation / Addition | 串接／逐元素相加，前者沿通道合併、後者需形狀相容 |
| Gradient path | 梯度路徑，反向傳播沿計算依賴回傳 |
| Cardinality | 特徵轉換分支的基數，此處不是類別數 |
| Group convolution / Shuffle | 群組卷積／特徵重排 |
| Re-parameterization | 重參數化，以等效參數表示部署運算 |
| Identity / Residual | 恆等映射／殘差連線；內部分支與外部捷徑要分開 |
| Lead / Auxiliary head | 主預測頭／輔助預測頭 |
| Label assignment | 標籤分配，決定哪些預測位置對應哪些真值 |
| Soft label / Objectness | 軟標籤／物件存在分數目標，不等於人工影像標註 |
| Ablation study | 消融實驗，比較移除或替換設計的結果 |
| EMA | 指數移動平均，平滑參數狀態 |
| AP / FPS / FLOPs | 平均精確率／每秒影格／浮點運算量 |

方法定位見[來源表](01_SOURCE_AND_CLAIMS.md)的E03–E09；以下COCO指標依官方評估程式補充。

## IoU、Precision、Recall

【教學解說／標準評估概念】

$$
IoU(B_p,B_g)=\frac{|B_p\cap B_g|}{|B_p\cup B_g|},\quad
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN}.
$$

\(B_p,B_g\)：預測框及真值框；TP為正確匹配、FP為未正確匹配預測、FN為未被找到真值。判定需考慮類別與IoU及一對一匹配，重複框不能都算TP。

COCO AP不能用單一門檻的P或R代替。教學化概述為：依分數排序、建立precision-recall關係，再在指定IoU及類別上彙總插值precision。

$$
AP=\frac{1}{|\mathcal C|\cdot10\cdot101}
\sum_{c\in\mathcal C}\sum_{t\in\{.50,.55,\ldots,.95\}}
\sum_{r\in\{0,.01,\ldots,1\}}\hat p_{c,t}(r).
$$

此式僅表達預設全尺度bbox AP的核心平均；實際官方程式會排除無有效真值的項目，處理ignore、crowd、area及maxDets，不能以此式取代完整評估器。\(\mathcal C\)為有效類別集合，\(\hat p\)為插值precision，r是recall取樣點。

AP50只固定IoU=.50；AP75固定.75；AP取十個IoU。APS／APM／APL是依真值面積範圍切分的AP，不是影像長邊或網路輸入尺寸。概略尺度為32²以下、32²到96²、96²以上；精確邊界處理依官方areaRng與ignore邏輯，不將邊界寫成另一套自訂互斥規則。

來源：[COCO官方cocoeval.py，固定commit，L400–545](https://github.com/cocodataset/cocoapi/blob/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9/PythonAPI/pycocotools/cocoeval.py#L400-L545)。

## 串接與卷積成本

【教學推導】空間大小相同時，\(C_{\mathrm{concat}}=\sum_i C_i\)。若全部為c通道，得到mc。對忽略bias的標準卷積：

$$
\#W=k^2C_{\mathrm{in}}C_{\mathrm{out}},\quad
MACs\approx HWk^2C_{\mathrm{in}}C_{\mathrm{out}}.
$$

k為核大小、H／W為輸出空間、Cin／Cout為通道；群組卷積需再除groups。FLOPs是否把一次乘加算兩次，依工具定義，不拿此推導直接重算原表G值。方法背景：Wang et al., CVPR 2023，PDF第3–4頁／印刷第7466–7467頁，§3.2第1–2段及Fig.3；第1段跨頁。

## Conv與BN融合

【教學推導；官方C01與補充Fig.A6支持】

對某個輸出通道，令卷積\(z=W*x+b\)，BN推論為

$$
BN(z)=\gamma\frac{z-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta.
$$

固定BN統計後：

$$
W'=\frac{\gamma}{\sqrt{\sigma^2+\epsilon}}W,\qquad
b'=\beta+\frac{\gamma}{\sqrt{\sigma^2+\epsilon}}(b-\mu).
$$

\(\gamma,\beta\)是BN可學縮放與偏移；\(\mu,\sigma^2\)是推論統計；\(\epsilon\)維持數值穩定；*為卷積。若卷積無bias則b=0。這是推論等效變換，不表示訓練中使用當前batch統計也能如此固定替換。

將各支路先融合BN後：

$$
K_{\mathrm{eq}}=K'_3+\mathrm{pad}(K'_1)+K'_{\mathrm{id}},\quad
b_{\mathrm{eq}}=b'_3+b'_1+b'_{\mathrm{id}}.
$$

identity若不存在，其項為零。1×1核置於3×3中心，其餘補零；identity核中心按通道對應置1後融合BN。非線性留在總和之後；需相容的stride、padding、groups及輸出形狀。

來源：Wang et al., CVPR 2023，PDF第4頁／印刷第7467頁，§4.1第1–2段及Fig.4。 Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.1.2第1–2段及§A.1.3第1段、Fig.A6–A7。 官方實作C01見[來源表](01_SOURCE_AND_CLAIMS.md)。

## 雙頭loss與解碼

【教學表達】\(\mathcal L=\mathcal L_{\mathrm{lead}}+\lambda\mathcal L_{\mathrm{aux}}\)，只用來說明兩種監督共同影響共享參數，不是主文原印公式。

【官方實作C02】在固定commit的ComputeLossAuxOTA中，box、class與objectness的輔助分量皆有0.25係數，再結合超參數及尺度balance。不能把簡式當完整程式。

格點中心解碼示意：

$$
u=2\,\mathrm{sigmoid}(z)-0.5\in(-0.5,1.5).
$$

z是網路預測logit，u是相對格點座標；加回grid與尺度才對應影像座標。此式不是說框只能在圖片內的[-0.5,1.5]。額外候選若需[-1,2]才能擬合，受限解碼會使其無法同樣完美匹配，這是coarse constraint直覺。

來源：Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第4段及Fig.A5。 官方C02見[來源表](01_SOURCE_AND_CLAIMS.md)。

## EMA與速度

【教學公式】\(\theta_{\mathrm{EMA},t}=\alpha_t\theta_{\mathrm{EMA},t-1}+(1-\alpha_t)\theta_t\)。不假定本文所有變體使用固定同一alpha。本文採EMA作最終推論模型：Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§4.3第1段。

【教學解說】只有在相同batch、計時邊界及序列化條件下，單張平均時間才可近似\(1000/FPS\)毫秒。大batch吞吐的倒數不等於請求端到端延遲。FLOPs／參數量也不是直接測到的FPS。
