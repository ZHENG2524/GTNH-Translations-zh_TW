---
item_ids:
  - gregtech:gt.blockmachines:15553
navigation:
  title: 工業卷板機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15553
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業卷板機
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15553"/>
</GameScene>

<Color id="GREEN">工業卷板機（IBM）</Color> 是一臺 EV 級多方塊，用於把錠材卷壓成板材。<Color id="GREEN">IBM</Color> 是單方塊卷板機的直接升級版，因為它擁有 <Color id="RED">600%</Color> 速度，並且每個電壓等級可提供 <Color id="BLUE">6</Color> 並行。若想在同一臺機器中同時使用不同程式設計電路，建議為 <Color id="GREEN">IBM</Color> 啟用輸入隔離。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 機器拆分：卷板與衝壓功能現已拆分為兩臺獨立多方塊（詳見 [工業衝壓機床](forming.md)）
> - 並行增加：由每個電壓等級 4 並行提升到 6 並行

## 搭建
<Color id="GREEN">IBM</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的金屬加工機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15553"/>
- 4-15 個 <ItemLink id="miscutils:miscutils.blockcasings:4"/><ItemImage id="miscutils:miscutils.blockcasings:4"/>
- 9 個 <ItemLink id="gregtech:gt.blockcasings12:14"/><ItemImage id="gregtech:gt.blockcasings12:14"/>
- 6 個 <ItemLink id="gregtech:gt.blockframes:28"/><ItemImage id="gregtech:gt.blockframes:28"/>
- 3 個 <ItemLink id="gregtech:gt.blockcasings2:4"/><ItemImage id="gregtech:gt.blockcasings2:4"/>
- 1+ 個能源倉（任意金屬加工機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意金屬加工機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意金屬加工機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意金屬加工機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意金屬加工機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">IBM</Color> 的每個側面都可以共牆，以節省機械方塊、框架、衝壓核心和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">IBM</Color> 是單方塊卷板機的直接升級版，因為它擁有 600% 速度，並且每個電壓等級可提供 6 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 6 | 12 | 18 | 24 | 30 | 36 | 42 | 48 | 54 | 60 | 66 | 72 | 78 | 84 | 90 |


建議為 <Color id="GREEN">IBM</Color> 啟用輸入隔離，以防止不同輸入匯流排中的 <Color id="GREEN">固體</Color> 原料被混用到同一張配方裡，其中也包括各種程式設計電路。這意味著，一臺擁有許多輸入匯流排的 <Color id="GREEN">IBM</Color>，可以同時支援多種不同程式設計電路。只要別忘了保持高於金屬加工機械方塊的最低需求數即可。

卷板機配方裡最常見的程式設計電路編號是 1、2、3、4、5、9 和 10。