---
navigation:
  parent: /items_blocks_index.md
  title: ME流體輸入匯流排
  icon: ae2fc:part_fluid_import
categories:
- devices
item_ids:
- ae2fc:part_fluid_import
---

# ME流體輸入匯流排

<ItemImage id="ae2fc:part_fluid_import" scale="4" />

*「來自AE2FC的神秘力量」*

輸入匯流排從相鄰容器中提取物品和流體（透過模組支援可處理更多類型），並將其存入[網路儲存](../ae2_mechanics/import_export_storage.md)。

為減少延遲，若輸入匯流排近期未執行匯入操作，將進入"休眠模式"低速執行，成功匯入物品後會喚醒並加速至全速執行（每秒4次操作）。

該裝置屬於[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 過濾設定

預設情況下會匯入所有可存取物品。在過濾槽中放入物品將啟用白名單模式，僅允許指定物品被匯入。

即使未實際擁有某物品，仍可透過NEI將其拖入過濾槽。

右鍵點選流體容器（如桶或儲罐）可設定流體過濾器而非容器物品本身。

## 可安裝升級

輸入匯流排支援以下[升級卡](upgrade_cards.md)：
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:27" /> 增加過濾槽數量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> 提升單次操作傳輸量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" /> 將過濾模式切換為黑名單
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" /> 新增紅石控制（高電平啟用/低電平啟用/脈衝啟用）

## 執行速度

| 加速卡數量 | 單次操作傳輸量 |
|:-----------|:--------------|
| 0          | 1             |
| 1          | 8             |
| 2          | 32            |
| 3          | 64            |
| 4          | 96            |

## 配方

<RecipeFor id="ae2fc:part_fluid_import" />
