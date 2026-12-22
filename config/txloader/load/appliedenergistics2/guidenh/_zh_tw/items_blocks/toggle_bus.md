---
navigation:
  parent: /items_blocks_index.md
  title: ME觸發匯流排
  icon: appliedenergistics2:item.ItemMultiPart:80
categories:
- network infrastructure
item_ids:
- appliedenergistics2:item.ItemMultiPart:80
- appliedenergistics2:item.ItemMultiPart:100
---

# 觸發匯流排

<GameScene zoom="8" showBackground={false}>
  <ImportStructure src="../assets/structures/toggle_bus.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

觸發匯流排是與<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />和其他線纜功能類似的匯流排，區別在於其連接狀態會受紅石訊號調控。可用其連通或切斷[ME網路](../ae2_mechanics/me_network_connections.md)的連接。

觸發匯流排會在收到紅石訊號時連通連接，<ItemLink id="appliedenergistics2:item.ItemMultiPart:100" />則行為相反，會在收到紅石訊號時斷開連接。

需要注意，切換連接狀態會導致網路重啟並重新統計所連的裝置。

觸發匯流排屬於[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:80" input="appliedenergistics2:item.ItemMultiPart:16" />

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:100" />
