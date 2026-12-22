---
navigation:
  parent: /items_blocks_index.md
  title: ME破壞面板
  icon: appliedenergistics2:item.ItemMultiPart:300
categories:
- devices
item_ids:
- appliedenergistics2:item.ItemMultiPart:300
- appliedenergistics2:item.ItemMultiPart:301
---

# ME破壞面板

<GameScene zoom="8" showBackground={false} interactive={false}>
  <ImportStructure src="../assets/structures/annihilation_plane.snbt" />
</GameScene>

破壞面板能破壞方塊和撿起物品。它會將物品輸入[網路儲存](../ae2_mechanics/import_export_storage.md)，與<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />工作方式類似。普通情況下，它會主動拾取破壞方塊後目標位置附近的物品；對於直接碰撞到面板的物品，則只會拾取位於面板表面碰撞範圍內的物品。

破壞面板只能破壞滿足一定條件的方塊，例如不能破壞空氣、液體、基岩、終界傳送門、終界傳送門框架和命令方塊，並且方塊硬度必須非負，同時還需要透過挖掘權限檢查。

<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />和帶有此附魔的工具表現相同，但是能耗為破壞面板的16倍。

破壞面板是[線纜子部件](../ae2_mechanics/cables_subparts.md)。

**記得在你認領的區塊內允許假玩家放置**

## 過濾

破壞面板只會在掉落物或物品能存入網路時破壞方塊或撿起物品。也即*需要限制其網路中可儲存物品的種類*才能過濾破壞面板，通常會將其放在[子網路](../ae2_mechanics/subnetworks.md)中。使用<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />或設定[分區](cell_workbench.md)的[元件](storage_cells.md)可達成這一點。

<GameScene width="300" height="200" zoom="6" interactive={true}>
  <ImportStructure src="../assets/structures/annihilation_filtering.snbt" />
  <DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
    過濾目標方塊的掉落物
  </DiamondAnnotation>
  <DiamondAnnotation pos=".5 0.5 2.5" color="#00ff00">
    對掉落物進行儲存分區
  </DiamondAnnotation>
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

破壞面板過濾的是*掉落物*。因此假如要設定僅破壞<ItemLink id="etfuturum:amethyst_cluster_2:6" />，則面板必須附有精準採集。未長成的紫晶芽什麼都不會掉落，而網路永遠能存下「空氣」，因此普通的破壞面板會一直破壞它們。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:300" />