---
item_ids:
  - gregtech:gt.blockmachines:15518
navigation:
  title: 吸熱冰箱
  parent: multis.md
  icon: gregtech:gt.blockmachines:15518
categories:
    - New Multiblocks
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 吸熱冰箱

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15518" />
</GameScene>

<Color id="GREEN">吸熱冰箱（EnF）</Color> 是一臺 ZPM 級多方塊真空冷凍機，用於大規模冷卻熱錠和高溫流體。<Color id="GREEN">EnF</Color> 可以視為 <ItemLink id="gregtech:gt.blockmachines:1002"/><ItemImage id="gregtech:gt.blockmachines:1002"/> 的直接升級版，因為它最高可達到 <Color id="BLUE">1,200%</Color> 速度、提供 <Color id="RED">256</Color> 並行、支援 <Color id="GREEN">多安能源倉和雷射靶倉</Color> 進行強力超頻，並且擁有無限跳級。<Color id="GREEN">EnF</Color> 也直接取代了舊版的巨型真空冷凍機，只要供電足夠，就可以處理任意電壓等級的配方。機器的速度倍率會在執行時緩慢爬升到 1.5x，空閒時則回落到 1.0x。你還可以在控制器介面中啟用 <Color id="GREEN">凜冰冷卻</Color>，以每秒消耗 250-375L <Color id="GREEN">極寒之凜冰</Color> 為代價，把速度倍率的增長速度提高到 5 倍。若進一步用無盡冷卻機械方塊強化結構，還能解鎖 <Color id="GREEN">亞空間冷卻</Color>，透過消耗特殊冷卻劑來進一步放大機器速度，同時也會同步提高極寒之凜冰的消耗速率。只有在真正吃滿 256 並行（通常是 4 次以上超頻），或用上亞空間冷卻時，<Color id="GREEN">EnF</Color> 才會明顯超過 <Color id="GREEN">凜冰冷凍機</Color> <ItemImage id="gregtech:gt.blockmachines:15565"/>。另外，[凜冰冷凍機](../reworks/cryogenic_freezer.md) 也已經針對這次改動被加強，並行從 8 提高到 16，速度也從 220% 提高到 300%。

<br clear="all"/>

## 搭建：

<Color id="GREEN">EnF</Color> 分為兩個等級，但結構上的唯一區別，就是 T2 會額外加入 <ItemImage id="gregtech:gt.blockcasings8:14"/> <Color id="GREEN">無盡冷卻機械方塊</Color>。玻璃可以使用任意等級，而且不會影響機器執行表現。匯流排和倉室可以替換結構中的任意冰箱機械方塊。<Color id="GREEN">無論玻璃等級如何</Color>，機器都支援多安能源倉和雷射靶倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，其中子通道 `glass` 用於指定玻璃等級，而一次手持的投影機數量則決定機器結構等級。

T2 結構所需的 208 個無盡冷卻機械方塊，總計需要 255kL 無盡、240kL 時空和 59.9kL 海珀珍。通常更建議等到能在 <ItemLink id="gregtech:gt.blockmachines:1004"/><ItemImage id="gregtech:gt.blockmachines:1004"/> 中穩定量產海珀珍之後，再來製作這套升級，而不是依賴 Mk-IV 核融合反應爐配方。

### T1 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:15518"/><ItemImage id="gregtech:gt.blockmachines:15518"/>
- 750-773 個 <ItemLink id="gregtech:gt.blockcasings14:4"/><ItemImage id="gregtech:gt.blockcasings14:4"/>
- 351 個 <ItemLink id="gregtech:gt.blockcasings2:1"/><ItemImage id="gregtech:gt.blockcasings2:1"/>
- 148 個 <ItemLink id="gregtech:gt.blockreinforced:3"/><ItemImage id="gregtech:gt.blockreinforced:3"/>
- 148 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 146 個 <ItemLink id="gregtech:gt.blockframes:389"/><ItemImage id="gregtech:gt.blockframes:389"/>
- 135 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 51 個 <ItemLink id="gregtech:gt.blockcasings10:9"/><ItemImage id="gregtech:gt.blockcasings10:9"/>
- 40 個 <ItemLink id="gregtech:gt.sheetmetal:390"/><ItemImage id="gregtech:gt.sheetmetal:390"/>
- 18 個等級玻璃（任意等級） <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 1+ 個能源倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:40"/>
- 1 個維護倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:90"/>
- 0+ 個輸入匯流排（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個輸出匯流排（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>
- 0+ 個輸出倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:60"/>

### T2 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:15518"/><ItemImage id="gregtech:gt.blockmachines:15518"/>
- 750-773 個 <ItemLink id="gregtech:gt.blockcasings14:4"/><ItemImage id="gregtech:gt.blockcasings14:4"/>
- 208 個 <ItemLink id="gregtech:gt.blockcasings8:14"/><ItemImage id="gregtech:gt.blockcasings8:14"/>
- 148 個 <ItemLink id="gregtech:gt.blockreinforced:3"/><ItemImage id="gregtech:gt.blockreinforced:3"/>
- 148 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 146 個 <ItemLink id="gregtech:gt.blockframes:389"/><ItemImage id="gregtech:gt.blockframes:389"/>
- 143 個 <ItemLink id="gregtech:gt.blockcasings2:1"/><ItemImage id="gregtech:gt.blockcasings2:1"/>
- 135 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 51 個 <ItemLink id="gregtech:gt.blockcasings10:9"/><ItemImage id="gregtech:gt.blockcasings10:9"/>
- 40 個 <ItemLink id="gregtech:gt.sheetmetal:390"/><ItemImage id="gregtech:gt.sheetmetal:390"/>
- 18 個等級玻璃（任意等級） <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 1+ 個能源倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:40"/>
- 1 個維護倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:90"/>
- 0+ 個輸入匯流排（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個輸出匯流排（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>
- 0+ 個輸出倉（任意冰箱機械方塊） <ItemImage id="gregtech:gt.blockmachines:60"/>

### 共牆：

<Color id="GREEN">吸熱冰箱</Color> 可以在四個側面共牆，以節省外殼和匯流排/倉室；但這 <Color id="RED">不包括</Color> 任何無盡冷卻機械方塊。

## 使用：

<Color id="GREEN">EnF</Color> 作為真空冷凍機的升級版，最高可達 1,200% 速度，擁有 256 並行，支援多安能源倉和雷射靶倉，並具備無限跳級。也就是說，只要供電足夠，它就可以處理任意電壓等級的配方。舉例來說，一個 ZPM 256A 雷射靶倉就足以執行 UIV 配方。

<Color id="GREEN">EnF</Color> 的速度倍率會在執行時逐步升高到 1.5x，空閒時又會回落到 1.0x。按預設狀態，需要連續執行 5 分鐘才能疊滿最高速度，但只要空轉 20 秒就會掉光。你也可以在控制器介面中啟用 <Color id="GREEN">凜冰冷卻</Color>，以每秒 250-375L <Color id="GREEN">極寒之凜冰</Color> 為代價，把速度倍率的增長速度提高到 5 倍。極寒之凜冰的消耗會隨速度倍率線性增長，但這樣就能把爬滿 1.5x 速度倍率所需時間縮短到僅 1 分鐘。如果啟用了凜冰冷卻卻中途斷供極寒之凜冰，機器會立即停機，並清空當前配方。

- 執行時每 5 秒 +0.00833 速度倍率（關閉凜冰冷卻），5 分鐘到上限
- 執行時每 5 秒 +0.04167 速度倍率（開啟凜冰冷卻），1 分鐘到上限
- 空閒時每秒 -0.025 速度倍率，20 秒掉回下限

## 亞空間冷卻

將 <Color id="GREEN">EnF</Color> 升級為帶無盡冷卻機械方塊的結構後，就能解鎖 <Color id="GREEN">亞空間冷卻</Color>。這一機制會立刻放大機器速度，但代價是持續消耗特殊冷卻劑。如果同時啟用了凜冰冷卻，那麼這個速度增益也會同步放大 <Color id="GREEN">極寒之凜冰</Color> 的消耗速率。要注意的是，它會和前面提到的 1.5x 速度倍率進行乘算疊加，因此機器最終最高可達到 1,200% 速度。無論是否啟用亞空間冷卻，爬滿那 1.5x 基礎倍率仍然分別需要 5 分鐘或 1 分鐘，因為這些額外速度增益是立即生效的。各種特殊冷卻劑之間不會疊加，而且一旦中途斷供，機器同樣會立刻停機並清空當前配方。

| 特殊冷卻劑 | 輸入速率 | 速度增益 | 最終最高速度 | 極寒之凜冰 |
| --------------- | --------------- | --------------- | --------------- | --------------- |
| 無 | 0 L/s | 1.0x | 150% | 250 - 375 L/s |
| 熔融無盡 | 20 L/s | 2.0x | 300% | 500 - 750 L/s |
| 熔融時空 | 20 L/s | 4.0x | 600% | 1,000 - 1,500 L/s |
| 熔融永恆 | 20 L/s | 8.0x | 1,200% | 1,500 - 3,000 L/s |
