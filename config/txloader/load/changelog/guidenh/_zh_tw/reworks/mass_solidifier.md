---
item_ids:
  - gregtech:gt.blockmachines:368
navigation:
  title: 大規模固化器
  parent: reworks.md
  icon: gregtech:gt.blockmachines:368
categories:
    - New Multiblocks
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大規模固化器

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:368"/>
</GameScene>
<Color id="GREEN">大規模固化器</Color> 是一臺 IV 級多方塊，用於把液態金屬批次澆鑄進模具。<Color id="GREEN">大規模固化器</Color> 是單方塊 <Color id="GREEN">流體固化器</Color> 的直接升級版，因為它最高可達到 <Color id="RED">300%</Color> 速度、只消耗原本 <Color id="BLUE">80%</Color> 的 EU/t，並且每個電壓等級都提供 <Color id="GREEN">10</Color> 並行。機器執行時每秒會額外提升 5% 速度，停機時則每秒損失 10% 速度。<Color id="GREEN">固化倉</Color> <ItemImage id="gregtech:gt.blockmachines:31781"/> 自帶一個可配置的模具幻影槽，且該模具只會作用於本倉內的流體，因此一臺機器就能同時相容大量不同配方。到了 UEV 階段，它會被 [異星鑄造塔](../multis/exo_foundry.md) 取代。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 替代舊機：它現在取代舊版的 <Color id="GREEN">流體塑形機</Color>
> - 固化倉：新增一種可同時容納流體與模具幻影槽的專用倉室
> - 並行：改為每電壓等級 10 並行，而不再是舊版那種 `2 + 每層寬度 3` 的機制

## 搭建
<Color id="GREEN">大規模固化器</Color> 有一個分級結構部件。玻璃決定能源倉允許的最高等級；UEV 級玻璃可解除這一限制。匯流排和倉室可以替換結構中任意位置的固化器機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

<Color id="GREEN">大規模固化器</Color> 的特有部件是 <Color id="BLUE">固化倉</Color> <ItemImage id="gregtech:gt.blockmachines:31781"/>。它本質上是一個帶模具幻影槽的輸入倉。對模具槽按住 Shift 點選即可開啟所有可選模具選單。無論輸入隔離設定如何，模具只會作用於該倉自身持有的流體。固化倉共有 4 個等級，用來提升內部容量；後期則會被更高階的 <Color id="GREEN">樣板輸入總成</Color> 取代。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:368"/><ItemImage id="gregtech:gt.blockmachines:368"/>
- 24-73 個 <ItemLink id="gregtech:gt.blockcasings10:13"/><ItemImage id="gregtech:gt.blockcasings10:13"/>
- 42 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 34 個 <ItemLink id="gregtech:gt.blockcasings10:14"/><ItemImage id="gregtech:gt.blockcasings10:14"/>
- 13 個 <ItemLink id="gregtech:gt.blockcasings:11"/><ItemImage id="gregtech:gt.blockcasings:11"/>
- 7 個 <ItemLink id="gregtech:gt.blockcasings4:1"/><ItemImage id="gregtech:gt.blockcasings4:1"/>
- 3 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 1+ 個能源倉（任意固化器機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意固化器機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意固化器機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意固化器機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意固化器機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">大規模固化器</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃和匯流排/倉室。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">大規模固化器</Color> 是單方塊 <Color id="GREEN">流體固化器</Color> 的直接升級版，因為它最高可達到 300% 速度、只消耗原本 80% 的 EU/t，並且每個電壓等級都提供 10 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 | 110 | 120 | 130 | 140 | 150 |

<Color id="GREEN">大規模固化器</Color> 在持續執行時，每秒會額外獲得 5% 速度；而停機時，則會以每秒 10% 的速度把這部分加成吐回去。這意味著它需要連續執行 40 秒才能爬到滿速，但只要停下 20 秒就會把所有速度加成全部掉光。因此強烈建議把樣板成倍複製，儘量讓機器長時間連續工作，才能真正吃滿這份加速收益。