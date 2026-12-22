---
item_ids:
  - gregtech:gt.blockmachines:15563
navigation:
  title: 電動聚爆壓縮機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15563
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 電動聚爆壓縮機
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15563"/>
</GameScene>
<Color id="GREEN">電動聚爆壓縮機（EIC）</Color> 是一臺 UHV 級多方塊，用於藉助電力而非炸藥來壓縮板材與粉末。<Color id="GREEN">EIC</Color> 是 <Color id="GREEN">聚爆壓縮機</Color> <ItemImage id="gregtech:gt.blockmachines:1001"/> 與 <Color id="GREEN">進階聚爆壓縮機</Color> <ItemImage id="gregtech:gt.blockmachines:15547"/> 的直接升級版，因為它不再消耗炸藥，可把原本 1 秒的配方時長壓縮到 1 tick，並且最多可提供 256 並行。<Color id="GREEN">EIC</Color> 也是唯一能夠製造 <Color id="GREEN">磁流體約束恆星物質（MHDCSM）</Color> 零件的機器，因此通往 UXV 的流程裡它是硬性必需品，也因此強烈建議儘早搭建。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 玻璃：由於結構裡現在加入了玻璃，因此玻璃也成了一個分級結構部件；UMV 玻璃可解除相關限制

## 搭建
<Color id="GREEN">EIC</Color> 有兩個分級結構部件。遏制方塊決定機器的並行數，玻璃則決定能源倉允許的最高等級；UMV 玻璃可解除這一限制。匯流排和倉室可以替換結構中任意位置的矽岩強化方塊。<Color id="GREEN">支援多安能源倉和雷射靶倉</Color>，可用於激進超頻，但 <Color id="GREEN">EIC</Color> 最多只能 <u>__跳一級__</u> 處理配方。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `piston_block` 與 `glass` 子通道分別指定遏制方塊和玻璃的等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15563"/><ItemImage id="gregtech:gt.blockmachines:15563"/>
- 230-247 個 <ItemLink id="gregtech:gt.blockreinforced:10"/><ItemImage id="gregtech:gt.blockreinforced:10"/>
- 36 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 24 個遏制方塊（分級） <ItemImage id="gregtech:gt.blockmetal5:2"/>
- 22 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 10 個 <ItemLink id="gregtech:gt.blockcasings8:1"/><ItemImage id="gregtech:gt.blockcasings8:1"/>
- 2 個 <ItemLink id="gregtech:gt.blockframes:324"/><ItemImage id="gregtech:gt.blockframes:324"/>
- 1+ 個能源倉（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意矽岩強化方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">EIC</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室，其中也包括結構左右兩翼的三層外殼。但要注意，這 <u>__不包括__</u> 遏制方塊，因為這些方塊的位置本身是被嚴格限定的。

## 使用
大部分 <Color id="GREEN">EIC</Color> 配方都屬於 UEV 電壓，且時長只有 1 tick。這意味著 <Color id="GREEN">EIC</Color> 的速度極其誇張，而且在完全不消耗炸藥的前提下，能效也意外地不錯。更高等級的遏制方塊還會帶來非常可觀的並行數增長，如下表所示。

| 等級 | 遏制方塊 | 並行 |
| --------------- | --------------- | --------------- |
| 1 | 中子態素塊 | 1 |
| 2 | 無盡塊 | 4 |
| 3 | 超時空金屬塊 | 16 |
| 4 | 時空塊 | 64 |
| 5 | 宇宙素塊 | 256 |

不過，<Color id="GREEN">EIC</Color> 最多只能跳一級處理配方。舉例來說，如果某張配方標註為 MAX 電壓，那麼 <Color id="GREEN">EIC</Color> 至少也需要一個 4A 的 UXV 能源倉才能執行；無論你堆多少 UMV 安培數都沒有用。在嘗試用永恆奈米蜂群製造熔融 MHDCSM 時，這個限制會體現得尤其明顯。
<RecipeFor id="gregtech:gt.metaitem.99:583" input="gregtech:gt.metaitem.03:4141"/>