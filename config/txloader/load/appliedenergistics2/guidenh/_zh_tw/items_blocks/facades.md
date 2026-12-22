---
navigation:
  parent: /items_blocks_index.md
  title: 偽裝板
  icon: appliedenergistics2:item.ItemFacade:0:{itemname:"stone",x:[1,0,],modid:"minecraft"}
  position: 110
categories:
- network infrastructure
item_ids:
- appliedenergistics2:item.ItemFacade
---

# 偽裝板

偽裝板能讓基地看起來更整潔。它們能遮擋各種形制的線纜，且可由多種方塊製成。

<GameScene zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/facades_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

它們能夠遮擋線纜的每一面，但[子部件](../ae2_mechanics/cables_subparts.md)和線纜連接不會被遮斷。

<GameScene zoom="6"  interactive={false}>
  <ImportStructure src="../assets/structures/facades_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

靈活使用偽裝板。從提升基地觀感，到製造各面紋理不同的方塊，如此種種都能做到。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/structures/facades_3.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 隱藏偽裝板

手持[網路工具](network_tool.md)時偽裝板會自動隱藏。

此時可以直接與隱藏的偽裝板後方的方塊互動，無需取下偽裝板。

## 配方

將帶有想要偽裝成的紋理的方塊放在4個<ItemLink id="appliedenergistics2:item.ItemMultiPart:120" />中間即可。

<RecipeFor id='appliedenergistics2:item.ItemFacade:0:{itemname:"stone",x:[1,0,],modid:"minecraft"}'/>