---
item_ids:
  - gregtech:gt.blockmachines:15514
navigation:
  title: 工業電解機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15514
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業電解機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15514"/>
</GameScene>
<Color id="GREEN">工業電解機</Color> 是一臺 IV 級多方塊，用於把粉末與流體電解為子化合物或組成元素，例如把甲烷分解為碳與氫。<Color id="GREEN">工業電解機</Color> 是單方塊電解機的直接升級版，因為它擁有 280% 速度、僅需原本 90% 的 EU/t，並且每個電壓等級可提供 4 並行。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊相較舊版本，除結構本身外，唯一的變化就是現在每個電壓等級提供 4 並行，僅此而已。

## 搭建
<Color id="GREEN">工業電解機</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的電解機機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15514" /> <ItemImage id="gregtech:gt.blockmachines:15514" />
- 6-43 個 <ItemLink id="miscutils:miscutils.blockcasings:5" /> <ItemImage id="miscutils:miscutils.blockcasings:5" />
- 12 個 <ItemLink id="miscutils:blockFrameGtPotin" /> <ItemImage id="miscutils:blockFrameGtPotin" />
- 4 個 <ItemLink id="gregtech:gt.blockcasings11" /> <ItemImage id="gregtech:gt.blockcasings11" />
- 4 個 <ItemLink id="gregtech:gt.blockcasings11:1" /> <ItemImage id="gregtech:gt.blockcasings11:1" />
- 1+ 個能源倉（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意電解機機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">工業電解機</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室，其中也包括兩側的物品管道方塊。不過如果想讓兩臺機器在共牆時交換這兩側管道的位置，就必須先把其中一臺控制器水平翻轉一次，方法是潛行手持扳手右鍵控制器。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">工業電解機</Color> 是單方塊電解機的直接升級版，因為它擁有 <Color id="GREEN">280%</Color> 速度、僅需原本 <Color id="BLUE">90%</Color> 的 EU/t，並且每個電壓等級可提供 <Color color="#ed6401">4</Color> 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |