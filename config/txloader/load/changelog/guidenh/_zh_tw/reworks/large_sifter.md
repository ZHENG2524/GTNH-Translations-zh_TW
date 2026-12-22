---
item_ids:
  - gregtech:gt.blockmachines:15542
navigation:
  title: 工業篩選機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15542
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業篩選機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15542"/>
</GameScene>
<Color id="GREEN">工業篩選機</Color> 是一臺 HV 級多方塊，用於篩分寶石與礦物。<Color id="GREEN">工業篩選機</Color> 是單方塊篩選器的直接升級版，因為它擁有 <Color id="RED">500%</Color> 速度，只消耗原本 <Color id="BLUE">75%</Color> 的 EU/t，並且每個電壓等級可提供 <Color id="GREEN">4</Color> 並行。強烈建議把那些除了篩選外別無他用的粉末或流體，長期掛在這臺機器上被動處理。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制保持不變

## 搭建
<Color id="GREEN">工業篩選機</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的工業篩選機機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15542"/><ItemImage id="gregtech:gt.blockmachines:15542"/>
- 45-59 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:5"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:5"/>
- 19 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:6"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:6"/>
- 16 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 1+ 個能源倉（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意工業篩選機機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">工業篩選機</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">工業篩選機</Color> 是單方塊篩選器的直接升級版，因為它擁有 500% 速度，只消耗原本 75% 的 EU/t，並且每個電壓等級可提供 4 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |


GTNH 裡有一些粉末和流體除了篩選外幾乎沒有別的用途。強烈建議把這些東西放進 ME 樣板庫存匯流排/倉室中持續餵給機器，或者專門用一個 AE2 子網路配合分區儲存元件和黏性卡來長期處理它們。