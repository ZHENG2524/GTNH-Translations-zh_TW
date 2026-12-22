---
navigation:
  parent: /items_blocks_index.md
  title: P2P通道
  icon: appliedenergistics2:item.ItemMultiPart:460
categories:
- devices
---
# P2P通道

# 點對點通道
P2P通道的使用方法與特性詳見[AE2 機制-P2P通道](../ae2_mechanics/p2p_tunnels.md)。

<Row>
<ItemImage id="appliedenergistics2:item.ItemMultiPart:460" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:461" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:462" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:463" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:466" scale="4" />
</Row>
<Row>
<ItemImage id="appliedenergistics2:item.ItemMultiPart:467" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:468" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:470" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:471" scale="4" />
<ItemImage id="appliedenergistics2:item.ItemMultiPart:472" scale="4" />
</Row>

2P通道是在網路中傳輸物品、流體、紅石訊號、能量、光、[頻道](../ae2_mechanics/channels.md)等事物的一種方式，且不必直接與網路互動。P2P通道有多種變種，每種只能傳輸一類事物。可將它們看做能遠距直接連接兩方塊的傳送門。這種連接有確定的輸入和輸出端，而並非雙向的。

![Portal](../assets/images/p2p_portal.png)

例如，朝向物品P2P通道的漏斗和直接放在木桶上的漏斗沒有區別，物品可以正常傳輸。

<GameScene width="300" height="200" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_hopper_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

但是，相鄰放置的兩個木桶不會互相傳輸物品。

<GameScene width="300" height="200" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_barrel_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

也有其他變種，如紅石P2P通道。

<GameScene width="350" height="200" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_redstone.snbt" />
  <IsometricCamera yaw="0" pitch="50" />
</GameScene>

## P2P通道的類型與調諧

<GameScene width="400" zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_tunnels.snbt" />
  <IsometricCamera yaw="180" pitch="0" />
</GameScene>

P2P通道有許多種類，所有的ME P2P通道均可直接合成。特別地，可以用物品右擊任意P2P通道：
- ME P2P通道需手持任意[線纜](cables.md)右擊調諧
- 紅石P2P通道需手持紅石元件右擊調諧
- 物品P2P通道需手持箱子或漏斗右擊調諧
- 流體P2P通道需手持鐵桶或玻璃瓶右擊調諧
- 能源P2P通道需手持能量容器右擊調諧
- 光P2P通道需手持火把或螢光石右擊調諧

某些P2P通道的特性比較奇怪。比如，ME P2P通道的頻道無法穿過其他ME P2P通道，能源P2P通道則會因自身[能量](../ae2_mechanics/energy.md)消耗而剋扣途徑能量的2.5%（FE、E）。

## P2P通道的最常見用途

P2P通道的最常見用途是透過ME P2P通道以高效傳輸[頻道](../ae2_mechanics/channels.md)。傳輸大量頻道不再需要一束緻密線纜了，一根緻密線纜就已足夠。

在此範例中，8個ME P2P通道輸入端會從主網路的<ItemLink id="appliedenergistics2:tile.BlockController" />中傳輸256（8*32）個頻道，其餘8個ME P2P輸出端則將其送至其他位置。注意每個P2P通道輸入和輸出端只佔用1個頻道。如此就可在單根線纜中傳輸大量頻道了。而因為P2P通道均位於專用[子網路](../ae2_mechanics/subnetworks.md)中，它們甚至不會佔用主網路的頻道！此外，注意P2P通道可直接面向控制器放置，可在兩者間放入[緻密線纜](cables.md#智慧線纜)以視覺化被傳輸的頻道。

<GameScene width="350" height="300" zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/structures/p2p_compact_channels.snbt" />
  <IsometricCamera yaw="120" pitch="30" />

</GameScene>

另一範例（與[量子橋](quantum_bridge.md)共同運用）可見下方用畫圖畫出來的粗略圖案：

![P2P和量子橋](../assets/images/p2p_quantum_network.png)

## 巢狀

但是，這一系統無法在單根線纜中傳輸無限頻道。ME P2P通道的頻道無法穿過其他ME P2P通道，也因此無法巢狀它們。注意位於外層紅色線纜上的ME P2P通道處於離線狀態。這一性質僅適用於ME P2P通道，其他種類的P2P通道則可穿過ME P2P通道；比如，此處連接的紅石P2P通道能正常工作。

<GameScene width="350" height="300" zoom="3" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_nesting.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

## 連接

<GameScene zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/p2p_linking_frequency.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

P2P通道連接可用<ItemLink id="appliedenergistics2:item.ToolMemoryCard" />建立。連接頻率會在P2P通道背面顯示為2x2的顏色陣列。
- Shift右擊以生成新P2P連接頻率。
- 右擊以貼上設定或升級卡，或連接頻率。

Shift右擊的通道為輸入端，右擊的通道為輸出端。允許存在多個輸出端，但ME P2P通道傳輸的頻道會分給各輸出端，而非每個輸出端都獲得所有頻道，如此可避免頻道複製。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:460" />
