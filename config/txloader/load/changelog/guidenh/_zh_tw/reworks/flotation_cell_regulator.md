---
item_ids:
  - gregtech:gt.blockmachines:15560
navigation:
  title: 工業浮選機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15560
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業浮選機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15560"/>
</GameScene>
<Color id="GREEN">工業浮選機（FCR）</Color> 是一臺 LuV 級多方塊，用於將研磨礦石、松油和黃藥粉加工成各種金屬泡沫。隨後，這些金屬泡沫可以送入真空乾燥爐或烏圖普-塔努裡 <ItemImage id="gregtech:gt.blockmachines:995"/>，進一步產出對應的稀有金屬複合物。<Color id="GREEN">FCR</Color> 一次只能處理一種材料，因為它會永久鎖定為首次執行的配方，不過依靠無損超頻，它的擴充性依然很強。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制本身保持不變

## 搭建
<Color id="GREEN">FCR</Color> 沒有分級結構部件。倉室和匯流排可以替換底層任意一塊 <Color id="GREEN">強化鎳鉻基合金機械方塊</Color>。不支援多安能源倉和雷射靶倉，不過可以放置多個普通能源倉來超頻。結構成型後，內部用水會自動生成，因此 <Color id="RED">不需要</Color> 手動灌水。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15560"/><ItemImage id="gregtech:gt.blockmachines:15560"/>
- 90-121 個 <ItemLink id="miscutils:gtplusplus.blockcasings.3:1"/><ItemImage id="miscutils:gtplusplus.blockcasings.3:1"/>
- 31 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1:9"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.1:9"/>
- 20 個 <ItemLink id="miscutils:blockFrameGtStaballoy"/><ItemImage id="miscutils:blockFrameGtStaballoy"/>
- 8 個 <ItemLink id="miscutils:blockFrameGtInconel690"/><ItemImage id="miscutils:blockFrameGtInconel690"/>
- 1+ 個能源倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">FCR</Color> 的每個側面都可以共牆，以節省機械方塊、框架和倉室。沒有任何配方會使用超過 1A 的電流，因此可以讓 <u>__一__</u> 個能源倉同時為 <u>__兩__</u> 臺機器供電。

## 使用
<Color id="GREEN">FCR</Color> 專門用於將研磨礦石、松油和黃藥粉加工成金屬泡沫。隨後，這些金屬泡沫需要送入真空乾燥爐或烏圖普-塔努裡，進一步產出對應的稀有金屬複合物。松油和黃藥粉都需要在埃克森美孚化工廠 <ItemImage id="gregtech:gt.blockmachines:998"/> 中製備，而且兩者配方並不衝突，因此完全可以共用同一臺機器。閃鋅泡沫是銦粉的重要來源，獨居石泡沫對鑭/鎦粉非常有價值，而地獄岩泡沫則是地獄合金產線中的剛需。

<Color id="GREEN">FCR</Color> 一次只能處理一種材料，因為它會永久鎖定為首次執行的配方。即使拆掉控制器，這個鎖定也不會重置。這個機制和電路組裝線 <ItemImage id="gregtech:gt.blockmachines:12735"/> 有點像，只不過它不需要任何壓印板。