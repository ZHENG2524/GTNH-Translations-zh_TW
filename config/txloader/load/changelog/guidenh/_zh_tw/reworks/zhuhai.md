---
item_ids:
  - gregtech:gt.blockmachines:15544
navigation:
  title: 珠海漁場
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15544
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 珠海漁場

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15544"/>
</GameScene>
<Color id="GREEN">珠海漁場</Color> 是一臺 IV 級多方塊，用於大規模生產魚類及其他雜項戰利品。<Color id="GREEN">珠海漁場</Color> 是單方塊 <Color id="GREEN">捕魚者</Color> <ItemImage id="miscutils:blockFishTrap"/> 的直接升級版，因為它能借助超頻顯著加快處理速度，並提供 $$2 \times (\text{等級} + 1)$$ 並行。機器唯一的輸入就是電力，而產出則完全隨機。可選的 3 種配方（魚類、垃圾、寶藏）各自擁有獨立掉落表，並透過控制器或輸入匯流排中的特定程式設計電路進行選擇。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制本身保持不變

## 搭建
<Color id="GREEN">珠海漁場</Color> 沒有分級結構部件。倉室和匯流排可以替換結構上的任意機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，不過可以同時放置多個普通能源倉用於超頻。水只是在首次啟動時用於「灌機」的一次性投入，可以透過蓄水倉或普通輸入倉灌入結構。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15544"/><ItemImage id="gregtech:gt.blockmachines:15544"/>
- 160-167 個 <ItemLink id="miscutils:gtplusplus.blockcasings.3"/><ItemImage id="miscutils:gtplusplus.blockcasings.3"/>
- 12 個 <ItemLink id="gregtech:gt.sheetmetal:306"/><ItemImage id="gregtech:gt.sheetmetal:306"/>
- 12 個 <ItemLink id="gregtech:gt.blockframes:306"/><ItemImage id="gregtech:gt.blockframes:306"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">珠海漁場</Color> 的每個側面都可以共牆，以節省機械方塊與倉室。沒有任何配方會使用超過 1A 的電流，因此可以讓 <u>__一__</u> 個能源倉同時為 <u>__兩__</u> 臺機器供電。

## 使用
<Color id="GREEN">珠海漁場</Color> 是單方塊捕魚者的直接升級版，因為它能借助超頻顯著加快處理速度，並提供 $$2 \times (\text{等級} + 1)$$ 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 |
