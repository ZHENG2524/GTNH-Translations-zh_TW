---
item_ids:
  - gregtech:gt.blockmachines:15536
navigation:
  title: 矽岩燃料精煉廠
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15536
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 矽岩燃料精煉廠
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15536"/>
</GameScene>
<Color id="GREEN">矽岩燃料精煉廠（NFR）</Color> 是一臺 UHV 級多方塊，用於製造 Mk-III 及以上的矽岩基液體燃料。這些燃料幾乎只會被 <Color id="GREEN">大型矽岩反應爐</Color>（LNR）<ItemImage id="gregtech:gt.blockmachines:15537"/> 用來發電。所有燃料至少都有一種效率更高、但耗材也更貴的替代配方。<Color id="GREEN">NFR</Color> 不能靠提高輸入電壓來超頻，而是要透過升級力場約束線圈來實現。整機共有 4 個線圈等級，每升一級都會解鎖新配方、讓低階配方額外獲得 1 次無損超頻，並提供 4 並行。

包含 NFR 在內的發電規劃表可在[這裡](https://docs.google.com/spreadsheets/d/1FTFdfmY_UWbTbFOyNzARKeI90pbHvPBH6M3JHJmaC-E/edit?gid=589078529#gid=589078529)檢視
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除了結構以外，還有以下改動：
> - 倉室自由放置：倉室不再被限制在緊貼玻璃的位置
> - 更多並行：每級線圈額外提供 4 並行，用於補償更高的線圈成本

## 搭建
<Color id="GREEN">NFR</Color> 有一個分級結構部件。力場約束線圈會決定可用配方、無損超頻次數以及並行數。倉室和匯流排可以替換結構上任意一塊 <Color id="GREEN">矽岩燃料精煉機械方塊</Color>。<Color id="GREEN">支援多安能源倉和雷射靶倉</Color>，但單純提高輸入電壓並不會讓機器超頻。整機不需要維護倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構；手裡同一組投影機的數量會決定顯示的線圈等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15536"/><ItemImage id="gregtech:gt.blockmachines:15536"/>
- 0-483 個 <ItemLink id="GoodGenerator:FRF_Casings"/><ItemImage id="GoodGenerator:FRF_Casings"/>
- 192 個 <ItemLink id="GoodGenerator:fieldRestrictingGlass"/><ItemImage id="GoodGenerator:fieldRestrictingGlass"/>
- 124 個 <ItemLink id="gregtech:gt.blockcasings8:5"/><ItemImage id="gregtech:gt.blockcasings8:5"/>
- 72 個力場約束線圈（分級）<ItemImage id="GoodGenerator:FRF_Coil_1"/>
- 64 個 <ItemLink id="GoodGenerator:radiationProtectionSteelFrame"/><ItemImage id="GoodGenerator:radiationProtectionSteelFrame"/>
- 1+ 個能源倉（任意精煉機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 0+ 個輸入匯流排（任意精煉機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意精煉機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意精煉機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">NFR</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃和倉室。這也包括能源倉，因為機器的 EU/t 是固定的；但 <Color id="RED">不包括</Color> 力場約束線圈。

## 使用
所有 <Color id="GREEN">NFR</Color> 配方都有最低線圈等級要求。每一級都會提供 4 並行，而每高於最低要求一級，還會額外給予 1 次無損超頻。舉例來說，Mk-IV 矽岩基液體燃料至少要求 2 級線圈；但如果你的 <Color id="GREEN">NFR</Color> 使用的是 4 級線圈，那麼這條配方就能以 16 並行、外加 2 次無損超頻來執行。因此，通常都建議儘快把線圈升級到當前能做的最高等級。