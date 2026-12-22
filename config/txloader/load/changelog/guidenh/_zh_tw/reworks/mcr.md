---
navigation:
  title: 巨型化學反應釜
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15515
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-23
---

# 巨型化學反應釜

<GameScene wrap="square">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15515"/>
</GameScene>
<Color id="GREEN">巨型化學反應釜</Color> 是一臺 LuV 級多方塊，用於執行規模更大、要求更高的化學反應。<Color id="GREEN">MCR</Color> 是 <Color id="GREEN">大型化學反應釜</Color><ItemImage id="gregtech:gt.blockmachines:1169"/> 的直接升級版，因為它提供 <Color id="RED">256</Color> 並行、支援 <Color id="GREEN">多安能源倉和雷射靶倉</Color> 以進行重度超頻，並且擁有 <Color id="BLUE">無限制</Color> 的跨級超頻能力。這意味著只要供電足夠，它就能執行任意電壓等級的配方。由於擴充性極強，通常不需要建太多臺。

<br clear="all"/>

> [!NOTE]
> 巨型化學反應釜的主要改動如下：
> - 倉室限制已被移除，因此現在可以把任意倉室放在任意機械方塊位置上！（整機仍然只能放 1 個能源倉）
> - 新增了一套覆蓋紋理，用來和 <ItemLink id="gregtech:gt.blockmachines:1169" /> 區分
> - 可選的 <ItemLink id="gregtech:gt.blockcasings5:13" /> <ItemImage id="gregtech:gt.blockcasings5:13" /> 現在會在機器執行時發光


## 搭建
<Color id="GREEN">MCR</Color> 有一個分級結構部件。玻璃決定可用能源倉的最高等級，但不會限制安培數。核融合線圈方塊也可以按需替換為永恆加熱線圈。倉室和匯流排可以替換結構上任意位置的 <Color id="GREEN">化學惰性機械方塊</Color>。<Color id="GREEN">支援多安能源倉和雷射靶倉</Color>，便於進行重度超頻，但後者至少需要 UV 級玻璃。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並使用子通道 `glass` 指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15515"/><ItemImage id="gregtech:gt.blockmachines:15515"/>
- 0-79 個 <ItemLink id="gregtech:gt.blockcasings8"/><ItemImage id="gregtech:gt.blockcasings8"/>
- 64 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 28 個 <ItemLink id="gregtech:gt.blockcasings8:1"/><ItemImage id="gregtech:gt.blockcasings8:1"/>
- 7 個 <ItemLink id="gregtech:gt.blockcasings4:7"/><ItemImage id="gregtech:gt.blockcasings4:7"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">MCR</Color> 的每個側面都可以共牆，以節省機械方塊與倉室。不過不要共用能源倉，因為只要還有並行或超頻空間，這臺機器就會儘可能拉滿安培輸入。

## 使用
<Color id="GREEN">MCR</Color> 是大型化學反應釜的直接升級版，因為它提供 256 並行、支援多安能源倉和雷射靶倉以進行重度超頻，並且擁有無限制的跨級超頻能力。這意味著只要供電足夠，它就能執行任意電壓等級的配方。