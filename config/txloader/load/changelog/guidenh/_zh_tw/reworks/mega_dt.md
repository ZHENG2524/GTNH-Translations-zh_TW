---
item_ids:
  - gregtech:gt.blockmachines:15516
navigation:
  title: 巨型蒸餾塔
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15516
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 巨型蒸餾塔

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15516"/>
</GameScene>
<Color id="GREEN">巨型蒸餾塔（MDT）</Color> 是一臺 LuV 級多方塊，可以大批次地把流體同時分餾成 <Color id="GREEN">全部</Color> 組分，或者切換到單一組分高速蒸餾模式。整臺機器由一座大型主塔和旁邊的一根管道組成，向結構中插入額外「切片」後，塔身還可以繼續增高。如果處於蒸餾塔模式，輸出順序與 NEI 配方預覽一致，而產物數量決定結構至少需要多高。<Color id="GREEN">MDT</Color> 是普通蒸餾塔 <ItemImage id="gregtech:gt.blockmachines:1126"/> 的直接升級版，因為它在蒸餾塔模式下可提供最多 256 並行，在蒸餾室模式下可提供最多 1024 並行，支援 <Color id="GREEN">多安能源倉和雷射靶倉</Color> 以進行重度超頻，並且擁有無限制的跨級超頻能力。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除了結構以外，還有以下改動：
> - 同時支援蒸餾室模式與蒸餾塔模式
> - 蒸餾塔模式：256 並行，120% 執行速度，90% 功率係數
> - 蒸餾室模式：$$256 \times (1 + \text{塔高} \div 2)$$ 並行，150% 執行速度，50% 功率係數
> - 透過矽岩處理線將解鎖階段後移到 LuV
> - 結構包含可追加的「切片」，因此整體尺寸可變

## 搭建
<Color id="GREEN">MDT</Color> 沒有分級結構部件。根據追加的輸出切片數量不同，整機高度範圍在 30 到 54 格之間。結構可以自然分成 5 個部分，而且全部都是必需的。最底部是控制器所在的基座，也是輸入匯流排、維護倉和能源倉的放置區域。結構左側是一根小型青銅「輸出管」，輸入倉需要放在這裡。另一側則是一根類似的鋼製管道，輸出匯流排固定放在這邊。鋼製輸入管上方是冷凝塔，那裡可以放置輸出倉，數量會隨切片數量從 3 個增加到 11 個。至於真正的大頭成本，則集中在中間那根塔身本體上，而那裡不能放置任何倉室或匯流排。

## 基礎結構需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15516"/><ItemImage id="gregtech:gt.blockmachines:15516"/>
- 361 個 <ItemLink id="gregtech:gt.blockcasings4:1"/><ItemImage id="gregtech:gt.blockcasings4:1"/>
- 215 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.2"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.2"/>
- 179 個 <ItemLink id="gregtech:gt.sheetmetal:324"/><ItemImage id="gregtech:gt.sheetmetal:324"/>
- 100-166 個 <ItemLink id="gregtech:gt.blockcasings14:5"/><ItemImage id="gregtech:gt.blockcasings14:5"/>
- 99 個 <ItemLink id="gregtech:gt.blockframes:306"/><ItemImage id="gregtech:gt.blockframes:306"/>
- 80-81 個 <ItemLink id="gregtech:gt.blockcasings2:12"/><ItemImage id="gregtech:gt.blockcasings2:12"/>
- 43-44 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 41 個 <ItemLink id="gregtech:gt.blockcasings2"/><ItemImage id="gregtech:gt.blockcasings2"/>
- 1+ 個能源倉（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0-1 個輸入倉（替換左側青銅管道方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0-1 個輸出匯流排（替換右側鋼管道方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 3 個輸出倉（替換右側青銅管道方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

## 每增加 1 個切片需要：
- 57 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.2"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.2"/>
- 48 個 <ItemLink id="gregtech:gt.blockcasings4:1"/><ItemImage id="gregtech:gt.blockcasings4:1"/>
- 32 個 <ItemLink id="gregtech:gt.sheetmetal:324"/><ItemImage id="gregtech:gt.sheetmetal:324"/>
- 27 個 <ItemLink id="gregtech:gt.blockframes:306"/><ItemImage id="gregtech:gt.blockframes:306"/>
- 16 個 <ItemLink id="gregtech:gt.blockcasings14:5"/><ItemImage id="gregtech:gt.blockcasings14:5"/>
- 16 個 <ItemLink id="gregtech:gt.blockcasings2:12"/><ItemImage id="gregtech:gt.blockcasings2:12"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 1 個輸出倉（替換右側青銅管道方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

## 最大尺寸需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15516"/><ItemImage id="gregtech:gt.blockmachines:15516"/>
- 553 個 <ItemLink id="gregtech:gt.blockcasings4:1"/><ItemImage id="gregtech:gt.blockcasings4:1"/>
- 443 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.2"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.2"/>
- 307 個 <ItemLink id="gregtech:gt.sheetmetal:324"/><ItemImage id="gregtech:gt.sheetmetal:324"/>
- 164-230 個 <ItemLink id="gregtech:gt.blockcasings14:5"/><ItemImage id="gregtech:gt.blockcasings14:5"/>
- 207 個 <ItemLink id="gregtech:gt.blockframes:306"/><ItemImage id="gregtech:gt.blockframes:306"/>
- 135-136 個 <ItemLink id="gregtech:gt.blockcasings2:12"/><ItemImage id="gregtech:gt.blockcasings2:12"/>
- 66-67 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 41 個 <ItemLink id="gregtech:gt.blockcasings2"/><ItemImage id="gregtech:gt.blockcasings2"/>
- 1+ 個能源倉（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個輸入匯流排（任意矽岩強化蒸餾機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0-1 個輸入倉（替換左側青銅管道方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0-1 個輸出匯流排（替換右側鋼管道方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 11 個輸出倉（替換右側青銅管道方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">MDT</Color> 的每個側面都可以共牆，以節省機械方塊與倉室。不過這臺機器的結構天生不太適合共牆，除非做垂直共牆、把整體高度堆到 105 格，否則節省下來的材料並不多。

## 使用
<Color id="GREEN">MDT</Color> 現在有兩種工作模式，分別如下：

### 蒸餾塔模式：
在這個模式下，<Color id="GREEN">MDT</Color> 會像普通蒸餾塔一樣，把輸入流體一次性分餾成全部組分。每種組分都會根據 NEI 配方預覽，輸出到結構的不同高度層。順序為從左到右、再從下到上。舉例來說，蒸餾石油時，產物順序就是含硫重燃油、含硫輕燃油、含硫石腦油、含硫煉油氣。在這個模式下，機器擁有 256 並行、120% 的執行速度，以及普通蒸餾塔 90% 的耗電。

### 蒸餾室模式：
在這個模式下，<Color id="GREEN">MDT</Color> 會執行普通蒸餾室配方，只接受 1 種輸入並產生 1 種輸出。具體輸出哪一種，需要在控制器或輸入匯流排中放入對應的程式設計電路來指定。使用這個模式時，機器擁有 150% 的執行速度和 50% 的耗電。需要注意的是，雖然實際上只有最底部的輸出倉會被使用，但整座結構仍然必須把所有輸出倉都放滿，機器才能成型。此模式下的並行數為：
<Latex formula="256 \times \Biggl( 1+\frac{\text{塔高}}{2} \Biggr)"/>
其中 `塔高` 指的是結構中的中間切片數量（不包括頂層切片）。這意味著並行範圍會根據結構高度落在 512 到 1024 之間。