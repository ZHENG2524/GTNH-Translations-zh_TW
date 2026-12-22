---
item_ids:
  - gregtech:gt.blockmachines:15752
navigation:
  title: L.A.T.E.X.
  parent: multis.md
  icon: gregtech:gt.blockmachines:15752
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# L.A.T.E.X.

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15752" />
</GameScene>

<Color id="GREEN">L.A.T.E.X.</Color> 是一臺 HV 級多方塊包線機，全稱為 <Color id="GREEN">層壓式敷層與熱封閉外塗機</Color>（Laminated Application and Thermal Enclosure eXpert）。它可以看作是單方塊組裝機做線纜包覆的直接升級版，因為執行速度達到 <Color id="GREEN">200%</Color>、耗電僅為通常的 <Color id="RED">85%</Color>，並且每個電壓等級都會提供 <Color id="BLUE">8</Color> 並行。此外，機器還會根據物品管道方塊的等級，額外獲得可疊加的 6.25% 橡膠減免；若將一枚彈性奇點放入控制器，還能把並行數翻倍、再獲得 25% 橡膠減免，並解鎖多安能源倉和雷射靶倉。

<br clear="all"/>

## 搭建：

<Color id="GREEN">L.A.T.E.X.</Color> 只有一個分級部件：物品管道方塊。它們的等級決定了整臺機器的總橡膠減免。匯流排和倉室可以替換結構中的任意機械方塊位置。玻璃必須使用同一等級才能成型，但不會影響機器執行。只有在控制器中放入 <Color id="GREEN">彈性奇點</Color> 後，機器才支援多安能源倉和雷射靶倉；否則雖然可以放多個普通能源倉來超頻，但不能使用這兩類高階能源倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，其中子通道 `item_pipe` 用於指定物品管道方塊等級，`glass` 用於指定玻璃等級。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:15752" /><ItemImage id="gregtech:gt.blockmachines:15752"/>
- 14-36 個 <ItemLink id="gregtech:gt.blockcasings8"/> <ItemImage id="gregtech:gt.blockcasings8"/>
- 32 個等級玻璃（任意等級） <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 16 個 <ItemLink id="gregtech:gt.blockframes:649"/><ItemImage id="gregtech:gt.blockframes:649"/>
- 6 個物品管道方塊（分級）<ItemImage id="gregtech:gt.blockcasings11:5"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40"/>
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90"/>
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>

### 共牆：

<Color id="GREEN">L.A.T.E.X.</Color> 可以在四個側面共牆，以節省機械方塊、玻璃、框架和匯流排/倉室。由於它的所有配方都不會超過 1A，因此甚至可以讓 <u>__兩__</u> 臺機器共用 <u>__一__</u> 個能源倉。

## 使用：

<Color id="GREEN">L.A.T.E.X.</Color> 作為線纜包覆用途上的組裝機升級版，提供 200% 執行速度、85% 耗電，以及每個電壓等級 8 並行，具體如下表所示。除此之外，物品管道方塊的等級還會額外提供可疊加的橡膠聚合物減免。

### 並行數：

|  | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
|  | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 |
| ES | 16 | 32 | 48 | 64 | 80 | 96 | 112 | 128 | 144 | 160 | 176 | 192 | 208 | 224 | 240 |

> [!NOTE]
> 這裡的 「ES」 指控制器中放入了 <Color id="GREEN">彈性奇點</Color>。

| 物品管道方塊 | 橡膠減免 |
|--------------- | --------------- |
| 錫 | 6.25% |
| 黃銅 | 12.50% |
| 琥珀金 | 18.75% |
| 鉑 | 25.00% |
| 鋨 | 31.25% |
| 量子 | 37.50% |
| 通流琥珀金 | 43.75% |
| 黑鈽 | 50.00% |

## 彈性奇點

將一枚 <Color id="GREEN">彈性奇點</Color> 放入 <Color id="GREEN">L.A.T.E.X.</Color> 的控制器後，並行數會翻倍、橡膠減免會再額外增加 25%，同時還會解鎖多安能源倉和雷射靶倉。也就是說，這臺機器的上限可以達到 240 並行和 75% 橡膠聚合物減免。

彈性奇點本體需要在 <Color id="GREEN">終極工作台</Color> 中合成，而組成它的五種奇點則都要在 <Color id="GREEN">中子態素壓縮機</Color> 或 <Color id="GREEN">亞穩態黑洞遏制場</Color> 中製造。因此，這個升級在 UV 之前基本無法安裝，而且奇點也不能在多臺機器之間共用。每種奇點都需要 113,771,520L 的對應材料，具體如下：

- 橡膠奇點：12,345 張超緻密橡膠片，或 790,080 張普通橡膠片
- 矽橡膠奇點：12,345 張超緻密矽橡膠片，或 790,080 張普通矽橡膠片
- 聚氯乙烯奇點：12,345 張超緻密聚氯乙烯片，或 790,080 張普通聚氯乙烯片
- 丁苯橡膠奇點：12,345 張超緻密丁苯橡膠片，或 790,080 張普通丁苯橡膠片
- 聚苯硫醚奇點：12,345 張超緻密聚苯硫醚片，或 790,080 張普通聚苯硫醚片