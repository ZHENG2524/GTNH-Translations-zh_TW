---
item_ids:
  - gregtech:gt.blockmachines:15550
navigation:
  title: 工業洗礦廠
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15550
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業洗礦廠

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15550"/>
</GameScene>
<Color id="GREEN">工業洗礦廠（OWP）</Color> 是一臺 EV 級多方塊，用於對粉碎礦石執行洗礦或簡易洗礦。兩者的區別在於，後者明顯更快，但不會從礦石中產出任何副產物。<Color id="GREEN">OWP</Color> 是單方塊洗礦機和簡易洗礦機的直接升級版，因為它可以處理這兩類配方，擁有 <Color id="RED">500%</Color> 速度，並且每個電壓等級可提供 <Color id="BLUE">4</Color> 並行。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 拆分：這臺多方塊現已 <u>__不再__</u> 處理化學浸洗配方。相關內容請參見 [工業化學浸洗機](./chem_bath.md)

## 搭建
<Color id="GREEN">OWP</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的洗礦廠機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。機器內部的水只需一次性灌滿作為啟動成本，可以透過蓄水倉或輸入倉注入。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15550"/><ItemImage id="gregtech:gt.blockmachines:15550"/>
- 70-85 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:4"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:4"/>
- 15 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 7 個 <ItemLink id="gregtech:gt.blockcasings2:3"/><ItemImage id="gregtech:gt.blockcasings2:3"/>
- 1+ 個能源倉（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 1+ 個輸出匯流排（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意洗礦廠機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">OWP</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室，其中也包括負責供水的蓄水倉。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">OWP</Color> 是單方塊洗礦機和簡易洗礦機的直接升級版，因為它可以處理這兩類配方，擁有 500% 速度，並且每個電壓等級可提供 4 並行，如下表所示。


| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |


<Color id="GREEN">OWP</Color> 有兩種執行模式，均可在控制器介面中切換。洗礦機模式尤其適合礦石處理產線，因為它速度很快且會產出副產物。

- 洗礦機模式：每份消耗 200L 水來處理粉碎礦石。會產出副產物。
- 簡易洗礦機模式：每份消耗 100L 水來處理粉碎礦石與含雜粉。不會產出副產物。