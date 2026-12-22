---
navigation:
  parent: /items_blocks_index.md
  title: ME IO埠
  icon: appliedenergistics2:tile.BlockIOPort
categories:
- devices
item_ids:
- appliedenergistics2:tile.BlockIOPort
---

# ME IO埠

<ItemImage id="appliedenergistics2:tile.BlockIOPort" scale="4" />

IO埠會藉助[網路儲存](../ae2_mechanics/import_export_storage.md)迅速填滿或清空[儲存元件](storage_cells.md)。

可被<ItemLink id="appliedenergistics2:item.ToolCertusQuartzWrench" />旋轉。

## 設定

*   IO埠可設定為在元件為空、元件裝滿、工序完成時將元件移至輸出槽。
*   若裝有<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" />，則會出現紅石訊號相關的選項。
*   在GUI中央有一指示傳輸方向的箭頭，方向可為從元件至[網路儲存](../ae2_mechanics/import_export_storage.md)和從網路儲存至元件。

## 升級

IO埠支援如下[升級](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" /> 提升單次操作傳輸量
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:26" /> 新增紅石控制（高電平啟用/低電平啟用/脈衝啟用）

頻率：冷狀態5tick(0.25s)操作一次，隨即進入熱狀態1tick(0.05s)操作一次。
速度：操作一次轉移 256*(2^加速卡數量) 物品。  即最速是40960物品/s

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockIOPort" />

利用這些特性，甚至可以（僅舉例）：（流體也可以）(一般生存中都比較無用……)

1、將「數字化」的物品自動「實質化」(針對所有物品，無序標記) ：ME-IO埠所在網路僅使用儲存匯流排進行物品儲存，設定成將硬碟的內容匯出；

2、在一定數量範圍內抽取出網路中所有可抽取的物品：ME-IO埠設定為將網路中的內容寫入元件，工序完成後到輸出格；

3、自動壓縮同類物品儲存佔用位元組；

4、高速管道：ME物品傳輸。

5、打包機：將多個物品打包為1個，而後可以解壓。

6、搭配元件工作台對存放雜物的元件進行「磁碟整理」。
