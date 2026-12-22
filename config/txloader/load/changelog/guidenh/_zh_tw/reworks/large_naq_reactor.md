---
item_ids:
  - gregtech:gt.blockmachines:15537
navigation:
  title: 大型矽岩反應爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15537
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大型矽岩反應爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15537"/>
</GameScene>
<Color id="GREEN">大型矽岩反應爐（LNR）</Color> 是一臺 ZPM 級多方塊，用於消耗各類矽岩系液體燃料發電。<Color id="GREEN">LNR</Color> 會把燃料直接轉化為 EU，沒有預熱階段，也不需要渦輪。真正的難點在於滿足它的輸入條件：任意時刻，所有輸入倉裡 <Color id="RED">只能存在一種</Color> 燃料；並且 <Color id="GREEN">LNR</Color> 必須持續供應 2,400 L/s 的液態空氣，才能正常輸出功率。你還可以額外提供一種冷卻劑來提高效率，和/或一種激發態流體來提高整體吞吐量。單臺 <Color id="GREEN">LNR</Color> 在使用最高等級液體時，發電量最高可達 6650 億 EU/t，因此在更高電壓階段依然非常能打。到了後期，它才會被 <Color id="GREEN">戴森雲地面單元</Color> <ItemImage id="gregtech:gt.blockmachines:14001"/> 或 <Color id="GREEN">半穩定反物質穩定序列器（SSASS）</Color> <ItemImage id="gregtech:gt.blockmachines:32027"/> 取代。

前兩級矽岩系流體燃料分別在核融合反應爐和大型化學反應釜中製作。剩下四級則都要在 [矽岩燃料精煉廠](./naq_refinery.md) 中，透過高階力場約束線圈來解鎖對應配方。Mk-V 燃料還會用於製造恆星燃料，而枯竭的 Mk-V 與 Mk-VI 燃料則會被 SSASS 用於活化穩定。<Color id="GREEN">中子活化器</Color> <ItemImage id="gregtech:gt.blockmachines:32013"/> 可以顯著加快矽岩燃料的衰變速度，但它本身不會發電。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制保持不變

## 搭建
<Color id="GREEN">LNR</Color> 沒有分級結構部件。匯流排與倉室可以替換結構中任意一個 <Color id="GREEN">矽岩反應爐機械方塊</Color>。強烈建議使用一個 <Color id="GREEN">儲存輸入倉</Color> 來容納所需的四種不同輸入流體。機器支援多安動力倉和雷射源倉，但最多都只能安裝一個。若動力倉無法承載當前 100% 的即時輸出功率，<Color id="GREEN">LNR</Color> 就會立刻停機，因此在高功率配置下，基本上必須使用高安培雷射源倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15537"/><ItemImage id="gregtech:gt.blockmachines:15537"/>
- 130-141 個 <ItemLink id="gregtech:gt.blockcasings13:15"/><ItemImage id="gregtech:gt.blockcasings13:15"/>
- 81 個 <ItemLink id="GoodGenerator:MAR_Casing"/><ItemImage id="GoodGenerator:MAR_Casing"/>
- 32 個 <ItemLink id="GoodGenerator:radiationProtectionSteelFrame"/><ItemImage id="GoodGenerator:radiationProtectionSteelFrame"/>
- 1 個動力倉（任意反應爐機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意反應爐機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入倉（任意反應爐機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意反應爐機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<FloatingImage src="../assets/reworks/lnr_wallshare.png" displayWidth="128" align="right">
  <ImageAnnotation>
    兩臺共牆反應爐的範例
  </ImageAnnotation>
</FloatingImage>
<Color id="GREEN">LNR</Color> 的各個側面，以及結構中央的球體部分，都可以共牆，以節省機械方塊、框架箱與倉室數量。若一個雷射源倉的吞吐足夠，它甚至還能被 2-4 臺機器同時共用。上圖展示的是兩臺機器共牆的擺法；若你願意，還可以在剩下那條軸上再放第三臺（需要雷射反射鏡）。

## 使用
和其他發電多方塊相比，<Color id="GREEN">LNR</Color> 的使用方式其實很直接。它會把燃料直接轉化為 EU，沒有預熱階段，也不需要渦輪。真正需要注意的只有下面這些輸入條件：

- 任意時刻，所有輸入倉裡 <Color id="RED">只能有一種</Color> 燃料，否則機器會爆炸。
- <Color id="GREEN">LNR</Color> 必須持續供應 2,400 L/s 的液態空氣才能發電，否則燃料會被白白燒掉。
- 動力倉必須足以承載當前 100% 的即時輸出功率，否則機器會停機。

## 冷卻劑
你可以選配一種冷卻劑來提高 <Color id="GREEN">LNR</Color> 的效率。下列任意一種流體，都會在 <Color id="GREEN">不增加燃料消耗速度</Color>、也 <Color id="GREEN">不縮短配方時長</Color> 的前提下，直接乘算當前 EU/t。也就是說，冷卻劑對機器永遠都是純收益。由於這些效果不會疊加，因此同一時間只能輸入一種冷卻劑。

| 冷卻劑 | 效率 | 消耗量 |
| --------------- | --------------- | --------------- |
| IC2 冷卻液 | 105% | 1,000 L/s |
| 超級冷卻劑 | 150% | 1,000 L/s |
| 極寒之凜冰 | 275% | 1,000 L/s |
| 富快子時間流體 | 500% | 20 L/s |

## 激發態流體
你也可以選配一種 <Color id="GREEN">激發態流體</Color> 來提高 <Color id="GREEN">LNR</Color> 的吞吐量。下列任意一種流體，都會同時提高當前 EU/t 和燃料消耗量，作用方式很像給機器增加並行。這 <Color id="GREEN">不會</Color> 增加液態空氣或冷卻劑消耗，因此激發態流體的意義主要是節省你繼續堆更多機器的需求。由於這些效果不會疊加，因此同一時間也只能輸入一種激發態流體。

| 激發態流體 | 倍率 | 消耗量 |
| --------------- | --------------- | --------------- |
| 熔融銫 | 2x | 180 L/s |
| 熔融鈾-235 | 3x | 180 L/s |
| 熔融矽岩 | 4x | 20 L/s |
| 熔融原子分離催化劑 | 16x | 20 L/s |
| 擴大化空間流體 | 64x | 20 L/s |