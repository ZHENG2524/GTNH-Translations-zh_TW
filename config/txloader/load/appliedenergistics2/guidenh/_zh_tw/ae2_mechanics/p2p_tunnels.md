---
navigation:
  title: P2P通道
  parent: /ae2_mechanics_index.md
  icon: appliedenergistics2:item.ItemMultiPart:460

item_ids:
  - appliedenergistics2:item.ItemMultiPart:460
  - appliedenergistics2:item.ItemMultiPart:461
  - appliedenergistics2:item.ItemMultiPart:462
  - appliedenergistics2:item.ItemMultiPart:463
  - appliedenergistics2:item.ItemMultiPart:466
  - appliedenergistics2:item.ItemMultiPart:467
  - appliedenergistics2:item.ItemMultiPart:468
  - appliedenergistics2:item.ItemMultiPart:470
  - appliedenergistics2:item.ItemMultiPart:471
  - appliedenergistics2:item.ItemMultiPart:472
  - ae2fc:part_fluid_p2p_interface

quest_ids:
  - AAAAAAAAAAAAAAAAAAAAyw==
  - AAAAAAAAAAAAAAAAAAAFMw==
  - _bEWg1FHSmKu9MNhlbDlwA==
  - mk3rQ7LUQjC96FsFvDedKA==
---

# P2P通道

<GameScene zoom="4" width="300" height="200" interactive={false} allowLayerSlider={false}>
  <ImportStructure src="../assets/structures/p2p_tunnels.snbt" />
  <IsometricCamera yaw="180" pitch="0" />
</GameScene>

P2P通道是一種讓物品、流體、紅石訊號、能源、光照和[頻道](../ae2_mechanics/channels.md)等內容在不與網路直接互動的情況下在網路中傳輸的手段。在GTNH中，你還可以用它來並行化樣板。P2P通道有許多變種，但每種通道只傳輸其特定類型的內容。它們本質上如同傳送門，把相距遙遠的兩個方塊面直接連接起來。它們不是雙向的，而是有明確的輸入端和輸出端。

![通道示意圖](../assets/images/p2p_portal.png)

# <ItemLink id="appliedenergistics2:item.ItemMultiPart:460" showIcon="left"/>

ME P2P通道是一種用於傳輸AE頻道的P2P通道。它可以把最多32個頻道傳輸給所有輸出端（所有輸出端共享輸入端的頻道）。與其他P2P通道不同，ME P2P通道本身需要在一個獨立於被傳輸網路的ME網路上執行。

## ME P2P通道的簡單用例

在本例中，黃色的無控制器小型獨立AE網路把左側主控制器的32個頻道傳輸到右側。在這裡，每個ME終端佔用一個頻道。
  <GameScene zoom="4"  width="400">
    <ImportStructure src="../assets/structures/p2p_me.snbt" />
    <IsometricCamera yaw="-60" pitch="30" />
  </GameScene>

## ME P2P通道的規模化用例
  
  在本例中，帶主控制器的黃色獨立ME網路專用於傳輸ME頻道。P2P傳輸既可以透過線纜進行，也可以透過量子環進行。

<GameScene zoom="3"  width="400">
  <ImportStructure src="../assets/structures/compact_p2p_me.snbt" />
  <IsometricCamera yaw="-60" pitch="30" />
</GameScene>
  
再舉一例，其中結合了[量子環](quantum_bridge.md)的使用，請看下面的網路圖：

  ![P2P與量子橋](../assets/images/p2p_quantum_network.png)


## 通道類型與調諧

P2P通道有許多類型。只有ME P2P通道可以直接合成，其餘類型都是用特定物品右鍵點選其他P2P通道來製成的：
- P2P通道 - ME：用任意[ME線纜](../items_blocks/cables.md)右鍵點選即可轉換。
- P2P通道 - 紅石：用任意紅石元件右鍵點選即可轉換。
- P2P通道 - 物品：用箱子右鍵點選即可轉換。
- P2P通道 - 流體：用桶、水瓶或任意 <ItemImage id="EnderIO:itemLiquidConduit:0" label="right"/> 右鍵點選即可轉換。
- P2P通道 - RF：用任意 <ItemImage id="EnderIO:itemPowerConduit:0" label="right"/> 右鍵點選即可轉換。
- P2P通道 - 光照：用火把或螢光石右鍵點選即可轉換。
- P2P通道 - OC：用任意 <ItemImage id="OpenComputers:cable" label="right"/> 右鍵點選即可轉換。
- P2P通道 - 聲音：用音符盒右鍵點選即可轉換。
- P2P通道 - GT EU：用任意GT導線或GT線纜右鍵點選即可轉換。
- P2P通道 - ME介面，<br><RecipesFor id="appliedenergistics2:item.ItemMultiPart:471" />
- P2P通道 - ME二合一介面，<br><RecipesFor id="ae2fc:part_fluid_p2p_interface" />

這些P2P變種的使用方法與特性基本上與ME P2P通道相同，<Color id="YELLOW">但某些通道類型有一些特殊之處</Color>：

- 物流型P2P通道會盡力把輸入**均勻分配**到所有輸出端。
- 物品與流體P2P通道沒有內建的推送或拉取。僅僅用一條P2P通道把兩端連接起來並不會傳輸內容；你必須在輸入端提供推力（例如漏斗、電動泵等），或在輸出端提供拉力，內容才會被傳輸。
- 流體P2P通道可以雙向傳輸，但輸入端仍然只能有一個。
- GT EU P2P通道會從輸出端按每安培電流間接抽取5%的電壓稅，與現代能源P2P通道非常相似。例如，若輸入為8192V 16A，對應輸出將為7782V 16A。

## <ItemLink id="appliedenergistics2:item.ItemMultiPart:471" showIcon="left"/>與<ItemLink id="ae2fc:part_fluid_p2p_interface" showIcon="left"/>
這是GTNH新增的兩種P2P通道。它們不是用來傳輸的，而是像介面/雙介面那樣，用來推送樣板材料。因此，下面場景中標紅的用法是無效的：樣板無法由P2P通道 - 介面/雙介面傳輸到輸出端；樣板應當放在**輸入端**。目前，輸入端和輸出端都可以把樣板材料推送到相鄰方塊。如果某個埠正對著無法接受材料的方塊，該埠將被忽略。每個面板都具有[介面](../items_blocks/interface.md) / [雙介面](../items_blocks/interface.md)的基本功能。每個P2P通道 - 介面/雙介面的阻擋模式都必須逐個單獨設定。每個P2P通道 - 介面/雙介面實際上都包含與輸入端相同的樣板。

使用它們時，你只需把樣板放入輸入端，即可並行化樣板材料，實現物理並行。 

  <GameScene zoom="3" showBackground={false} width="400" height="200">
    <ImportStructure src="../assets/structures/p2p_interface.snbt" />
    <TextAnnotation pos="0.5 2 5.5" color="#ff0000" text="把樣板放進這個介面裡無法正常工作。"/>
    <TextAnnotation pos="4.5 1.7 5" color="#00ff00" text="把樣板放進這個輸入端，即可把材料送往可用的埠。" maxWidth="180"/>
  </GameScene>

# 巢狀
但是，你不能借此在單根線纜上傳送無限多的頻道。ME P2P通道的頻道不會穿過另一個ME P2P通道，因此無法遞迴巢狀它們。可以觀察到紅色線纜上外層的ME P2P通道處於離線狀態。注意，這只適用於ME P2P通道，其他類型的P2P通道可以穿過ME P2P通道，比如紅石P2P通道就工作正常。

<GameScene zoom="3" width="600" height="300" align="center" allowLayerSlider={false} >
    <ImportStructure src="../assets/structures/p2p_nesting_mechanics.snbt" />
    <ImportPonder src="../assets/ponder/p2p_nesting.json" />
</GameScene>

# 通道綁定

P2P通道連接的兩端可以用 <ItemLink id="appliedenergistics2:item.ToolMemoryCard" showIcon="left"/> 來綁定。你用Shift+右鍵點選的通道將成為輸入端，而你直接右鍵點選的通道將成為輸出端。輸出端可以有多個，但對於ME P2P通道來說，輸入端的頻道會在各輸出端之間被均分，因此你無法複製頻道。

# 合成配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:460" />