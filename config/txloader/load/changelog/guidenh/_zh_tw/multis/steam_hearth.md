---
item_ids:
  - gregtech:gt.blockmachines:31087
navigation:
  title: 蒸汽壁爐
  parent: multis.md
  icon: gregtech:gt.blockmachines:31087
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# 蒸汽壁爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:31087" />
</GameScene>

<Color id="GREEN">蒸汽壁爐</Color> 是一臺蒸汽時代多方塊機器，用於熔鍊、燒煉和煙燻各類原材料。它可以看作是單方塊蒸汽熔爐的直接升級版，因為它擁有 <Color id="GREEN">125%</Color> 的執行速度、只消耗通常 <Color id="BLUE">62.5%</Color> 的蒸汽，並且固定擁有 <Color id="RED">8</Color> 並行。機器分為兩個等級：基礎（T1）和高壓（T2）。和其他蒸汽時代多方塊一樣，高壓版會以雙倍蒸汽消耗換取雙倍執行速度。除此之外，蒸汽壁爐還有三種工作模式可選。預設的 <Color id="GREEN">熔鍊</Color> 模式沒有額外限制或加成；<Color id="RED">高爐</Color> 模式僅限礦石/金屬配方，但會把速度和蒸汽消耗都翻倍；<Color id="BLUE">煙燻</Color> 模式則只處理食物，同樣以雙倍速度和雙倍蒸汽消耗執行。到了 HV 階段後，<Color id="GREEN">蒸汽壁爐</Color> 基本就會被 <ItemLink id="gregtech:gt.blockmachines:1003"/> <ItemImage id="gregtech:gt.blockmachines:1003"/> 取代。

<br clear="all"/>

## 搭建：

基礎版和高壓版蒸汽壁爐在結構上的唯一區別，就是所使用的外殼材料不同。和其他蒸汽時代多方塊一樣，蒸汽只能透過 <ItemLink id="gregtech:gt.blockmachines:31040" /> <ItemImage id="gregtech:gt.blockmachines:31040" /> 輸入，也就是 <Color id="GREEN">蒸汽倉</Color>，而不是普通輸入倉。蒸汽輸入匯流排和蒸汽輸出匯流排都不會自動從相鄰容器中拉取或推送物品，因此自動化時通常還需要漏斗、EnderIO 物品導管或輸送帶模組輔助。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，其中一次手持的投影機數量會決定機器等級（1=基礎，2=高壓）。

如果預設板材由 <ItemLink id="gregtech:gt.blockmachines:112" /> <ItemImage id="gregtech:gt.blockmachines:112" /> 製作、桿則透過銼刀手工獲得，那麼一臺基礎版 <Color id="GREEN">蒸汽壁爐</Color>（包含所需倉室/匯流排）總計需要 395 個青銅錠和 9 個磚塊；高壓版則需要 359 個鋼錠、63 個青銅錠和 3 個磚塊。

### 需要：

<Row gap="20" alignItems="center">
<Column gap="8" alignItems="center">
__基礎（T1）需要：__
  - 1 個 <ItemLink id="gregtech:gt.blockmachines:31087" /><ItemImage id="gregtech:gt.blockmachines:31087" />
  - 2-6 個 <ItemLink id="gregtech:gt.blockcasings:10" /><ItemImage id="gregtech:gt.blockcasings:10" />
  - 4 個 <ItemLink id="gregtech:gt.blockcasings2:2" /><ItemImage id="gregtech:gt.blockcasings2:2" />
  - 4 個 <ItemLink id="gregtech:gt.blockcasings2:12" /><ItemImage id="gregtech:gt.blockcasings2:12" />
  - 3 個 <ItemLink id="gregtech:gt.blockcasings3:13" /><ItemImage id="gregtech:gt.blockcasings3:13"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31040"/><ItemImage id="gregtech:gt.blockmachines:31040"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31046" /><ItemImage id="gregtech:gt.blockmachines:31046"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31047" /><ItemImage id="gregtech:gt.blockmachines:31047"/>
</Column>
<Column gap="8" alignItems="center">
__高壓（T2）需要：__
  - 1 個 <ItemLink id="gregtech:gt.blockmachines:31087" /><ItemImage id="gregtech:gt.blockmachines:31087" />
  - 2-6 個 <ItemLink id="gregtech:gt.blockcasings2" /><ItemImage id="gregtech:gt.blockcasings2" />
  - 4 個 <ItemLink id="gregtech:gt.blockcasings2:3" /><ItemImage id="gregtech:gt.blockcasings2:3" />
  - 4 個 <ItemLink id="gregtech:gt.blockcasings2:13" /><ItemImage id="gregtech:gt.blockcasings2:13" />
  - 3 個 <ItemLink id="gregtech:gt.blockcasings3:14" /><ItemImage id="gregtech:gt.blockcasings3:14"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31040"/><ItemImage id="gregtech:gt.blockmachines:31040"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31046" /><ItemImage id="gregtech:gt.blockmachines:31046"/>
  - 1+ 個 <ItemLink id="gregtech:gt.blockmachines:31047" /><ItemImage id="gregtech:gt.blockmachines:31047"/>
</Column>
</Row>

### 共牆：

<Color id="GREEN">蒸汽壁爐</Color> 可以在四個側面共牆，以節省外殼和匯流排/倉室，非常推薦這麼做，因為它能顯著減少青銅與鋼的消耗。只要使用的是同類外殼，這種共牆方式也適用於其他蒸汽時代多方塊。

## 使用：

<Color id="GREEN">蒸汽壁爐</Color> 作為單方塊蒸汽熔爐的升級版，擁有 <Color id="GREEN">125%</Color> 速度、<Color id="BLUE">62.5%</Color> 蒸汽消耗和 <Color id="RED">8</Color> 並行。升級到高壓版（T2）後，執行速度和蒸汽消耗都會翻倍，具體見下表。由於它相對單方塊機器的優勢非常大，通常可以一路用到 HV。

蒸汽壁爐還提供三種專門模式，用來進一步提高特定配方的處理量。它們本質上是在模仿原版熔爐、高爐和煙燻爐。你可以在控制器介面中切換模式，也可以直接對控制器使用螺絲刀切換。

- <Color id="GREEN">熔鍊</Color>：沒有限制，也沒有額外收益。預設的通用模式。
- <Color id="RED">高爐</Color>：僅限礦石/金屬配方，速度與蒸汽消耗都翻倍。
- <Color id="BLUE">煙燻</Color>：僅限生食類配方，速度與蒸汽消耗都翻倍。

下面兩張表總結了兩個等級蒸汽壁爐在三種模式下的蒸汽消耗和處理速度。作為參照，原版熔爐每秒熔鍊 0.10 個物品，原版高爐/煙燻爐則是每秒 0.20 個物品。

### __基礎（T1）__

|  | <Color id="GREEN">熔鍊</Color> | <Color id="RED">高爐</Color> | <Color id="BLUE">煙燻</Color> |
| --------------- | --------------- | --------------- | --------------- |
| 最大蒸汽消耗 | 800 L/s | 1,600 L/s | 1,600 L/s |
| 最高速度 | 0.78 物品/秒 | 1.54 物品/秒 | 1.54 物品/秒 |

### __高壓（T2）__

|  | <Color id="GREEN">熔鍊</Color> | <Color id="RED">高爐</Color> | <Color id="BLUE">煙燻</Color> |
| --------------- | --------------- | --------------- | --------------- |
| 最大蒸汽消耗 | 1,600 L/s | 3,200 L/s | 3,200 L/s |
| 最高速度 | 1.54 物品/秒 | 3.08 物品/秒 | 3.08 物品/秒 |
