---
item_ids:
  - gregtech:gt.blockmachines:15540
navigation:
  title: 工業切割機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15540
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---
# 工業切割機

<GameScene wrap="square" align="right">
  <ImportStructure src="../assets/reworks/cutting.snbt"/>
</GameScene>

<Color id="GREEN">工業切割機（ICF）</Color> 是一臺 IV 級多方塊，用於切割桿、晶圓、方塊等材料。它可以視作單方塊切割機的直接升級版，因為它最高可達 <Color id="BLUE">450%</Color> 速度、最低只需原本 <Color id="RED">60%</Color> 的 EU/t，並且最多可提供 <Color id="GREEN">6</Color> 並行。具體加成，以及可安裝的最高能源倉等級，都取決於控制器內所放置的鋸片等級。整機只需要一把鋸片，而四個等級的鋸片都擁有無限耐久，因此升級機器只是一筆一次性成本。<Color id="GREEN">超時空金屬鋸片</Color> <ItemImage id="gregtech:gt.metaitem.01:32105"/> 是最強等級，並會解鎖「可使用一個多安能源倉」的特殊能力。若你想在同一臺 <Color id="GREEN">ICF</Color> 裡同時跑不同程式設計電路和/或其他不消耗工具，建議啟用輸入隔離。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 並行：現在不再與電壓等級綁定，而是與所用鋸片掛鉤（最高 6，並非之前的 4）
> - 速度：同樣改為由鋸片決定（最高 450%，並非之前的 300%）
> - 功耗：也改為由鋸片決定（最低 60%，並非之前的 75%）

## 搭建
<Color id="GREEN">ICF</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。匯流排與倉室可以替換結構中的任意機械方塊。<Color id="RED">不支援雷射靶倉</Color>，但允許安裝多個普通能源倉來進行超頻。若使用 <Color id="GREEN">超時空金屬鋸片</Color>，則允許安裝 <Color id="GREEN">一個</Color> 多安能源倉。使用螺絲刀右鍵控制器可關閉動畫。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，其中子通道 `glass` 用於指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15540"/><ItemImage id="gregtech:gt.blockmachines:15540"/>
- 10-30 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:13"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:13"/>
- 18 個 <ItemLink id="miscutils:blockFrameGtTantalumCarbide"/><ItemImage id="miscutils:blockFrameGtTantalumCarbide"/>
- 13 個 <ItemLink id="gregtech:gt.sheetmetal:334"/><ItemImage id="gregtech:gt.sheetmetal:334"/>
- 1+ 個能源倉（任意框架位置，最高等級受鋸片限制） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意框架位置） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意框架位置） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意框架位置） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意框架位置） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意框架位置） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">ICF</Color> 的每個側面都可以共牆，以節省機械方塊、框架箱、玻璃和倉室。由於沒有任何配方的單次耗電會超過 1A，所以理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">ICF</Color> 是單方塊切割機的直接升級版，因為它最高可達 450% 速度、最低只需原本 60% 的 EU/t，並且最多可提供 6 並行。具體加成，以及可安裝的最高能源倉等級，都取決於控制器內鋸片的等級。

想讓 <Color id="GREEN">ICF</Color> 執行任何配方，控制器裡都必須放入一把鋸片。所有四個等級的鋸片都擁有無限耐久，因此它們只是升級機器的一次性投入。在控制器裡疊放多把鋸片不會帶來任何額外效果。<Color id="GREEN">超時空金屬鋸片</Color> 是最強等級，並會解鎖「可使用一個多安能源倉」的特殊能力。

建議在 <Color id="GREEN">ICF</Color> 上啟用輸入隔離，以防止不同輸入匯流排中的 <Color id="GREEN">固體</Color> 原料被混用到同一張配方裡，包括各種程式設計電路和切片機刀片。這意味著一臺擁有多個輸入匯流排的 <Color id="GREEN">ICF</Color>，可以同時支援多種不同程式設計電路的配方。只要別忘了保持高於切割機框架的最低需求數即可。至於 <Color id="GREEN">流體</Color> 原料，則無論是否啟用輸入隔離，預設都會共享；除非你給輸入倉染色。