---
item_ids:
  - gregtech:gt.blockmachines:15534
navigation:
  title: 極限內燃引擎
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15534
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 極限內燃引擎

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15534"/>
</GameScene>
<Color id="GREEN">極限內燃引擎（ECE）</Color> 是一臺 IV 級多方塊，用於把可燃液體燃料轉化為電力。<Color id="GREEN">ECE</Color> 是 <Color id="GREEN">大型內燃引擎</Color> 的直接升級版，因為它的輸出功率超過前者的 5 倍。不過，<Color id="GREEN">ECE</Color> 執行時必須持續供應每小時 8,000L 潤滑油，還可以額外供應 40L/s 液態氧來進入增壓模式。強烈建議使用增壓，因為它會把最大輸出功率提高到 3 倍，並把燃料效率從 100% 提高到 150%。電力從機器背面的 4A 動力倉輸出。機器執行時不要拆掉動力倉，否則會直接爆炸。若想節省燃料，可以用 RS 鎖存器配合蘭波頓超級電容 <ItemImage id="gregtech:gt.blockmachines:13106"/> 自動啟停 <Color id="GREEN">ECE</Color>。這臺機器之後會被 <Color id="GREEN">通用化學燃料引擎</Color> <ItemImage id="gregtech:gt.blockmachines:15535"/> 取代，因為後者沒有輸出功率上限。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，核心機制與舊版保持一致

## 搭建
<Color id="GREEN">ECE</Color> 沒有分級結構部件。維護倉和消聲倉可以替換任意一塊 <Color id="GREEN">強化鎢鋼機械方塊</Color>，但不能緊貼齒輪箱機械方塊。輸入倉則必須替換那些 <Color id="GREEN">緊貼齒輪箱機械方塊</Color> 的鎢鋼渦輪機械方塊。為了同時輸入全部流體，四聯輸入倉會比較好用。動力倉固定在結構右側中央、與控制器相對的位置，而且不能超過 4A。極限引擎進氣機械方塊上方還必須留空，只能是空氣。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15534"/><ItemImage id="gregtech:gt.blockmachines:15534"/>
- 30-33 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 32 個 <ItemLink id="gregtech:gt.blockframes:473"/><ItemImage id="gregtech:gt.blockframes:473"/>
- 30 個 <ItemLink id="gregtech:gt.blockcasings8"/><ItemImage id="gregtech:gt.blockcasings8"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings8:1"/><ItemImage id="gregtech:gt.blockcasings8:1"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings3:15"/><ItemImage id="gregtech:gt.blockcasings3:15"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings8:4"/><ItemImage id="gregtech:gt.blockcasings8:4"/>
- 4-7 個 <ItemLink id="gregtech:gt.blockcasings4:12"/><ItemImage id="gregtech:gt.blockcasings4:12"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings2:3"/><ItemImage id="gregtech:gt.blockcasings2:3"/>
- 1 個動力倉（右側中央機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意不貼齒輪箱的機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意不貼齒輪箱的機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入倉（任意緊貼齒輪箱的機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />

### 共牆
<Color id="GREEN">ECE</Color> 的每個側面都可以共牆，以節省機械方塊。但輸入倉不在此列，因為它的位置受限。

## 使用
<Color id="GREEN">ECE</Color> 只能使用少數幾種可燃柴油類燃料發電。下表列出了可用選項及其能量密度（EU/L）。最常見的是噴氣燃料 A 和高辛烷值汽油，這兩種燃料在通用化學燃料引擎中也很常用。
| 柴油類燃料 | EU/L | 預設模式流量 | 增壓模式流量 |
| --------------- | --------------- | --------------- | --------------- |
| 噴氣燃料 3 號 | 1,824 | 5.98 L/t | 12.0 L/t |
| 噴氣燃料 A | 1,248 | 4.85 L/t | 9.70 L/t |
| 高辛烷值汽油 | 2,500 | 4.36 L/t | 8.72 L/t |


<Color id="GREEN">ECE</Color> 有兩種工作模式，如下所示。機器會根據可用輸入自動切換。強烈建議使用增壓，因為它會把最大 EU/t 提高到 3 倍，並把燃料效率從 100% 提高到 150%。液態氧也不難維持，最簡單的方案是專門建一臺真空冷凍機 <ItemImage id="gregtech:gt.blockmachines:1002"/>，或者用 [行星氣體鑽機](./siphon.md) <ItemImage id="gregtech:gt.blockmachines:15559"/>。

_預設模式_
- 輸入：燃料 + 每小時 8,000L 潤滑油。
- 輸出：最高 10,900 EU/t，燃料效率 100%。

_增壓模式_
- 輸入：燃料 + 每小時 8,000L 潤滑油 + 40L/s 液態氧。
- 輸出：最高 32,700 EU/t，燃料效率 150%。

<Color id="GREEN">ECE</Color> 還有一個獨立的效率值，它與機器的輸出功率成正比。機器執行時，這個效率會線性上升；而一旦空轉，幾乎會立刻掉回 0%。達到最大效率需要 25 秒（預設模式）或 75 秒（增壓模式）。可以用行動式掃描器 <ItemImage id="gregtech:gt.metaitem.01:32762"/> 檢視控制器，或者直接在 WAILA 提示中讀取當前效率值。

<Color id="GREEN">ECE</Color> 最好儘量長時間執行，但也不能一直不停，因為動力倉一旦充滿，後續產生的 EU 就會被直接清空。解決辦法是用 RS 鎖存器配合蘭波頓超級電容或電池快取自動啟停。