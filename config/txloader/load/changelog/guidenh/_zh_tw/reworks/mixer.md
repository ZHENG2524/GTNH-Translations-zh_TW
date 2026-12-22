---
item_ids:
  - gregtech:gt.blockmachines:15566
navigation:
  title: 工業攪拌機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15566
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業攪拌機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15566"/>
</GameScene>
<Color id="GREEN">工業攪拌機</Color> 是一臺 IV 級多方塊，用於混合合金和其他粉末混合物。<Color id="GREEN">IMM</Color> 是單方塊攪拌機和蒸汽攪拌機的直接升級版，最高可達 <Color id="RED">900%</Color> 速度，並且每個電壓等級可提供 <Color id="BLUE">8</Color> 並行。UIV+ 玻璃還允許 <Color id="GREEN">IMM</Color> 使用一個多安能源倉來替代普通能源倉。若想在同一臺機器中同時使用不同程式設計電路，建議為 <Color id="GREEN">IMM</Color> 啟用輸入隔離。

<br clear="all"/>

> [!NOTE]
> 與舊版工業攪拌機相比，除了結構變化外，還有如下改動：
> - 分級物品管道：速度取決於物品管道方塊等級，可從 200% 提升到 900%！
> - 新機械方塊：外觀更帥了！
> - 多安能源倉：從無盡玻璃及以上等級開始解鎖！

## 搭建
<Color id="GREEN">IMM</Color> 有一個分級結構部件。物品管道方塊決定機器的速度加成。玻璃可以使用任意等級，且不會影響機器執行，但 UIV+ 玻璃允許 <Color id="GREEN">IMM</Color> 使用一個多安能源倉來替代普通能源倉。匯流排和倉室可以替換結構中任意位置的攪拌機機械方塊。<Color id="RED">不支援雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `item_pipe` 與 `glass` 子通道指定這些部件的等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15566" /> <ItemImage id="gregtech:gt.blockmachines:15566" />
- 5-45 個 <ItemLink id="gregtech:gt.blockcasings12:13" /> <ItemImage id="gregtech:gt.blockcasings12:13" />
- 30 個任意等級玻璃
- 24 個 <ItemLink id="gregtech:gt.sheetmetal:316" /> <ItemImage id="gregtech:gt.sheetmetal:316" />
- 10 個物品管道方塊 <ItemImage id="gregtech:gt.blockcasings11" />
- 5 個 <ItemLink id="gregtech:gt.blockcasings4:11" /> <ItemImage id="gregtech:gt.blockcasings4:11" />
- 1+ 個能源倉（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意攪拌機機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">IMM</Color> 的每個側面都可以共牆，以節省機械方塊、板金屬和匯流排/倉室。由於沒有任何配方的單次耗電會超過 1A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉，但若使用的是多安能源倉則不適用。

## 使用
<Color id="GREEN">IMM</Color> 是單方塊攪拌機和蒸汽攪拌機的直接升級版，最高可達 900% 速度，並且每個電壓等級可提供 8 並行，如下表所示。UIV+ 玻璃還允許 <Color id="GREEN">IMM</Color> 使用一個多安能源倉來替代普通能源倉。

### 並行：

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 |

### 速度：
| 等級 | 物品管道方塊 | 速度 |
| --------------- | --------------- | --------------- |
| 1 | 錫 | 200% |
| 2 | 黃銅 | 300% |
| 3 | 琥珀金 | 400% |
| 4 | 鉑 | 500% |
| 5 | 鋨 | 600% |
| 6 | 量子 | 700% |
| 7 | 通流琥珀金 | 800% |
| 8 | 黑鈽 | 900% |