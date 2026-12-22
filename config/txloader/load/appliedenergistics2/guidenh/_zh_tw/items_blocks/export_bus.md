---
navigation:
  parent: /items_blocks_index.md
  title: ME輸出匯流排
  icon: appliedenergistics2:item.ItemMultiPart:260
categories:
- devices
item_ids:
- appliedenergistics2:item.ItemMultiPart:260
- ae2fc:part_fluid_export
- thaumicenergistics:part.base:3
---

# 輸出匯流排

<Row>

<ItemImage id="appliedenergistics2:item.ItemMultiPart:260" scale="4" />

<ItemImage id="ae2fc:part_fluid_export" scale="4" />

<ItemImage id="thaumicenergistics:part.base:3" scale="4" />
</Row>


輸出匯流排會從[網路儲存](../ae2_mechanics/import_export_storage.md)中抽出物品和流體（以及附屬新增的其他類型），並存入其所連接的容器。

為減少卡頓，輸出匯流排會在近期未輸出的情況下進入某種「睡眠模式」，此時其工作速度較慢，並會在其輸出物品時被喚醒並逐漸進入正常狀態（每秒傳輸4次）。

輸出匯流排是[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 過濾

預設情況下，輸出匯流排不會輸出任何東西。放入其過濾槽的物品會加入白名單，也即只會輸出其中指明的事物。

如果沒有所需物品或流體，可從NEI中拖曳以放入過濾槽。

用流體容器（如鐵桶或流體儲罐）右擊即可將流體設為過濾，而非鐵桶和儲罐物品。

## 升級

輸出匯流排支援以下[升級](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:27" /> 增加過濾槽位數，並給予設定輸出順序的功能
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" /> 增加每次傳輸時移動的物品數
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> 將過濾模式切換為黑名單
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:53" />使匯流排能向[自動合成](../ae2_mechanics/autocrafting.md)系統傳送所需物品的請求；可設定為使用或不使用已儲存物品
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" /> 加入紅石控制功能，使其會在高訊號、低訊號、遇脈衝時啟動

## 速度

| 加速卡數 | 每次傳輸移動的物品數 |
| :------- | :------------------- |
| 0        | 1                    |
| 1        | 8                    |
| 2        | 32                   |
| 3        | 64                   |
| 4        | 96                   |

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:260" />
