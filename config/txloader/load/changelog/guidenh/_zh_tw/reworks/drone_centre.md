---
item_ids:
  - gregtech:gt.blockmachines:15568
navigation:
  title: 無人機控制中心
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15568
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-23
---

# 無人機控制中心

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15568"/>
</GameScene>
<Color id="GREEN">無人機控制中心</Color> 是一臺 IV 級多方塊，用於自動維護修理、供電控制，以及監控附近機器。<Color id="RED">無人機</Color> 透過輸入匯流排放入結構中，並會為範圍內所有安裝了 <Color id="BLUE">無人機下行模組</Color> <ItemImage id="gregtech:gt.blockmachines:9401" /> 的機器提供服務。該模組會替換原本的維護倉。<Color id="GREEN">控制中心</Color> 本身不消耗任何電力，自動維護也完全免費，但每秒都有極小機率讓當前無人機墜毀並直接虛空。無人機總共有四個等級，範圍更大、壽命更長；T4 無人機還會解鎖跨維度連接能力。很遺憾，它們並不會真的飛出去，也不會離開控制中心。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊的主要改動如下：
> - 新同步邏輯：機器控制現在真正不再依賴視線直連
> - 自定義機器分組：你可以把機器整理進自定義分組，方便集中管理
> - 改進的開關按鈕：現在可以按分組一次性開關整組機器
> - 跨維度連接：使用新的 T4 無人機可啟用跨維度連接與近乎無限的控制範圍
> - 連接金鑰：防止你的 T4 無人機誤連到其他玩家的鑽井設施
> - 產量記錄器：可追蹤你的工廠到底實際產出了什麼


## 搭建
<Color id="GREEN">無人機控制中心</Color> 沒有分級結構部件，也不需要維護倉、能源倉或消聲倉。它唯一必需的介面只有一個輸入匯流排，用來放入無人機。漢麻混凝土可以使用任意顏色，且不會影響機器執行。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構。

<Color id="GREEN">無人機控制中心</Color> 獨有的部件是 <Color id="BLUE">無人機下行模組</Color>。它會替換 <u>__其他__</u> 機器上的維護倉，從而把這些機器接入無人機網路，以實現自動維護、供電控制和監控功能。無人機下行模組每 10 秒會搜尋一次處於啟用狀態的無人機控制中心，直到成功連接為止，因此若附近放了太多尚未連接的下行模組，可能會造成明顯的卡頓尖峰。右鍵無人機下行模組可以重新命名宿控制器器，方便後續識別。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15568" /> <ItemImage id="gregtech:gt.blockmachines:15568" />
- 61 個 <ItemLink id="gregtech:gt.blockcasings2:13" /> <ItemImage id="gregtech:gt.blockcasings2:13" />
- 47 個 <ItemLink id="gregtech:gt.blockframes:305" /> <ItemImage id="gregtech:gt.blockframes:305" />
- 29 個 <ItemLink id="chisel:hempcrete" />（任意顏色）<ItemImage id="chisel:hempcrete" />
- 28 個 <ItemLink id="gregtech:gt.blockframes:32" /> <ItemImage id="gregtech:gt.blockframes:32" />
- 20-26 個 <ItemLink id="gregtech:gt.blockcasings2" /> <ItemImage id="gregtech:gt.blockcasings2" />
- 1+ 個輸入匯流排（任意脫氧鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />

### 共牆
多臺機器可以共用同一個 <Color id="BLUE">無人機下行模組</Color> 而不會互相衝突；它們在供電控制與監控介面中依然會分別顯示。

## 使用
<Color id="RED">無人機</Color> 透過結構上的輸入匯流排放入。機器啟動時，控制器會消耗當前可用的最高等級無人機，讓它負責服務範圍內所有安裝了 <Color id="BLUE">無人機下行模組</Color> 的機器。當前生效的無人機會一直執行，直到它因每秒一次的隨機判定而「墜毀」為止。墜毀後，這架無人機會被直接虛空，接著由輸入匯流排中下一架可用的最高等級無人機接管。你可以在控制器的 WAILA 提示中檢視當前正在生效的無人機等級；若有需要，也可以透過拆掉控制器把它取回。

### 無人機
無人機一共有四個等級。它們的功能本質相同，但高等級無人機擁有更大的工作範圍和更長的平均壽命，如下表所示。T3 和 T4 無人機甚至完全不會損壞，不過它們的解鎖時間也比自動膠帶維護倉晚得多。若要啟用跨維度連接，下行模組必須與 <Color id="GREEN">無人機控制中心</Color> 持有相同的金鑰。

| 等級 | 範圍 | 墜毀機率 | 平均壽命 | 跨維度 |
| --------------- | --------------- | --------------- | --------------- | --------------- |
| 1 | 128 | 每秒 1 / 28,800 | 8 小時 | 否 |
| 2 | 512 | 每秒 1 / 172,800 | 48 小時 | 否 |
| 3 | 4096 | 永不 | 無限 | 否 |
| 4 | 4096 | 永不 | 無限 | 是 |

這裡的距離由 <Color id="BLUE">無人機下行模組</Color> 與 <Color id="GREEN">無人機控制中心</Color> 控制器之間的 <Color id="RED">歐幾里得距離</Color> 決定。可透過下列公式根據座標計算：

<Latex formula="\text{距離} = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2}" />

### 供電控制
所有安裝了 <Color id="BLUE">無人機下行模組</Color> 的機器，都會顯示在控制器介面內的機器列表中。你可以在這裡重新命名機器、在世界中高亮它們，或遠端啟用/禁用它們。控制器介面中還提供了按鈕，可無視距離，一鍵啟用或禁用同一維度內的 <u>__全部__</u> 機器。在電力崩潰後重新恢復整套產線，或在升級/搬遷 <ItemLink id="gregtech:gt.blockmachines:13106" /> 前統一停機時，這套供電控制功能都非常好用。