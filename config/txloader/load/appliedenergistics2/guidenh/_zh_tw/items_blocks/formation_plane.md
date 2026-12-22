---
navigation:
  parent: /items_blocks_index.md
  title: ME成型面板
  icon: appliedenergistics2:item.ItemMultiPart:320
categories:
- devices
item_ids:
- appliedenergistics2:item.ItemMultiPart:320
---

# 成型面板

<Row gap="20">
<ItemImage id="appliedenergistics2:item.ItemMultiPart:320" scale="4" />
<ItemImage id="ae2fc:part_fluid_formation_plane" scale="4" />
</Row>

成型面板能放置方塊和投出物品。它會在[裝置](../ae2_mechanics/devices.md)（如<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />和<ItemLink id="appliedenergistics2:tile.BlockInterface" />）將物品存入[網路儲存](../ae2_mechanics/import_export_storage.md)時放置或投出它們，與僅存入的<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />工作方式類似。

<GameScene width="220" height="150" zoom="4" interactive={true}>
  <ImportStructure src="../assets/structures/formation_plane_demonstration.snbt" />
  <IsometricCamera yaw="-30" pitch="30" />
</GameScene>

在[管道子網路](../tricks_example/pipe_subnet.md)等設施中，此[裝置](../ae2_mechanics/devices.md)的行為方式類似儲存匯流排；如果需要放置方塊或投出物品而非傳輸的話，也能替代儲存匯流排。

成型面板是[線纜子部件](../ae2_mechanics/cables_subparts.md)。

**記得在你認領的區塊內允許放置假玩家**

## 過濾

預設情況下，成型面板不會放置或投出任何東西。放入其過濾槽的物品會加入白名單，也即只會放置其中指明的事物。

如果沒有所需物品或流體，可從NEI中拖曳以放入過濾槽。

用流體容器（如鐵桶或流體儲罐）右擊即可將流體設為過濾，而非鐵桶和儲罐物品。

## 優先順序

單擊GUI右上角扳手圖示以設定優先順序。進入網路的物品會優先送至優先順序最高的儲存位置。

## 設定

*   成型面板可設定為放置方塊或投出物品。

## 升級

成型面板支援如下[升級](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:27" />：增加過濾槽位數
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" />：使得面板能按耐久度或忽略物品NBT過濾
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" />：將白名單變為黑名單

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:320" />
