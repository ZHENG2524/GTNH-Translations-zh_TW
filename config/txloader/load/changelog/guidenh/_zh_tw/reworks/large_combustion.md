---
item_ids:
  - gregtech:gt.blockmachines:15533
navigation:
  title: 大型內燃引擎
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15533
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大型內燃引擎
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15533"/>
</GameScene>
<Color id="GREEN">大型內燃引擎（LCE）</Color> 是一臺 EV 級多方塊，用於把可燃液體燃料轉化為電力。<Color id="GREEN">LCE</Color> 是單方塊內燃發電機的直接升級版，因為它擁有更高的燃料效率，而且輸出可以超過 1A。作為代價，<Color id="GREEN">LCE</Color> 執行時必須持續供應每小時 1,000L 潤滑油，還可以額外供應 40L/s 氧氣來進入增壓模式。強烈建議使用增壓，因為它會把最大輸出功率提高到 3 倍，並把燃料效率從 100% 提高到 150%。電力從機器背面的 4A 動力倉輸出。機器執行時不要拆掉動力倉，否則會直接爆炸。若想節省燃料，可以用 RS 鎖存器配合蘭波頓超級電容 <ItemImage id="gregtech:gt.blockmachines:13106"/> 自動啟停 <Color id="GREEN">LCE</Color>。到了 IV 階段，這臺機器會被 <Color id="GREEN">極限內燃引擎</Color> <ItemImage id="gregtech:gt.blockmachines:15534"/> 和 <Color id="GREEN">通用化學燃料引擎</Color> <ItemImage id="gregtech:gt.blockmachines:15535"/> 取代。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，核心機制與舊版保持一致

## 搭建
<Color id="GREEN">LCE</Color> 沒有分級結構部件。維護倉和消聲倉可以替換任意一塊 <Color id="GREEN">加強鈦機械方塊</Color>，但不能緊貼齒輪箱機械方塊。輸入倉則必須替換那些 <Color id="GREEN">緊貼齒輪箱機械方塊</Color> 的鈦機械方塊。為了同時輸入全部流體，四聯輸入倉會比較好用。動力倉固定在結構右側中央、與控制器相對的位置，而且不能超過 4A。引擎進氣機械方塊前方還必須留空，只能是空氣。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15533"/><ItemImage id="gregtech:gt.blockmachines:15533"/>
- 21 個 <ItemLink id="gregtech:gt.blockframes:473"/><ItemImage id="gregtech:gt.blockframes:473"/>
- 19 個 <ItemLink id="gregtech:gt.blockcasings8"/><ItemImage id="gregtech:gt.blockcasings8"/>
- 10-15 個 <ItemLink id="gregtech:gt.blockcasings4:2"/><ItemImage id="gregtech:gt.blockcasings4:2"/>
- 8 個 <ItemLink id="gregtech:gt.blockcasings4:13"/><ItemImage id="gregtech:gt.blockcasings4:13"/>
- 4 個 <ItemLink id="gregtech:gt.blockcasings2:4"/><ItemImage id="gregtech:gt.blockcasings2:4"/>
- 1 個動力倉（右側中央機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意不貼齒輪箱的鈦機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意不貼齒輪箱的鈦機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入倉（任意緊貼齒輪箱的鈦機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />

### 共牆
<Color id="GREEN">LCE</Color> 的每個側面都可以共牆，以節省機械方塊、框架和倉室。但輸入倉不在此列，因為它的位置受限。

## 使用
<Color id="GREEN">LCE</Color> 使用可燃柴油類燃料發電。最常見的選項是輕燃油、柴油和高十六烷值柴油。噴氣燃料 A 和高辛烷值汽油也比較常見，但它們通常會優先留給極限內燃引擎或通用化學燃料引擎。這兩種燃料的能量密度太高，不能在預設模式下使用。

<Color id="GREEN">LCE</Color> 有兩種工作模式，如下所示。機器會根據可用輸入自動切換。強烈建議使用增壓，因為它會把最大 EU/t 提高到 3 倍，並把燃料效率從 100% 提高到 150%。氧氣並不難維持，只要建一個甜菜或大頭菜農場，再把產物電解即可。

_預設模式_
- 輸入：燃料 + 每小時 1,000L 潤滑油
- 輸出：最高 2,048 EU/t，燃料效率 100%。

_增壓模式_
- 輸入：燃料 + 每小時 1,000L 潤滑油 + 40L/s 氧氣
- 輸出：最高 6,144 EU/t，燃料效率 150%。

<Color id="GREEN">LCE</Color> 還有一個獨立的效率值，它與機器的輸出功率成正比。機器執行時，這個效率會線性上升；而一旦空轉，幾乎會立刻掉回 0%。達到最大效率需要 33 秒（預設模式）或 100 秒（增壓模式）。可以用行動式掃描器檢視控制器，或者直接在 WAILA 提示中讀取當前效率值。

<Color id="GREEN">LCE</Color> 最好儘量長時間執行，但也不能一直不停，因為動力倉一旦充滿，後續產生的 EU 就會被直接清空。解決辦法是用 RS 鎖存器配合蘭波頓超級電容或電池快取自動啟停。