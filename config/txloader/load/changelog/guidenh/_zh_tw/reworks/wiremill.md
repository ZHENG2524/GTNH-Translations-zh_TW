---
item_ids:
  - gregtech:gt.blockmachines:15511
navigation:
  title: 工業線纜機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15511
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-26
---

# 工業線纜機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15511"/>
</GameScene>
<Color id="GREEN">工業線纜機（IWF）</Color> 是一臺 IV 級多方塊，用於把金屬拉制成線材。<Color id="GREEN">IWF</Color> 是單方塊線材軋機的直接升級版，因為它會按物品管道方塊等級獲得最高 400% 的速度加成，只消耗原本 75% 的 EU/t，並且每個電壓等級可提供 4 並行。若想在同一臺機器中同時使用不同程式設計電路，建議為 <Color id="GREEN">IWF</Color> 啟用輸入隔離。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 分級物品管道：速度加成取決於物品管道方塊等級，可從 50% 提升到 400%（舊上限為 300%）
> - 新結構：機械方塊空間更多，可容納更多匯流排與倉室

## 搭建
<Color id="GREEN">IWF</Color> 有一個分級結構部件。物品管道方塊決定機器的速度加成。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的線材軋機機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `item_pipe` 與 `glass` 子通道指定這些部件的等級。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:15511" /> <ItemImage id="gregtech:gt.blockmachines:15511" />
- 14-35 個 <ItemLink id="miscutils:miscutils.blockcasings:6" /> <ItemImage id="miscutils:miscutils.blockcasings:6" />
- 15 個任意等級玻璃
- 3 個物品管道方塊 <ItemImage id="gregtech:gt.blockcasings11:5" />
- 1+ 個能源倉（任意線材軋機機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意線材軋機機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意線材軋機機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意線材軋機機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意線材軋機機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆：
<Color id="GREEN">IWF</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。
## 使用

| 等級 | 物品管道方塊 | 速度加成 |
| --------------- | --------------- | --------------- |
| 1 | 錫 | 50% |
| 2 | 黃銅 | 100% |
| 3 | 琥珀金 | 150% |
| 4 | 鉑 | 200% |
| 5 | 鋨 | 250% |
| 6 | 量子 | 300% |
| 7 | 通流琥珀金 | 350% |
| 8 | 黑鈽 | 400% |

----------


| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |


### 輸入隔離
建議為 <Color id="GREEN">IWF</Color> 啟用輸入隔離，以防止不同輸入匯流排中的 <u>__固體__</u> 原料被混用到同一張配方裡，其中也包括程式設計電路。這意味著，一臺擁有許多輸入匯流排的 <Color id="GREEN">IWF</Color>，可以同時支援許多不同的電路配方。