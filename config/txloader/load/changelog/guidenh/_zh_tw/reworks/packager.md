---
item_ids:
  - gregtech:gt.blockmachines:15513
navigation:
  title: 亞馬遜倉庫
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15513
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-16
---

# 亞馬遜倉庫

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15513"/>
</GameScene>
<Color id="GREEN">亞馬遜倉庫（AWD）</Color> 是一臺 IV 級多方塊，用於對各種物品進行打包與解包。它是單方塊打包機的直接升級版，最高可達 <Color id="GREEN">900%</Color> 速度，只消耗原本 <Color id="RED">75%</Color> 的 EU/t，並且每個電壓等級可提供 <Color color="#ed6401">16</Color> 並行。

<Color id="GREEN">AWD</Color> 可以同時處理打包與解包兩類配方，整體速度也遠遠快於它的單方塊前代。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 分級速度：配方速度現由物品管道方塊等級決定，可從 200% 提升到 900%（舊上限為 600%）

## 搭建
<Color id="GREEN">AWD</Color> 有一個分級結構部件。物品管道方塊決定機器的速度加成。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的倉庫機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `item_pipe` 與 `glass` 子通道指定這些部件的等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15513" /> <ItemImage id="gregtech:gt.blockmachines:15513" />
- 4-15 個 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" /> <ItemImage id="miscutils:gtplusplus.blockcasings.3:9" />
- 3 個物品管道方塊 <ItemImage id="gregtech:gt.blockcasings11:5" />
- 3 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 2 個 <ItemLink id="gregtech:gt.blockframes:32" /> <ItemImage id="gregtech:gt.blockframes:32" />
- 1+ 個能源倉（任意倉庫機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意倉庫機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意倉庫機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意倉庫機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意倉庫機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆：
<Color id="GREEN">AWD</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">AWD</Color> 是單方塊打包機和解包器的直接升級版，因為它可以處理這兩類配方，最高可達 <Color id="GREEN">900%</Color> 速度，只消耗原本 <Color id="RED">75%</Color> 的 EU/t，並且每個電壓等級可提供 <Color color="#ed6401">16</Color> 並行，如下表所示。
| 等級 | 物品管道方塊 | 速度 |
| --------------- | --------------- | --------------- |
| 1 | 錫 | 200% |
| 2 | 黃銅 | 300% |
| 3 | 琥珀金 | 400% |
| 4 | 鉑 | 500% |
| 5 | 鋨 | 600% |
| 6 | 量子 | 700% |
| 7 | 通流琥珀金 | 800% |
| 8 | 黑鈽 | 900% |

----------


| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 16 | 32 | 48 | 64 | 80 | 96 | 112 | 128 | 144 | 160 | 176 | 192 | 208 | 224 | 240 |
