---
item_ids:
  - gregtech:gt.blockmachines:15558
navigation:
  title: 分子重組儀
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15558
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-23
---

# 大型分子重組儀

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15558"/>
</GameScene>
<Color id="GREEN">大型分子重組儀</Color> 是一臺 LuV 級多方塊，用於改變物品的分子結構並生成新產物。<Color id="GREEN">大型分子重組儀</Color> 沒有對應的單方塊版本，也沒有任何可擴充的分級加成。它全部 18 種配方都是一對一轉化，唯一消耗只有電力。<Color id="GREEN">大型分子重組儀</Color> 最常見的用途，是把螢光石轉化為 <Color id="GREEN">陽光化合物</Color>，不過無論是蜜蜂、真空反應爐還是核融合反應爐，都是顯著更好的來源。至於拿它跑石墨烯，吞吐量並不值得認真投入。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構

## 搭建
<Color id="GREEN">大型分子重組儀</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的分子抑制機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15558" /> <ItemImage id="gregtech:gt.blockmachines:15558" />
- 95-104 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1:11" /> <ItemImage id="miscutils:gtplusplus.blockspecialcasings.1:11" />
- 35 個 <ItemLink id="GoodGenerator:speedingPipe" /> <ItemImage id="GoodGenerator:speedingPipe" />
- 30 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 14 個 <ItemLink id="gregtech:gt.blockcasings8:7" /> <ItemImage id="gregtech:gt.blockcasings8:7" />
- 1+ 個能源倉（任意分子抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意分子抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意分子抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意分子抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意分子抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">大型分子重組儀</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室。這包括左右兩側的強化鍍銥機械方塊，以及背面的玻璃。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">大型分子重組儀</Color> 的使用方式本身沒有太多特別之處。它沒有任何分級成長，也只有不完美超頻。你基本上只是在用一臺耗電換產物的一對一轉化機。

實際應用裡，它最常被拿來做 <Color id="GREEN">陽光化合物</Color>，但如果你的目標是長期、大規模供應，那麼更值得投入的路線通常是蜜蜂、真空反應爐或核融合反應爐。至於石墨烯，這臺機器的產量通常低到不值得專門圍繞它搭完整產線。