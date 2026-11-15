# YOLOv7架構圖與引用圖說

三圖均依本機標準YOLOv7設定自行重繪，未載入模型或權重。PNG供閱讀、SVG供後續排版；引用原論文的頁段位置與本機程式證據分開記錄。

## F01 v2｜標準YOLOv7三尺度資料流

![三尺度資料流](F01_standard_architecture_v2.png)

[SVG](F01_standard_architecture_v2.svg)

修正：明列Backbone 0–50、Neck 51–101、RepConv 102–104及Head 105四區；補上105獨立方塊及三條輸入箭頭。105內部三分支各自預測，不直接串接空間尺寸不同的輸入特徵。圖內3×H×W×10是省略batch的重排後輸出形狀；解碼只發生於推論。

圖說：以640×640方形輸入作靜態解說，列出Backbone來源、SPPCSPC、雙向融合及RepConv→IDetect。C×H×W為通道、高、寬；24、37等數字是YAML節點，非論文層號。圖中略去中間Conv／Concat細節，完整接線見[程式證據K01–K03](CODE_EVIDENCE.md)與[逐節點表](LAYER_SHAPES.csv)。三尺度共享一個IDetect模組，不是三個輔助頭。真實矩形驗證輸入不一定640方形。

此圖是本機拓撲圖，沒有對應的原論文同名圖號；主／輔助頭概念對照原文PDF4–5／印刷7467–7468，§4.2第1段及Fig.5(a)(b)，見[P05](CITATION_MAP.md)。

## F02｜本機ELAN式聚合區塊

![不同深度路徑聚合](F02_ELAN_style_block_v1.png)

[SVG](F02_ELAN_style_block_v1.svg)

圖說：來源3分成4與5，5經6→7→8→9；節點10沿通道串接[9,7,5,4]，11融合。虛線是被選輸出送至Concat，不是額外學習分支。本機靜態接線見K01／K02；概念比較原論文PDF3／印刷7466，§3.1第1–2段、Fig.2(c)(d)及圖說。此圖不代表完整E-ELAN的expand／shuffle／merge設計；其E6→E6E使用說明位於PDF6／印刷7469，§5.1第2段。[原論文定位P02、P12](CITATION_MAP.md)。

## F03｜本機RepConvN式配置與可選融合

![無identity分支的RepConv](F03_RepConvN_fusion_v1.png)

[SVG](F03_RepConvN_fusion_v1.svg)

圖說：節點102以128→256為例，3×3與1×1卷積分支各接BN，相加後SiLU。三個RepConv的輸入輸出通道皆不同，因此沒有identity BN分支。下方是固定BN統計後的可選部署融合原理，並非本次已執行融合或測過FPS。

原論文：PDF4／印刷7467，§4.1第1–2段、Fig.4；BN融合另見PDF6／印刷7469，§4.3唯一正文段第(1)項。[定位P04、P08](CITATION_MAP.md)。本機程式：K02／K03；固定EMA評估載入路徑K07。[程式證據](CODE_EVIDENCE.md)。

[完整分析](REPORT.md)｜[回研究索引](README.md)


### 歷史圖保留

[F01 v1 PNG](F01_standard_architecture_v1.png)｜[F01 v1 SVG](F01_standard_architecture_v1.svg)。v1未標出Neck區域，105只以文字註記；目前閱讀請使用上方v2，舊版不覆寫。
