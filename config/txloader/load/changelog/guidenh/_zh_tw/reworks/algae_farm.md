---
item_ids:
  - gregtech:gt.blockmachines:15545
navigation:
  title: 藻類農場
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15545
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 藻類農場

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15545"/>
</GameScene>
<Color id="GREEN">藻類農場</Color> 是一臺 MV 級多方塊，用於培育不同種類的藻類。<Color id="GREEN">藻類農場</Color> 除電力外不需要任何輸入，也不會產生汙染。每輪執行的時長，以及產出的藻類種類與數量，都取決於能源倉的等級。許多產物並非必定產出，而是只有 90% 的機率出現。你還可以選擇透過輸入匯流排供應堆肥，使機器的產出等級額外提升一級。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 分級玻璃：現已成為結構要求的一部分，UMV 玻璃可解鎖所有更高等級
> - 供電：該結構現在 <u>__必須供電__</u>
> - 速度：每輪產量與執行速度現在取決於供電等級，而不再取決於結構中的機械方塊等級

## 搭建
<Color id="GREEN">藻類農場</Color> 有一個分級結構部件。玻璃決定能源倉允許的最高等級；若使用 UMV 等級玻璃，則可移除這一限制。匯流排和倉室可以替換結構中任意位置的藻類機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，並且只能安裝 <u>__一個__</u> 普通能源倉。機器內部的水只需一次性灌滿作為啟動成本，可以透過蓄水倉或輸入倉注入。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/> <ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15545"/><ItemImage id="gregtech:gt.blockmachines:15545"/>
- 20+ 個藻類機械方塊
- 6 個不鏽鋼框架
- 68 個任意等級玻璃（相同等級）
- 1 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 1+ 個輸入倉或蓄水倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />

### 共牆
<Color id="GREEN">藻類農場</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">藻類農場</Color> 除電力外不需要任何輸入，也不會產生汙染。每輪執行的時長，以及產出的藻類種類與數量，都取決於能源倉的等級。許多產物並非必定產出，而是只有 90% 的機率出現。舉例來說，一臺 HV 級藻類農場必定產出 1 個褐藻，並有 90% 的機率再額外產出 4 個，也就是每輪最多 5 個，平均每秒約 0.066 個。

請注意 LuV 及以上階段的成長幅度會明顯改善。此時配方時長會在每個等級都減半，而不再只是簡單減少 10 秒，因此平均藻類產量會大幅提升。最末一級目前還無法實際獲得，因為目前沒有可合成的 UXV 以上能源倉。

你還可以選擇透過輸入匯流排供應 GT++ 堆肥，使機器的產出等級人為提升一級。例如，一臺 MV 級藻類農場便可以產出褐藻，並把配方時長從 80 秒縮短到 70 秒。每次執行所需的堆肥數量會隨等級翻倍，最高為 128 個。

這些藻類本身主要會在 <Color id="GREEN">埃克森美孚化工廠</Color> <ItemImage id="gregtech:gt.blockmachines:998"/> 中使用，作為甲烷、硫酸、乙烯和氨的可再生替代來源。褐藻也會用於製造冶煉 MAR-Ce-M200 錠所需的氯化鋰，而紅藻則會用於製造海晶碎片。