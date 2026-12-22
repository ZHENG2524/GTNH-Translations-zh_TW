---
navigation:
  parent: /items_blocks_index.md
  title: ME控制器
  icon: appliedenergistics2:tile.BlockController
categories:
- network infrastructure
item_ids:
- appliedenergistics2:tile.BlockController
- appliedenergistics2:tile.BlockCreativeEnergyController
---

# 控制器
<Row>
  <BlockImage id="appliedenergistics2:tile.BlockController" meta="1" nbt='{inv:{},proxy:{p:0,g:6L,k:-1L},orientation_up:"UP",id:"BlockController",orientation_forward:"EAST",internalCurrentPower:0.0d}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockCreativeEnergyController" meta="1" nbt='{inv:{},proxy:{p:0,g:11L,k:-1L},orientation_up:"UP",id:"BlockCreativeEnergyController",orientation_forward:"EAST",internalCurrentPower:"9.22337203685477E14d"}' scale="4" />
</Row>

控制器是[ME網路](../ae2_mechanics/me_network_connections.md)的尋路中心。若沒有控制器，則網路是「自組織」網路，且最多只能包含8臺佔用頻道的[裝置](../ae2_mechanics/devices.md)。

同一個[ME網路](../ae2_mechanics/me_network_connections.md)中不允許存在多組控制器。

控制器每面提供32個[頻道](../ae2_mechanics/channels.md)。

每個控制器方塊需要消耗6 AE/t才可正常工作。每個控制器方塊可儲存8000 AE，更大的網路可能需要額外的能量儲存容量。詳細資訊參見[能量](../ae2_mechanics/energy.md)。

多方塊控制器的結構相對自由。

<GameScene width="400" height="200" zoom="2" showBackground={false}>
  <ImportStructure src="../assets/structures/controllers.snbt" />
  <IsometricCamera yaw="195" pitch="25" />
</GameScene>

不過，仍有幾條需要遵守的規則：

1.  同一個[ME網路](../ae2_mechanics/me_network_connections.md)的所有控制器方塊必須相鄰，否則所有方塊都會變紅。
2.  控制器的尺寸需小於等於7x7x7，否則會變紅。
3.  控制器中方塊最多只能在1個軸向方向上有2個相鄰方塊，若有方塊違反此規則，控制器會失效並變紅。

<GameScene width="350" zoom="2" showBackground={false}>
  <ImportStructure src="../assets/structures/controller_rules.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

在遵守所有規則且供給能量的情況下，控制器會發光並循環變色。

右擊控制器可開啟和<ItemLink id="appliedenergistics2:item.ToolNetworkTool" />相同的GUI。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockController" />
