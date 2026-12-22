---
item_ids:
  - gregtech:gt.blockmachines:15539
navigation:
  title: 工業粉碎機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15539
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業粉碎機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15539"/>
</GameScene>

<Color id="GREEN">工業粉碎機（IMS）</Color> 是一臺 EV 級多方塊，用於將物品破碎並研磨為粉末。<Color id="GREEN">IMS</Color> 是單方塊粉碎機與蒸汽研磨機的直接升級版，因為它擁有兩種等級結構，並會隨等級獲得更強的加成。1 級結構擁有 <Color id="BLUE">160%</Color> 速度，並且每個電壓等級可提供 <Color id="RED">2</Color> 並行；2 級結構則擁有 <Color id="BLUE">640%</Color> 速度，並且每個電壓等級可提供 <Color id="RED">8</Color> 並行。你可以把 <Color id="GREEN">粉碎升級晶片</Color> <ItemImage id="miscutils:MU-metaitem.01:32152"/> 放入控制器，或手持晶片右鍵控制器，以將 <Color id="GREEN">IMS</Color> 升級到 2 級。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 1 級結構沒有任何變化。
> - 2 級結構：新結構，速度從 160% 提高到 640%。

## 搭建
<Color id="GREEN">IMS</Color> 共有兩個結構等級。1 級結構沒有分級結構部件，匯流排和倉室可以替換結構中任意位置的機械方塊。2 級結構同樣沒有分級結構部件，匯流排和倉室可以替換結構中任意位置的粉碎機機械方塊。玻璃可以使用任意等級，且不會影響機器執行。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，其中子通道 `glass` 用於指定玻璃等級，而單次手持的投影機數量則用於指定要搭建的結構等級。

### 1 級需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15539"/><ItemImage id="gregtech:gt.blockmachines:15539"/>
- 26-44 個 <ItemLink id="gregtech:gt.blockcasings4:2"/><ItemImage id="gregtech:gt.blockcasings4:2"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 2 級需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15539"/><ItemImage id="gregtech:gt.blockmachines:15539"/>
- 69-87 個 <ItemLink id="miscutils:miscutils.blockcasings:7"/><ItemImage id="miscutils:miscutils.blockcasings:7"/>
- 20 個 <ItemLink id="gregtech:gt.blockframes:372"/><ItemImage id="gregtech:gt.blockframes:372"/>
- 18 個 <ItemLink id="gregtech:gt.blockcasings2:3"/><ItemImage id="gregtech:gt.blockcasings2:3"/>
- 8 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings3:10"/><ItemImage id="gregtech:gt.blockcasings3:10"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">IMS</Color> 的每個側面都可以共牆，以節省機械方塊、框架、玻璃和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">IMS</Color> 是單方塊粉碎機與蒸汽研磨機的直接升級版，因為它擁有兩種等級結構，並會隨等級獲得更強的加成。1 級結構擁有 160% 速度，並且每個電壓等級可提供 2 並行；2 級結構擁有 640% 速度，並且每個電壓等級可提供 8 並行。你可以把 <ItemLink id="miscutils:MU-metaitem.01:32152"/><ItemImage id="miscutils:MU-metaitem.01:32152"/> 放入控制器，或手持晶片右鍵控制器來升級 IMS。晶片會立刻被消耗，無法取回。

### 並行數：

|   | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- |
| 1 級 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 |
| 2 級 | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 |
