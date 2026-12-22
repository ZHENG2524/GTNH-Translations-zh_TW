---
navigation:
  parent: /items_blocks_index.md
  title: ME流體輸出匯流排
  icon: ae2fc:part_fluid_export
categories:
- devices
item_ids:
- ae2fc:part_fluid_export
---

# ME流體輸出匯流排

<ItemImage id="ae2fc:part_fluid_export" scale="4"/>

*「來自AE2FC的神秘力量」*

該裝置從[網路儲存](../ae2_mechanics/import_export_storage.md)中提取物品和流體（安裝擴充模組後可支援更多類型），並推送至連接的容器。

為最佳化效能，當匯流排近期無操作時會進入"休眠模式"降低執行頻率。成功輸出後將加速至全速模式（每秒4次操作）。

屬於[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 過濾設定

預設狀態下不輸出任何物品。在過濾槽中放入物品將建立白名單機制，僅允許指定物品輸出。

可透過NEI將物品或流體直接拖入過濾槽（無需實際持有該物品）。

手持流體容器（如桶或儲罐）右鍵點選可設定流體過濾（而非容器本身）。

## 升級支援

支援以下[升級卡](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:27" /> 增加過濾槽數量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" /> 提升單次操作傳輸量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" /> 將過濾模式切換為黑名單
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:53" />：向[自動合成系統](../ae2_mechanics/autocrafting.md)發起合成請求，可配置優先使用現存物品或強制合成新物品
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" /> 新增紅石控制（高電平啟用/低電平啟用/脈衝啟用）

## 傳輸速率

| 加速卡數量 | 每次操作傳輸量 |
|:-----------|:--------------|
| 0          | 1             |
| 1          | 8             |
| 2          | 32            |
| 3          | 64            |
| 4          | 96            |

## 配方

<RecipeFor id="ae2fc:part_fluid_export" />
