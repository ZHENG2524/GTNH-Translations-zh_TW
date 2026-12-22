---
navigation:
  parent: /items_blocks_index.md
  title: ME輸入匯流排
  icon: appliedenergistics2:item.ItemMultiPart:240
categories:
- devices
item_ids:
- appliedenergistics2:item.ItemMultiPart:240
- ae2fc:part_fluid_import
- thaumicenergistics:part.base
---

# 輸入匯流排

<Row>
<ItemImage id="appliedenergistics2:item.ItemMultiPart:240" scale="4"/>

<ItemImage id="ae2fc:part_fluid_import" scale="4"/>

<ItemImage id="thaumicenergistics:part.base" scale="4"/>

</Row>

輸入匯流排會從其所連接的容器中抽出物品和流體（以及附屬新增的其他類型），並存入[網路儲存](../ae2_mechanics/import_export_storage.md)。

為減少卡頓，輸入匯流排會在近期未輸入的情況下進入某種「睡眠模式」，此時其工作速度較慢，並會在其輸入物品時被喚醒並逐漸進入正常狀態（每秒傳輸4次）。

輸入匯流排是[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 過濾

預設情況下，輸入匯流排會輸入所有其能存取的事物。放入其過濾槽的物品會加入白名單，也即只會輸入其中指明的事物。

如果沒有所需物品或流體，可從NEI中拖曳以放入過濾槽。

用流體容器（如鐵桶或流體儲罐）右擊即可將流體設為過濾，而非鐵桶和儲罐物品。

## 升級

輸入匯流排支援以下[升級](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:27" /> 增加過濾槽位數
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" /> 提升單次操作傳輸量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> 使得匯流排能按耐久度或忽略物品NBT過濾
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" /> 加入紅石控制功能，使其會在高訊號、低訊號、遇脈衝時啟動

## 速度

| 加速卡數 | 每次傳輸移動的物品數 |
|:---------|:---------------------|
| 0        | 1                    |
| 1        | 8                    |
| 2        | 32                   |
| 3        | 64                   |
| 4        | 96                   |

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:240" />
