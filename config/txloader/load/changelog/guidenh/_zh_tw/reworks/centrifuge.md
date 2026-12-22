---
item_ids:
  - gregtech:gt.blockmachines:15512
navigation:
  title: 工業離心機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15512
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業離心機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15512"/>
</GameScene>
<Color id="GREEN">工業離心機（IC）</Color> 是一臺 EV 級多方塊，用於將粉末、流體及其他物品離心分解為組成部分。它是單方塊離心機的直接升級版。到了 ZPM 階段，它會被 <Color id="RED">離心中樞-2737</Color> 取代。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊本次改動相對較小：底座結構更大，因此倉室與匯流排的擺放空間更充裕。除建造成本和新結構外，機器功能本身沒有變化。

## 搭建
<Color id="GREEN">工業離心機</Color> 只使用一種機械方塊，但結構中還需要 <Color id="RED">大型篩選格柵</Color> 和 <Color id="BLUE">埃格林鋼框架</Color>。匯流排與倉室可以替換結構中的任意機械方塊。機器 <Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。用螺絲刀右鍵控制器可關閉動畫。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /><ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15512" /><ItemImage id="gregtech:gt.blockmachines:15512" />
- 6-32 個 <ItemLink id="miscutils:miscutils.blockcasings" /><ItemImage id="miscutils:miscutils.blockcasings" />
- 24 個 <ItemLink id="miscutils:blockFrameGtEglinSteel" /><ItemImage id="miscutils:blockFrameGtEglinSteel" />
- 18 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:6" /><ItemImage id="miscutils:gtplusplus.blockcasings.2:6" />
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">工業離心機</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">工業離心機</Color> 是單方塊離心機的直接升級版，因為它擁有 225% 速度、僅需原本 90% 的 EU/t，並且每個電壓等級可提供 6 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 6 | 12 | 18 | 24 | 30 | 36 | 42 | 48 | 54 | 60 | 66 | 72 | 78 | 84 | 90 |