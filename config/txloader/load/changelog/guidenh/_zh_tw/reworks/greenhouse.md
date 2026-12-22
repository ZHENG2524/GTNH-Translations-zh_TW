---
item_ids:
  - gregtech:gt.blockmachines:12792
navigation:
  title: 極限工業溫室
  parent: reworks.md
  icon: gregtech:gt.blockmachines:12792
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-16
---

# 極限工業溫室

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:12792"/>
</GameScene>
<Color id="GREEN">極限工業溫室（EIG）</Color> 是一臺 IV 級多方塊，用於在不搭大型農田的前提下批次種植成千上萬株作物。所有種子都會在機器內部生長並收穫，不會真的擺到世界裡，因此既能節省 TPS，也能顯著簡化物流。<Color id="GREEN">EIG</Color> 的容量由能源倉等級決定，因此也間接受玻璃等級限制。機器必須持續供水；若內部種子數量超過 1000，還必須提供 <Color id="GREEN">除草劑</Color>，否則每次操作大約會有 1% 的種子被吞。肥料則是可選項，用來提高單次收穫的總產量。

<br clear="all"/>

> [!NOTE]
> <Color id="GREEN">EIG</Color> 現在不僅外形終於像個溫室了，而且還加入了自動整地功能！結構檢查完成後，它會自動把內部泥土耕成可用農田，並自動放置水源。
> 它現在也和其他多方塊一樣，完整支援自動投影搭建！<ItemImage id="structurelib:item.structurelib.constructableTrigger" />

## 搭建
<Color id="GREEN">EIG</Color> 有一個分級結構部件。玻璃決定能源倉允許的最高等級。匯流排和倉室可以替換結構中任意位置的無菌農場機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。<Color id="GREEN">EIG</Color> 內部的泥土必須是 RandomThings 模組的 <Color id="GREEN">沃土</Color>，燈則必須是 ProjectRed Illumination 的 <Color id="GREEN">紫色燈</Color>。燈不能換成別的顏色，但可以使用已通電或反相版本。結構成型後，內部泥土會自動被耕作，水源也會免費生成，因此 <u>__無需手動擺放__</u>。如果只是供水，推薦使用 <ItemLink id="gregtech:gt.blockmachines:12972" /> <ItemImage id="gregtech:gt.blockmachines:12972" />，比普通輸入倉更合適。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:12792" /> <ItemImage id="gregtech:gt.blockmachines:12792"/>
- 102 個任意等級玻璃（需匹配電壓等級） <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 70-85 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:15" /> <ItemImage id="miscutils:gtplusplus.blockcasings.2:15" />
- 33 個 <ItemLink id="gregtech:gt.blockframes:316" /> <ItemImage id="gregtech:gt.blockframes:316" />
- 21 個 <ItemLink id="RandomThings:fertilizedDirt" /> <ItemImage id="RandomThings:fertilizedDirt" />
- 3 個紫色燈（ProjectRed Illumination，可用普通或反相版本）
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">EIG</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃、框架和匯流排/倉室。這也包括用於供水的儲液倉位置。

## 使用
<Color id="GREEN">EIG</Color> 有 3 種工作模式，如下所示。可在控制器介面中切換，或手持螺絲刀右鍵控制器切換。無論當前模式為何，只要機器處於關閉狀態，你都可以直接在控制器介面裡插入或取出種子。執行模式本身 <u>__不會__</u> 額外生成種子，只會產出作物。

- <Color id="GREEN">輸入</Color> - 透過輸入匯流排把種子（以及必要時的輔助方塊）裝入 <Color id="GREEN">EIG</Color>。不耗電。
- <Color id="RED">執行</Color> - 讓種子生長並收穫作物。若只有 1 個能源倉則消耗 1A，有 2 個能源倉時則消耗 4A。
- <Color id="BLUE">輸出</Color> - 透過輸出匯流排把種子（以及必要時的輔助方塊）從 <Color id="GREEN">EIG</Color> 中取出。不耗電。

配置選單裡的 IC2 模式原本是為 IC2 種子袋準備的，但它們在 GTNH 2.9 中已經被棄用，所以現在這個模式和濕度模式一樣都沒有實際作用，並且必須關閉，機器才能正常執行。<Color id="RED">CropsNH</Color> 種子也 <u>__不受支援__</u>，應改用 [工業農場](../crops/if.md) 處理。

對於普通作物而言，基礎執行時間為 5 秒；從 EV 之後開始，每高一個電壓等級，實際執行時間都會繼續縮短，最低可降到 1 秒。你還可以透過輸入匯流排加入肥料來提高掉落量，單次執行中每份肥料都能為每株作物提供額外產量加成。另一方面，機器中的每株作物每次執行都會消耗 1000 L 水；若內部種子總數超過 1000，還需要持續供應 <Color id="GREEN">除草劑</Color>，否則每次操作都會隨機損失一部分種子。
