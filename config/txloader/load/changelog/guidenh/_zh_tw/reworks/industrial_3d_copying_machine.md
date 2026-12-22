---
item_ids:
  - gregtech:gt.blockmachines:15554
navigation:
  title: 工業3D影印機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15554
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業3D影印機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15554"/>
</GameScene>
<Color id="GREEN">工業3D影印機</Color> 是一臺 EV 級多方塊，用於把方塊雕刻成對應的各種裝飾變體。<Color id="GREEN">工業3D影印機</Color> 是單方塊自動雕刻機的直接升級版，因為它擁有 <Color id="RED">300%</Color> 執行速度、只消耗通常所需 <Color id="BLUE">75%</Color> 的 EU/t，並且每個電壓等級額外提供 <Color id="GREEN">16</Color> 並行。目標方塊可以透過輸入匯流排或控制器中的程式設計電路指定；如果使用雕刻匯流排，也可以直接透過放入目標方塊本體來指定。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構外無其他機制改動

## 搭建
<Color id="GREEN">工業3D影印機</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。加熱線圈必須固定為白銅，但本身也不會改變機器機制。倉室和匯流排可以替換結構上的任意一塊 <Color id="GREEN">加強印表機械方塊</Color>。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，不過可以同時放置多個普通能源倉用於超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並使用子通道 `glass` 指定玻璃等級。

<Color id="GREEN">工業3D影印機</Color> 獨有的額外部件是 <Color id="GREEN">雕刻匯流排</Color>，本質上相當於一個大號輸入匯流排，但額外多了一個用於指定目標方塊的槽位。目標方塊必須真實放進雕刻匯流排中，因此它並不比在普通輸入匯流排裡放程式設計電路方便多少。雕刻匯流排共有 3 個等級（LV、MV、HV），區別只有槽位數分別是 32、48、64。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15554"/><ItemImage id="gregtech:gt.blockmachines:15554"/>
- 40-48 個 <ItemLink id="miscutils:gtplusplus.blockcasings.5:5"/><ItemImage id="miscutils:gtplusplus.blockcasings.5:5"/>
- 37 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 18 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings2:3"/><ItemImage id="gregtech:gt.blockcasings2:3"/>
- 1 個 <ItemLink id="IC2:blockFenceIron"/><ItemImage id="IC2:blockFenceIron"/>
- 1 個 <ItemLink id="gregtech:gt.blockcasings5"/><ItemImage id="gregtech:gt.blockcasings5"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個雕刻匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:31778"/>
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">工業3D影印機</Color> 的每個側面都可以共牆，以節省機械方塊、框架、玻璃和倉室。沒有任何配方會使用超過 1A 的電流，因此可以讓 <u>__一__</u> 個能源倉同時為 <u>__兩__</u> 臺機器供電。

## 使用
<Color id="GREEN">工業3D影印機</Color> 是單方塊自動雕刻機的直接升級版，因為它擁有 300% 執行速度、只消耗通常所需 75% 的 EU/t，並且每個電壓等級額外提供 16 並行，如下表所示。

### 並行數：

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 16 | 32 | 48 | 64 | 80 | 96 | 112 | 128 | 144 | 160 | 176 | 192 | 208 | 224 | 240 |


每個雕刻配方的基礎耗時都是 1.0 秒，且在任何超頻或速度加成生效前都只消耗 16 EU/t（LV）。<Color id="GREEN">工業3D影印機</Color> 預設透過程式設計電路來決定產物；只有在使用雕刻匯流排時，才需要直接放入目標方塊。後一種方式並不推薦，因為目標方塊 <Color id="RED">必須</Color> 真的合成並塞進雕刻匯流排裡，從 NEI 裡直接拖曳是 <Color id="RED">無效</Color> 的。如果沒有指定目標方塊，則機器會預設切換到下一個可用的雕刻配方。