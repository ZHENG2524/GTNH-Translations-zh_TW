---
item_ids:
  - gregtech:gt.blockmachines:1033
navigation:
  title: 離心中樞-2737
  parent: multis.md
  icon: gregtech:gt.blockmachines:1033
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# 離心中樞-2737

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:1033" />
</GameScene>

<Color id="GREEN">離心中樞-2737</Color> 是一臺 ZPM 級多方塊離心機，用於大規模地把粉末、流體和其他物品拆解成更基礎的組分或元素。標準模式下，<Color id="GREEN">離心中樞</Color> 是 <Color id="GREEN">工業離心機</Color> <ItemImage id="gregtech:gt.blockmachines:15512"/> 的直接升級版：它以 <Color id="RED">300%</Color> 速度執行，只消耗通常 <Color id="BLUE">70%</Color> 的 EU/t，並且每點渦輪等級總和都會提供 <Color id="GREEN">4</Color> 並行。非巨型渦輪帶來的並行會打折，通常不推薦使用。它還擁有 <Color id="BLUE">無限跳級</Color>，只要供電足夠，就能執行任意電壓等級的配方。除此之外，<Color id="GREEN">離心中樞</Color> 執行時還需要每秒 $$\text{配方等級} \times 10 L$$ 的 <Color id="GREEN">煤油</Color>；如果改用同量的 <Color id="GREEN">生物催化推進液</Color>，並行數還會再乘以 1.25。

<Color id="GREEN">離心中樞</Color> 還有三種模式：輕型、標準和重型，它們會改變機器的效能與可處理範圍。輕型模式提供 +100% 速度加成，但配方等級上限會被限制在 $$\text{電壓等級} - 3$$；標準模式就是上面的預設狀態；重型模式則會把並行數除以 32，需要 T3 結構，並且強制消耗生物催化推進液。只有在配方明確要求時，才建議使用重型模式。

<br clear="all"/>

## 搭建：

<Color id="GREEN">離心中樞</Color> 共有四個結構等級，對應內部框架和內部轉子方塊所使用的材料。每提高一級結構等級，控制器內部都會額外增加 2 個渦輪槽位，從而提升並行上限。匯流排和倉室可以替換任意 <Color id="GREEN">防震機械方塊</Color><ItemImage id="gregtech:gt.blockcasings12:9"/>。玻璃可以使用任意等級，本身不會影響機器效能。<Color id="GREEN">支援多安能源倉和雷射靶倉</Color>，但超頻上限始終受限於「能源倉等級 + 1」。對控制器使用螺絲刀可以關閉動畫。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，其中子通道 `glass` 用於指定玻璃等級，而一次手持的投影機數量則決定整體結構等級。

渦輪本體 <Color id="RED">不要</Color> 裝在轉子倉裡，而是要放進控制器介面的「倉室控制器設定」中。即使沒有把渦輪實體塞進轉子倉，它們也仍會在結構上顯示出來。手持螺絲刀右鍵控制器，可以在靜態和動畫渦輪紋理之間切換。倉室控制器設定裡還可以啟用 T2 生物催化推進液；<Color id="GREEN">離心中樞</Color> 不會在機器裡檢測到它時自動替代煤油，需要你手動切換。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:1033"/><ItemImage id="gregtech:gt.blockmachines:1033"/>
- 550-711 個 <ItemLink id="gregtech:gt.blockcasings12:9"/><ItemImage id="gregtech:gt.blockcasings12:9"/>
- 264 個 <ItemLink id="GoodGenerator:supercriticalFluidTurbineCasing"/><ItemImage id="GoodGenerator:supercriticalFluidTurbineCasing"/>
- 160 個 <ItemLink id="gregtech:gt.blockcasings9"/><ItemImage id="gregtech:gt.blockcasings9"/>
- 144 個 <ItemLink id="gregtech:gt.blockglass1:6"/><ItemImage id="gregtech:gt.blockglass1:6"/>
- 81 個等級玻璃（任意等級） <ItemImage id="bartworks:BW_GlasBlocks"/>
- 56 個內部轉子方塊（隨結構等級變化） <ItemImage id="gregtech:gt.blockmetal4:13"/>
- 54 個 <ItemLink id="miscutils:gtplusplus.blockcasings.5:2"/><ItemImage id="miscutils:gtplusplus.blockcasings.5:2"/>
- 24 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.1"/>
- 9 個內部框架（隨結構等級變化） <ItemImage id="miscutils:blockFrameGtPikyonium64B"/>
- 8 個 <ItemLink id="gregtech:gt.blockmachines:30010"/> <ItemImage id="gregtech:gt.blockmachines:30010"/>
- 1+ 個能源倉（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:40"/>
- 1 個維護倉（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:90"/>
- 0+ 個輸入匯流排（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個輸出匯流排（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>
- 0+ 個輸出倉（任意防震機械方塊） <ItemImage id="gregtech:gt.blockmachines:60"/>

### 共牆：

<Color id="GREEN">離心中樞</Color> 可以在各個側面共牆，以節省機械方塊、轉子倉和匯流排/倉室。不過這 <Color id="RED">不包括</Color> 渦輪本體，因為它們實際儲存在控制器內部。

## 使用：

標準模式下，<Color id="GREEN">離心中樞</Color> 作為工業離心機的升級版，提供 300% 執行速度、70% 耗電，以及每點渦輪等級總和 4 並行。巨型渦輪的效率最高，因為大型/普通/小型渦輪只會分別按其等級值的 75% / 50% / 25% 計入總和。舉例來說，一臺裝有兩枚巨型精金渦輪（10 級）的離心中樞，總並行就是 4 x (10 + 10) = 80。

離心中樞共有三種執行模式，均可在控制器介面的「顯示機器資訊」裡切換。輕型模式很適合處理蜂窩、含雜粉等低階配方；標準模式更適合那些超出 $$\text{電壓等級} - 3$$ 限制的高等級配方；而重型模式只應在明確要求時使用。

- 輕型模式：提供 +100% 速度加成，但可執行的最高配方等級被限制為 $$\text{電壓等級} - 3$$。
- 標準模式：保持預設行為，不額外修改機器屬性。
- 重型模式：並行數除以 32，要求至少 T3 結構，並且必須消耗生物催化推進液而不是煤油。