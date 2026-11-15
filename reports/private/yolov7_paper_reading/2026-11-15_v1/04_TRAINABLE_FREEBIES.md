# 第二章B：可訓練的免費增益

## 免費的範圍

【原論文】目標是透過訓練設計提高準確率而不增加相應推論成本。Wang et al., CVPR 2023，PDF第1頁／印刷第7464頁，§1第2段；背景圖Fig.1。

【分析推論】這不表示訓練免費，也不表示E6E與tiny推論成本相同。比較對象應是採用某項技巧前後對應的部署計算圖，不是全家族都同成本。

## 規劃式重參數化

**需要。**【原論文】直接把RepConv套到有殘差或串接的網路，不保證有利。作者從梯度路徑出發規劃替換位置，並提出不含identity的RepConvN。Wang et al., CVPR 2023，PDF第4頁／印刷第7467頁，§4.1第1–2段及Fig.4。

**直覺。**【教學解說】訓練時幾條可調整的線性支路，可以在部署時整理成一條等效卷積；但「代數上能融合」與「訓練後比較準」是兩件事。

![Fig.4：替換策略](figures/main_fig04.png)

來源：Wang et al., CVPR 2023，PDF第4頁／印刷第7467頁，§4.1第1–2段及Fig.4。

**操作。** RepConv的3×3、1×1與identity支路相加後才接共同activation（活化函數）。RepConvN移除內部identity，不等於移除網路原有的外部殘差。完整融合推導見[公式文件](06_GLOSSARY_AND_FORMULAS.md)。

【官方實作C01】identity分支僅在輸入輸出通道相同且stride=1時建立；其分支是BN，不是額外可隨意加上的捷徑。C04標準版末端RepConv的通道128→256、256→512、512→1024，因此該配置未產生此identity；不能因類別名稱叫RepConv就斷言一定有三條有效支路。固定commit與程式範圍見[來源表](01_SOURCE_AND_CLAIMS.md)。

**融合條件。**【教學推導，C01及補充Fig.A6支持】BN採推論的固定統計；各支路為可對齊的線性／仿射操作，輸出空間、stride、padding、groups與通道相容；1×1核補零對齊3×3；identity寫成中心為1的核。支路內若有無法移出的非線性，一般不能直接把核相加。融合有數值精度誤差，不聲稱位元完全一致。

**證據。**【原論文】Table 4中base52.26，Fig.6(c)52.33；Table 5中W6 base54.82，RepRCSP54.85；CSP base50.81，RepRCSP50.91。Wang et al., CVPR 2023，PDF第7–8頁／印刷第7470–7471頁，§5.4.2第1–3段（第3段跨頁）；Fig.6–7及Table 4–5。Table 4為3-stacked ELAN及Fig.6(a–e)列，Table 5為YOLOR-W6／YOLOR-CSP及其替換列，AP val系列欄；COCO val2017，表內未列輸入尺寸。

【分析推論】數據顯示位置與結構很重要，增益可能小；不是RepConv在任何網路都提升，也不能把0.03點稱為已證統計顯著。

## 主頭、輔助頭與深監督

【原論文】Lead head（主預測頭）負責最終輸出；auxiliary head（輔助預測頭）協助訓練。深監督讓中間層也取得訓練引導。Wang et al., CVPR 2023，PDF第4–5頁／印刷第7467–7468頁，§4.2第1段及Fig.5(a–b)；該段跨頁。

【教學解說】輔助頭像練習時的中途檢查點，不是第二個獨立教師模型。它仍依賴真實標註，不是自動替人完成資料集標註。適用配置為本文討論的輔助頭設定；不能套到每個變體。

![Fig.5：三種分配比較](figures/main_fig05.png)

來源：Wang et al., CVPR 2023，PDF第5頁／印刷第7468頁，§4.2第2–5段及Fig.5(c–e)。

| 策略 | 分配依據與目標 | 直覺 |
|---|---|---|
| independent（獨立） | 兩頭各自預測＋真值，各自分配 | 各自決定要學哪些位置 |
| lead guided（主頭引導） | 主頭預測＋真值產生目標，提供兩頭 | 依較強主頭對齊學習方向 |
| coarse-to-fine（由粗到細） | 主頭預測＋真值；主頭fine、輔助頭較寬鬆coarse | 輔助先盡量涵蓋候選，再由主頭精緻學習 |

來源：Wang et al., CVPR 2023，PDF第5頁／印刷第7468頁，§4.2第2–5段及Fig.5(c–e)。

**粗細不是影像解析度。**【原論文】coarse透過放寬正樣本分配，讓更多格點成為候選；額外粗目標受到解碼限制。Wang et al., CVPR 2023，PDF第5頁／印刷第7468頁，§4.2第2–5段及Fig.5(c–e)。

【補充資料】Fig.A5示意一般3-NN與擴張5-NN候選；額外候選理論上需[-1,2]的中心解碼範圍，但限制為[-0.5,1.5]，使其無法完美擬合某些目標，形成動態品質上限。範圍是相對格點中心座標，不是整張圖的正規化座標。Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第4段及Fig.A5。

【官方實作C02】兩組目標分配均接收lead預測p[:nl]；輔助box、class及objectness分量乘0.25。這是固定commit的實作，不是主文提供的通用係數，也不表示每個soft class label都由lead分類機率直接蒸餾。來源見[來源表](01_SOURCE_AND_CLAIMS.md)。

**局部輔助頭。**【原論文】E6E在E-ELAN合併cardinality前的一組特徵後接輔助頭。補充Fig.A4展示普通與partial接法，不能只畫成隨便接某層。Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第3段及Table 8；base(v7-E6E)、aux、partial aux列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。 Wang et al., CVPR 2023補充資料，PDF第1頁／無印刷頁碼，§A.1.1第1–3段及Fig.A1–A4。

**證據與限度。**【原論文】Table 6：55.6→55.8→55.9→55.9 AP。Table 7：有無constraint皆55.9 AP，AP75為61.0→61.1。Table 8：56.3→56.5→56.8 AP。Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第1段及Table 6；base(v7-E6)、independent、lead guided、coarse-to-fine lead guided列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。 Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第2段及Table 7；base(v7-E6)、aux without constraint、aux with constraint列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。 Wang et al., CVPR 2023，PDF第8頁／印刷第7471頁，§5.4.3第3段及Table 8；base(v7-E6E)、aux、partial aux列，Size、AP val、AP val 50、AP val 75欄；1280、COCO val2017。

【分析推論】支持特定設定下的比較；lead與coarse-to-fine的總AP在顯示精度下相同，不能宣稱後者全面勝出。Table 8屬E6E，不能與Table 6的E6直接接成一條單變量改進鏈。

## 沿用的技巧

【原論文】§4.3明說下列原始概念不是本文提出：

- Conv-BN-activation中的BN可融合至卷積。
- YOLOR implicit knowledge（隱式知識）以加法／乘法結合特徵，可在推論前整理進參數。
- EMA（指數移動平均）模型用作最終推論模型。

來源：Wang et al., CVPR 2023，PDF第6頁／印刷第7469頁，§4.3第1段。 融合說明另見Wang et al., CVPR 2023補充資料，PDF第2頁／無印刷頁碼，§A.1.2第1–2段及§A.1.3第1段、Fig.A6–A7。

【待查證】本版不把未逐檔追溯的增強、optimizer或訓練epoch填成全家族統一設定。
