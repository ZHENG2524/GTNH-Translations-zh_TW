---
navigation:
  parent: /items_blocks_index.md
  title: 空間儲存元件
  icon: appliedenergistics2:item.ItemSpatialStorageCell.2Cubed
categories:
- tools
item_ids:
- appliedenergistics2:item.ItemSpatialStorageCell.2Cubed
- appliedenergistics2:item.ItemSpatialStorageCell.16Cubed
- appliedenergistics2:item.ItemSpatialStorageCell.128Cubed
---

# 空間儲存元件

<Row>
<ItemImage id="appliedenergistics2:item.ItemSpatialStorageCell.2Cubed" scale="4"/>
<ItemImage id="appliedenergistics2:item.ItemSpatialStorageCell.16Cubed" scale="4"/>
<ItemImage id="appliedenergistics2:item.ItemSpatialStorageCell.128Cubed" scale="4"/>
</Row>

空間儲存元件可用於[儲存物理空間中的某一區域](../ae2_mechanics/spatial_io.md)。可用於<ItemLink id="appliedenergistics2:tile.BlockSpatialIOPort" />和[儲存元件](storage_cells.md)不同，空間元件不可重新格式化。

**空間元件使用後便無法重置，無法重新格式化，無法重設尺寸。**&zwnj;如果需要更改所定義區域尺寸，應新製作元件。

## 配方

<Row>
    <Recipe id="appliedenergistics2:item.ItemSpatialStorageCell.2Cubed" handlerId="Shapeless" />
    <Recipe id="appliedenergistics2:item.ItemSpatialStorageCell.16Cubed" handlerId="Shapeless" />
    <Recipe id="appliedenergistics2:item.ItemSpatialStorageCell.128Cubed" handlerId="Shapeless" />
</Row>

# 外殼

元件可由空間元件和外殼合成，也可在外殼配方中央放入空間元件：

<Row>
    <Recipe id="appliedenergistics2:item.ItemSpatialStorageCell.2Cubed" />
    <Recipe id="appliedenergistics2:item.ItemSpatialStorageCell.2Cubed" handlerId="Shapeless" />
</Row>

外殼自身的配方如下：

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:39" />

# 空間元件

空間元件是空間儲存元件的核心。每級元件容量的邊長是前一級元件的8倍。

<Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:32" />
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:33" />
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:34" />
</Row>