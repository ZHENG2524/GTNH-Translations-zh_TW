---
item_ids:
  - gregtech:gt.blockmachines:15549
navigation:
  title: 工業壓模機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15549
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---
# 工業壓模機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15549"/>
</GameScene>
<Color id="GREEN">工業壓模機（IEM）</Color> 是一臺 IV 級多方塊，用於把金屬壓制成各種形狀與零部件。<Color id="GREEN">IEM</Color> 是單方塊壓模機的直接升級版，因為它擁有 <Color id="BLUE">350%</Color> 速度，並且每個電壓等級可提供 <Color id="RED">6</Color> 並行。<Color id="GREEN">壓模匯流排</Color> <ItemImage id="gregtech:gt.blockmachines:31785"/> 帶有一個可配置的模具幻影槽，而且只會作用於它自己匯流排中的物品，因此一臺機器就能同時處理許多不同配方。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 並行增加：由每個電壓等級 4 並行提升到 6 並行

## 搭建
<Color id="GREEN">IEM</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

<Color id="GREEN">IEM</Color> 最特別的部分就是 <Color id="GREEN">壓模匯流排</Color>：它本質上是一種帶可配置幻影槽的輸入匯流排，專門用於指定壓模模具。`Shift + 點選` 模具槽即可開啟選單，檢視全部可選模具。無論輸入隔離是否開啟，這個模具都只會作用於它自己匯流排中的物品。壓模匯流排一共有四個等級，用於提升內部容量，不過到了後期它最終會被合成輸入快取取代。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15549"/><ItemImage id="gregtech:gt.blockmachines:15549"/>
- 8-33 個 <ItemLink id="gregtech:gt.blockcasings10:3"/><ItemImage id="gregtech:gt.blockcasings10:3"/>
- 24 個 <ItemLink id="gregtech:gt.blockcasings8"/><ItemImage id="gregtech:gt.blockcasings8"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings12:14"/><ItemImage id="gregtech:gt.blockcasings12:14"/>
- 3-7 個 <ItemLink id="gregtech:gt.blockcasings4:1"/><ItemImage id="gregtech:gt.blockcasings4:1"/>
- 1+ 個能源倉（任意壓力抑制或潔淨不鏽鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意壓力抑制或潔淨不鏽鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意壓力抑制或潔淨不鏽鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個壓模匯流排（任意壓力抑制機械方塊）
- 0+ 個輸入匯流排（任意壓力抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意壓力抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">IEM</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">IEM</Color> 是單方塊壓模機的直接升級版，因為它擁有 350% 速度，並且每個電壓等級可提供 6 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 6 | 12 | 18 | 24 | 30 | 36 | 42 | 48 | 54 | 60 | 66 | 72 | 78 | 84 | 90 |

<Color id="GREEN">IEM</Color> 會永久啟用輸入隔離，因此不同輸入匯流排中的 <Color id="GREEN">固體</Color> 原料不會被混用到同一張配方裡，其中也包括各種壓模模具。這意味著，一臺擁有許多壓模匯流排和普通輸入匯流排的 <Color id="GREEN">IEM</Color>，可以同時支援許多不同的模具配置。只要別忘了保持高於壓力抑制機械方塊與潔淨不鏽鋼機械方塊的最低需求數即可。