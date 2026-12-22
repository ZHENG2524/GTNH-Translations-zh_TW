---
navigation:
  parent: /items_blocks_index.md
  title: 物質炮
  icon: appliedenergistics2:item.ToolMassCannon
categories:
- tools
item_ids:
- appliedenergistics2:item.ToolMassCannon
---

# 物質炮

<ItemImage id="appliedenergistics2:item.ToolMassCannon" scale="4" />

物質炮是能將小型物品彈射出去的行動式軌道炮，彈藥包括<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:6" />和金屬粒。傷害由發射的物品決定，金粒（10點傷害）之類較「重」的物品造成的傷害比物質球（2點傷害）之類較輕的物品更多。每次發射基礎消耗1600AE。

配置「matterCannonBlockDamage」為true時，物質炮會根據方塊硬度和彈藥傷害破壞方塊。

可在<ItemLink id="appliedenergistics2:tile.BlockCharger" />中為其充能。

物質炮和[儲存元件](storage_cells.md)表現類似，可將其放入<ItemLink id="appliedenergistics2:tile.BlockChest" />的元件槽以補充彈匣。

## 升級

物質炮支援如下[升級](upgrade_cards.md)，需用<ItemLink id="appliedenergistics2:tile.BlockCellWorkbench" />裝入：
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> 啟用按耐久度過濾或忽略物品NBT
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" /> 將過濾模式切換為黑名單
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" /> 提升單發能耗以增強威力
* ~~<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:68" /> 元件滿載時銷毀多餘物品（需謹慎設定分區）~~
* ~~<ItemLink id="ae2fc:energy_card" /> 增加電池容量~~

## 配方

<RecipeFor id="appliedenergistics2:item.ToolMassCannon" />
