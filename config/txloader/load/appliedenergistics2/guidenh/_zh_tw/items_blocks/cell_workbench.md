---
navigation:
  parent: /items_blocks_index.md
  title: 元件工作台
  icon: appliedenergistics2:tile.BlockCellWorkbench
categories:
- machines
item_ids:
- appliedenergistics2:tile.BlockCellWorkbench
---

# 元件工作台

<ItemImage id="appliedenergistics2:tile.BlockCellWorkbench" scale="4" />

元件工作台可用於配置[儲存元件](storage_cells.md)和<ItemLink id="appliedenergistics2:item.ItemViewCell" />。

可向元件裝入[升級卡](upgrade_cards.md)，或配置「分區」以限定元件可儲存的物品種類。

如果沒有所需物品或流體，可從NEI中拖曳以放入過濾槽。

用流體容器（如鐵桶或流體儲罐）按下<Color id="YELLOW"><KeyBind id="key.container_interaction.desc" /></Color>即可將流體設為過濾，而非鐵桶和儲罐物品。

## 設定

元件工作台左上角和右上角有若干按鈕，部分按鈕僅對支援此功能的元件顯示：

* **清空**：清除工作台中的所有分區設定。
* **分區儲存**：根據當前元件中已有的物品自動填充分區。
* **複製模式**：設定取出元件後是否保留工作台中的分區設定。預設會清空；啟用保留後，可將同一分區設定複製到其他元件。若新元件本身已有分區設定，則優先使用元件自身的設定。
* **模糊對比**：安裝<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" showIcon="left" linksTo="../items_blocks/upgrade_cards.md#模糊卡"/>後可用，用於調整分區的模糊匹配方式。
* **礦典過濾**：安裝<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:55" showIcon="left" linksTo="../items_blocks/upgrade_cards.md#礦典過濾卡"/>後可用，用於調後可用，可輸入礦典名進行過濾。啟用後會隱藏普通分區槽，並優先於模糊模式。
* **限制設定**：點選後可進入GUI設定：
  * **最大物品數量**：限制元件中所有物品的總數量，並非分別限制每種物品。
  * **最大物品種類**：限制元件最多儲存的物品種類數。
  
  輸入`0`表示不限制對應專案。限制值不會超過元件自身的容量和最大種類數。點選重置按鈕可清除兩項限制。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockCellWorkbench" />