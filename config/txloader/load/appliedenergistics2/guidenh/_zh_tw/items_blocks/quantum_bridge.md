---
navigation:
  parent: /items_blocks_index.md
  title: 量子環
  icon: appliedenergistics2:tile.BlockQuantumLinkChamber
categories:
- network infrastructure
item_ids:
- appliedenergistics2:tile.BlockQuantumRing
- appliedenergistics2:tile.BlockQuantumLinkChamber
---

<Row>
<BlockImage id="appliedenergistics2:tile.BlockQuantumRing" scale="4"/>

<BlockImage id="appliedenergistics2:tile.BlockQuantumLinkChamber" scale="4"/>
</Row>

量子環是AE的無線跨維度頻道傳輸方案，具體機制參考[量子環](../ae2_mechanics/quantum_bridge.md)。

# 量子網橋

![量子網橋示意圖](../assets/images/quantum_bridge_demonstration.png)

量子網橋可實現[ME網路](../ae2_mechanics/me_network_connections.md)的無限距跨維度連接。該結構總共可承載32個頻道（與各面線纜連接方式無關），本質上相當於無線[緻密線纜](cables.md#緻密線纜)。

<GameScene width="400" height="300" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/quantum_bridge_internal_structure_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/quantum_bridge_internal_structure_2.snbt" />

  <BoxAnnotation color="#33dd33" min="1 1 1" max="6 2 3">
    兩端之間的虛擬線纜連接
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

重要提示：**兩端必須保持區塊載入**，若距離過遠需使用<ItemLink id="appliedenergistics2:tile.BlockSpatialPylon" />或其他區塊載入器。

# 量子環

<BlockImage id="appliedenergistics2:tile.BlockQuantumRing" scale="8" />

8個量子環圍繞<ItemLink id="appliedenergistics2:tile.BlockQuantumRing" />可構建量子網路橋。僅4個與連結倉直接相鄰的量子環可連接網路，角落的4個量子環無法連接線纜。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockQuantumRing" />

# 量子連結倉

<BlockImage id="appliedenergistics2:tile.BlockQuantumLinkChamber" scale="8" />

該方塊被<ItemLink id="appliedenergistics2:tile.BlockQuantumLinkChamber" />環繞後形成量子網路橋。連結倉本身無法連接線纜，僅在完整結構建成後接入網路。

連結倉庫存僅可存放1個<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:48" />，支援自動化存取。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockQuantumLinkChamber" />
