---
item_ids:
  - gregtech:gt.blockmachines:15543
navigation:
  title: 工業焦爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15543
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業焦爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15543"/>
</GameScene>
<Color id="GREEN">工業焦爐（ICO）</Color> 是一臺 EV 級多方塊，用於批次把原木燒成木炭，並額外產出一種流體副產物（煤氣、木煤氣、木醋液、木焦油或木炭副產物）。這些流體副產物可用於進一步生產乙烯、苯和甲苯等有機化合物。<Color id="GREEN">ICO</Color> 是 <Color id="GREEN">熱解爐</Color> <ItemImage id="gregtech:gt.blockmachines:15546"/> 與 <Color id="GREEN">高階焦爐</Color> <ItemImage id="Railcraft:machine.alpha:12"/> 的直接升級版，因為它會按加熱線圈等級獲得 <Color id="RED">2%</Color> 的功率減免（乘算），並提供 <Color id="BLUE">32</Color> 基礎並行，以及每增加一片額外結構再獲得 <Color id="BLUE">16</Color> 並行。除永恆線圈外，額外結構片數上限為 15，也就是總長度最多 16 片。若使用無盡線圈或更高等級，<Color id="GREEN">ICO</Color> 還會解鎖使用單個 <Color id="GREEN">多安能源倉</Color> 的能力。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 「切片式架構」：ICO 現在可以新增額外「切片」，每片會根據結構等級提供 +8 或 +16 並行（最多 15 片，永恆線圈可解鎖無限切片）
> - 多安支援：使用無盡線圈或更高等級後，即可解鎖單個多安能源倉
> - EU 節省：過去按電壓等級提供 -4% EU/t，如今改為按加熱線圈等級提供 -2% EU/t（乘算）

## 搭建
<Color id="GREEN">ICO</Color> 有兩個分級結構部件。焦爐方塊決定基礎並行數，以及每片額外切片能增加多少並行；加熱線圈則決定機器的功率減免。匯流排與倉室只能替換 <u>__基礎結構__</u> 上的結構焦爐方塊，<u>__不能__</u> 放在額外切片上。<Color id="RED">不支援雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻；若加熱線圈達到無盡或更高等級，則也可以改為安裝一個多安能源倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `coke_oven_casing` 與 `coil` 子通道指定這些部件的等級，再透過 `length` 子通道指定總切片數。

### 基礎結構需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15543"/><ItemImage id="gregtech:gt.blockmachines:15543"/>
- 35-48 個 <ItemLink id="miscutils:miscutils.blockcasings:1"/><ItemImage id="miscutils:miscutils.blockcasings:1"/>
- 10 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 8 個加熱線圈（分級） <ItemImage id="gregtech:gt.blockcasings5:3"/>
- 8 個隔熱/絕熱焦爐方塊 <ItemImage id="miscutils:miscutils.blockcasings:2"/> / <ItemImage id="miscutils:miscutils.blockcasings:3"/>
- 1+ 個能源倉（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意結構焦爐方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 每片額外切片需要：
- 19 個 <ItemLink id="miscutils:miscutils.blockcasings:1"/><ItemImage id="miscutils:miscutils.blockcasings:1"/>
- 10 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 8 個加熱線圈（分級） <ItemImage id="gregtech:gt.blockcasings5:3"/>
- 5 個隔熱/絕熱焦爐方塊 <ItemImage id="miscutils:miscutils.blockcasings:2"/> / <ItemImage id="miscutils:miscutils.blockcasings:3"/>
- 3 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>

### 共牆
<Color id="GREEN">ICO</Color> 幾乎整臺結構都可以和另一臺機器在相反方向、水平翻轉後進行共牆。強烈推薦這樣擺放，因為它能節省驚人的機械方塊、框架和加熱線圈，第二臺機器幾乎等於白送。需要注意的是，在這種佈局下，匯流排與倉室只能放在基礎結構上，因此不能共享。無論功率減免有多高，都沒有任何配方會超過 1A 耗電，所以理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">ICO</Color> 是 <Color id="GREEN">熱解爐</Color> 與 <Color id="GREEN">高階焦爐</Color> 的直接升級版，因為它會按加熱線圈等級獲得 2% 的功率減免（乘算），並提供 32 基礎並行，以及每片額外切片再增加 16 並行。除永恆線圈外，額外切片數上限為 15，也就是總長度最多 16 片。

<Color id="GREEN">ICO</Color> 的主要用途，依舊是把原木燒成木炭，同時可額外產出 <u>__一種__</u> 流體副產物。具體選擇哪一種副產物，取決於放在輸入匯流排或控制器中的程式設計電路。最常見的選擇是 <Color id="GREEN">木炭副產物</Color>，因為它可以在 <Color id="GREEN">蒸餾塔</Color> <ItemImage id="gregtech:gt.blockmachines:1126"/> 中進一步拆分為二甲苯、木煤氣、木醋液和木焦油。另一個常見選擇是 <Color id="GREEN">木焦油</Color>，這樣能更直接、更高效地為硝基苯產線供料。

你還可以選擇額外消耗氮氣來提高機器速度。每處理 4 個原木，若供應 250L 氮氣，就能讓機器的處理速度翻倍；這一行為同樣由輸入匯流排或控制器中的程式設計電路決定。