---
item_ids:
  - gregtech:gt.blockmachines:15517
navigation:
  title: 放熱壁爐
  parent: multis.md
  icon: gregtech:gt.blockmachines:15517
categories:
    - New Multiblocks
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 放熱壁爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15517" />
</GameScene>

<Color id="GREEN">放熱壁爐（ExH）</Color> 是一臺 ZPM 級多方塊高爐，用於大規模把粉末熔成錠、製作矽晶錠，以及為各種材料加熱。它取代了舊版的巨型工業高爐。<Color id="GREEN">ExH</Color> 可以視為 <Color id="GREEN">工業高爐</Color> <ItemImage id="gregtech:gt.blockmachines:1000"/> 的直接升級版，因為它最多支援 <Color id="RED">512</Color> 並行、支援 <Color id="GREEN">多安能源倉和雷射靶倉</Color> 來進行高強度超頻，並且具備 <Color id="BLUE">無限跳級</Color>。這意味著只要熱量和供電足夠，它就能執行任意電壓等級的配方。機器在執行時，可用並行會緩慢從 256 提升到 512；空閒時則會逐步回落到 256。你還可以在控制器介面中啟用 <Color id="GREEN">熾焱加熱</Color>，以每秒消耗 250-500L <Color id="GREEN">烈焰之熾焱</Color> 為代價，將並行增長速度提高到 6 倍。除此之外，<Color id="GREEN">ExH</Color> 還會對「高於配方要求的熱量」給予獎勵：每超出 900K，獲得 5% 耗電減免；每超出 1,800K，獲得 1 次無損超頻。只有在真正吃滿 512 並行（通常是 4 次以上超頻）時，<Color id="GREEN">ExH</Color> 才會明顯超過 <Color id="GREEN">Volcanus</Color> <ItemImage id="gregtech:gt.blockmachines:963"/>。

<br clear="all"/>

## 搭建：

<Color id="GREEN">ExH</Color> 有兩個分級部件。加熱線圈決定機器能處理的最高配方等級、耗電減免，以及無損超頻次數；玻璃則決定能源倉所允許的最高等級。若使用 UMV 級玻璃，則這一限制會被完全移除。匯流排和倉室可以替換任意壁爐機械方塊位置，但消聲倉例外，它只能放在結構頂層中央那一個壁爐機械方塊上。機器支援多安能源倉和雷射靶倉，不過雷射靶倉至少需要 UV 級玻璃。使用多方塊結構全息投影機可以檢視或搭建結構，其中子通道 `coil` 用於指定線圈等級，`glass` 用於指定玻璃等級。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:15517"/><ItemImage id="gregtech:gt.blockmachines:15517"/>
- 1,800-1,918 個 <ItemLink id="gregtech:gt.blockcasings14:3"/><ItemImage id="gregtech:gt.blockcasings14:3"/>
- 925 個 <ItemLink id="gregtech:gt.blockcasings:11"/><ItemImage id="gregtech:gt.blockcasings:11"/>
- 860 個加熱線圈（分級） <ItemImage id="gregtech:gt.blockcasings5:11"/>
- 780 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:11"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:11"/>
- 426 個 <ItemLink id="gregtech:gt.blockcasings8:10"/><ItemImage id="gregtech:gt.blockcasings8:10"/>
- 332 個等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 308 個 <ItemLink id="gregtech:gt.blockcasings11:7"/><ItemImage id="gregtech:gt.blockcasings11:7"/>
- 280 個 <ItemLink id="miscutils:miscutils.blockcasings:14"/><ItemImage id="miscutils:miscutils.blockcasings:14"/>
- 131 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 56 個 <ItemLink id="gregtech:gt.blockframes:163"/><ItemImage id="gregtech:gt.blockframes:163"/>
- 1+ 個能源倉（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:40"/>
- 1 個 <ItemLink id="gregtech:gt.blockmachines:90"/>（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:90"/>
- 1 個消聲倉（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:91"/>
- 0+ 個輸入匯流排（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸出匯流排（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:80"/>
- 0+ 個輸出倉（任意壁爐機械方塊）<ItemImage id="gregtech:gt.blockmachines:60"/>

### 共牆：

<Color id="GREEN">ExH</Color> 可以在四個側面共牆，以節省機械方塊和匯流排/倉室；但 <Color id="RED">不能</Color> 共用任何加熱線圈或玻璃。

## 使用：

<Color id="GREEN">ExH</Color> 作為工業高爐的升級版，最多提供 512 並行，支援多安能源倉和雷射靶倉，並具備無限跳級。只要熱量和供電夠高，它就能處理任意等級的配方。舉例來說，一隻 ZPM 256A 雷射靶倉，只要熱容量足夠高，就能驅動 UIV 配方。這裡要特別注意：玻璃等級限制的是 <Color id="RED">能源倉電壓等級</Color>，而 <Color id="RED">不是配方等級</Color>。

機器在執行時，可用並行會從 256 緩慢提升到 512；停止工作後，又會逐漸跌回 256。按預設速度，需要連續工作 30 分鐘才能爬滿 512 並行，但只要空轉 4 分 16 秒就會掉光。你也可以在控制器介面中啟用 <Color id="GREEN">熾焱加熱</Color>，以每秒 250-500L 的 <Color id="GREEN">烈焰之熾焱</Color> 為代價，把並行增長速度提高到 6 倍。烈焰之熾焱的消耗會隨著額外並行數線性增長，但這樣就能把爬滿 512 並行所需時間縮短到僅 5 分鐘。若啟用了熾焱加熱卻中途斷供烈焰之熾焱，機器會立刻停機，並清空當前配方。

- 執行時每 5 秒 +0.711 並行（關閉熾焱加熱），30 分鐘到上限
- 執行時每 5 秒 +4.267 並行（開啟熾焱加熱），5 分鐘到上限
- 空閒時每秒 -1 並行，4.26 分鐘掉回下限

## 熱容量

最後，<Color id="GREEN">ExH</Color> 會根據高於配方要求的熱量給予兩類收益：每超出 900K，獲得 5% 耗電減免；每超出 1,800K，把 1 次有損超頻轉化為 1 次無損超頻。此外，電壓等級每高於 MV 一級，機器還會額外獲得 +100K 的熱量加成。