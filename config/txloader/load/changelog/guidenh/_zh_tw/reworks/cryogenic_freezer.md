---
item_ids: 
  - gregtech:gt.blockmachines:15565
navigation:
  title: 凜冰冷凍機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15565
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 凜冰冷凍機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15565"/>
</GameScene>

<Color id="GREEN">凜冰冷凍機（CF）</Color> 是一臺 IV 級多方塊，用於批次冷卻熱錠和高溫流體。<Color id="GREEN">CF</Color> 是 <Color id="GREEN">真空冷凍機</Color> 的直接升級版，因為它擁有 <Color id="BLUE">300%</Color> 速度、只消耗原本 <Color id="GREEN">90%</Color> 的 EU/t，並提供固定 <Color id="RED">16</Color> 並行。<Color id="GREEN">CF</Color> 在執行時會透過專用的 <Color id="GREEN">凜冰輸入倉</Color> 持續消耗 10 L/s 的 <Color id="GREEN">極寒之凜冰</Color>。一旦供應中斷，機器會立刻崩潰，並隨機觸發一項維護問題。只有當[吸熱冰箱](../multis/endothermic_fridge.md) 能真正吃滿它的 256 並行（通常意味著 4 次以上超頻），或用上亞空間冷卻時，它才會明顯強於 <Color id="GREEN">凜冰冷凍機</Color>。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 更高速度：220% -> 300%
> - 更多並行：8 -> 16

## 搭建
<Color id="GREEN">凜冰冷凍機</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15565"/><ItemImage id="gregtech:gt.blockmachines:15565"/>
- 46-56 個 <ItemLink id="miscutils:gtplusplus.blockcasings.3:10"/><ItemImage id="miscutils:gtplusplus.blockcasings.3:10"/>
- 24 個 <ItemLink id="miscutils:blockFrameGtGrisium"/><ItemImage id="miscutils:blockFrameGtGrisium"/>
- 1+ 個 <ItemLink id="gregtech:gt.blockmachines:967"/><ItemImage id="gregtech:gt.blockmachines:967"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">凜冰冷凍機</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">凜冰冷凍機</Color> 是 <Color id="GREEN">真空冷凍機</Color> 的直接升級版，因為它擁有 300% 速度、只消耗原本 90% 的 EU/t，並提供固定 16 並行。

<Color id="GREEN">凜冰冷凍機</Color> 在執行時會透過專用的 <Color id="GREEN">凜冰輸入倉</Color> 持續消耗 10 L/s 的 <Color id="GREEN">極寒之凜冰</Color>。一旦供應中斷，機器會立刻崩潰，並隨機觸發一項維護問題。極寒之凜冰的主要來源，是歐羅巴上的進化寒霜烈焰使者，或是凜冰蜂。若有需要，也可以先把烈焰粉進一步加工成暴雪粉，再走對應產線來補足原料。