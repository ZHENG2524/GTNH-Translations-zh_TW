---
navigation:
  parent: /items_blocks_index.md
  title: 充能器
  icon: appliedenergistics2:tile.BlockCharger
categories:
- machines
item_ids:
- appliedenergistics2:tile.BlockCharger
---

# 充能器

<ItemImage id="appliedenergistics2:tile.BlockCharger" scale="4" />

充能器能為其支援的工具和<ItemLink id="gregtech:gt.metaitem.01:8516" />充能。

需向其頂面或底面供能，AE2[線纜](cables.md)和其他模組的能量線纜均可。充能器能接受AE2能量（AE）和Forge能量（FE）。其允許從各面輸入輸出物品。只有產物才會被抽出，因此不需要設定過濾。可用<ItemLink id="appliedenergistics2:item.ToolCertusQuartzWrench" />旋轉以實現自動化。

可將<ItemImage id="gregtech:gt.metaitem.01:8516" /><ItemLink id="gregtech:gt.metaitem.01:8516" />充能為<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:1" />，或是將<ItemLink id="minecraft:compass" showIcon="left"/>變為<ItemLink id="appliedenergistics2:tile.BlockSkyCompass" showIcon="left"/>。

~~在頂面或底面放置<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:46" />並右擊手搖即可手工充能物品。~~

## 簡單自動化

如下例，充能器的可旋轉性使其能按下述方式半自動化：

<GameScene zoom="4" showBackground={false} interactive={false}>
  <ImportStructure src="../assets/structures/charger_hopper.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockCharger" />