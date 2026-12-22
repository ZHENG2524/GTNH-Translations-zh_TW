---
item_ids:
  - gregtech:gt.blockmachines:15538
navigation:
  title: 工業熱力精煉廠
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15538
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-23
---

# 工業熱力精煉廠

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15538"/>
</GameScene>
<Color id="GREEN">工業熱力精煉廠（LTR）</Color> 是一臺 EV 級多方塊，用於精煉粉碎礦石與回收耗盡燃料棒。<Color id="GREEN">LTR</Color> 是單方塊 <Color id="GREEN">熱力離心機</Color> 的直接升級版，因為它最高可達到 <Color id="RED">320%</Color> 速度，最低只需原本 <Color id="BLUE">39%</Color> 的 EU/t，並且每個電壓等級提供 <Color color="#ed6401">8</Color> 並行、每個螺線管等級額外提供 <Color id="GREEN">2</Color> 並行。此外，每升一級加熱線圈，都會再給予 5% 速度加成（加法）與 5% EU/t 減免（乘法）。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除新結構外，還有如下改動：
> - 分級線圈：每級提供 5% 額外速度（加法）與 5% 額外耗電減免（乘法）
> - 分級螺線管：每級額外提供 2 並行

## 搭建
<Color id="GREEN">LTR</Color> 有兩個分級結構部件。<Color id="RED">加熱線圈</Color> 決定機器的速度加成與耗電折扣，<Color id="BLUE">螺線管超導線圈</Color> 則決定額外並行數。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的熱處理機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `coil`、`solenoid` 與 `glass` 子通道分別指定加熱線圈、螺線管和玻璃的等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15538" /> <ItemImage id="gregtech:gt.blockmachines:15538" />
- 85-92 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2" /> <ItemImage id="miscutils:gtplusplus.blockcasings.2" />
- 20 個 <ItemLink id="gregtech:gt.blockframes:348" /> <ItemImage id="gregtech:gt.blockframes:348" />
- 16 個加熱線圈（同級） <ItemImage id="gregtech:gt.blockcasings5:11" />
- 6 個螺線管超導線圈（同級） <ItemImage id="gregtech:gt.blockcasings.cyclotron_coils:10" />
- 6 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 4 個 <ItemLink id="gregtech:gt.blockcasings:11" /> <ItemImage id="gregtech:gt.blockcasings:11" />
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">LTR</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃、框架和匯流排/倉室。許多配方都會吃到 2A，因此除非你已經上到 <Color id="GREEN">通流琥珀金線圈</Color> 或更高，否則通常 <u>__不能__</u> 讓兩臺機器共用同一個能源倉。

## 使用
<Color id="GREEN">LTR</Color> 是單方塊 <Color id="GREEN">熱力離心機</Color> 的直接升級版，因為它最高可達到 <Color id="RED">320%</Color> 速度，最低只需原本 <Color id="BLUE">39%</Color> 的 EU/t，並且每個電壓等級提供 <Color color="#ed6401">8</Color> 並行、每個螺線管等級額外提供 <Color id="GREEN">2</Color> 並行，如下表所示。此外，每升一級加熱線圈，都會再給予 5% 速度加成（加法）與 5% EU/t 減免（乘法）。

### 加熱線圈：
| 線圈 | 速度 | EU/t |
| --------------- | --------------- | --------------- |
| 白銅 | 255% | 76.0% |
| 坎塔爾合金 | 260% | 72.2% |
| 鎳鉻合金 | 265% | 68.6% |
| 鈦鉑釩合金 | 270% | 65.2% |
| 高速鋼-G | 275% | 61.9% |
| 高速鋼-S | 280% | 58.8% |
| 矽岩 | 285% | 55.9% |
| 矽岩合金 | 290% | 53.1% |
| 三元金屬 | 295% | 50.4% |
| 通流琥珀金 | 300% | 47.9% |
| 覺醒龍 | 305% | 45.5% |
| 無盡 | 310% | 43.2% |
| 海珀珍 | 315% | 41.1% |
| 永恆 | 320% | 39.0% |

### 螺線管：

|  | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
|--------------- | -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| MV | 12 | 20 | 28 | 36 | 44 | 52 | 60 | 68 | 76 | 84 | 92 | 100 | 108 | 116 | 124 |
| HV | 14 | 22 | 30 | 38 | 46 | 54 | 62 | 70 | 78 | 86 | 94 | 102 | 110 | 118 | 126 |
| EV | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 | 128 |
| IV | 18 | 26 | 34 | 42 | 50 | 58 | 66 | 74 | 82 | 90 | 98 | 106 | 114 | 122 | 130 |
| LuV | 20 | 28 | 36 | 44 | 52 | 60 | 68 | 76 | 84 | 92 | 100 | 108 | 116 | 124 | 132 |
| ZPM | 22 | 30 | 38 | 46 | 54 | 62 | 70 | 78 | 86 | 94 | 102 | 110 | 118 | 126 | 134 |
| UV | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 | 128 | 136 |
| UHV | 26 | 34 | 42 | 50 | 58 | 66 | 74 | 82 | 90 | 98 | 106 | 114 | 122 | 130 | 138 |
| UEV | 28 | 36 | 44 | 52 | 60 | 68 | 76 | 84 | 92 | 100 | 108 | 116 | 124 | 132 | 140 |
| UIV | 30 | 38 | 46 | 54 | 62 | 70 | 78 | 86 | 94 | 102 | 110 | 118 | 126 | 134 | 142 |
| UMV | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 | 128 | 136 | 144 |