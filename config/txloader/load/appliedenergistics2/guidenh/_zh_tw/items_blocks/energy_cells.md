---
navigation:
  parent: /items_blocks_index.md
  title: 能源元件
  icon: appliedenergistics2:tile.BlockDenseEnergyCell
categories:
- network infrastructure
item_ids:
- appliedenergistics2:tile.BlockEnergyCell
- appliedenergistics2:tile.BlockDenseEnergyCell
- appliedenergistics2:tile.BlockCreativeEnergyCell
- appliedenergistics2:item.ItemMultiPart:690
---

# 能源元件

<Row gap="20">
  <BlockImage id="appliedenergistics2:tile.BlockEnergyCell" scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockDenseEnergyCell" scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockCreativeEnergyCell" scale="4" />
</Row>

能源元件給予網路更大的[能量](../ae2_mechanics/energy.md)容量。一定量的能量快取能減少大量輸入輸出造成的能量尖峰影響，更大的能量儲存容量則使得網路能在脫離供電時（例如晚上的太陽能板陣列）運作，也可處理[空間儲存](../ae2_mechanics/spatial_io.md)產生的巨量瞬時能量消耗。

## 填充條

<Row>
<BlockImage id="appliedenergistics2:tile.BlockEnergyCell" scale="4" />
</Row>

元件側面的填充條對應其能量水平。

*   充滿程度少於25%時為0。
*   充滿程度在25%到50%之間時為1。
*   充滿程度在50%到75%之間時為2。
*   充滿程度在75%到99%之間時為3。
*   充滿程度超過99%時為4。

## 元件種類

*   <ItemLink id="appliedenergistics2:tile.BlockEnergyCell" />可儲存200kAE，能輕鬆應對普通網路的能量尖峰；通常，每個網路中放一個就夠了。
*   <ItemLink id="appliedenergistics2:tile.BlockDenseEnergyCell" />可儲存1.6MAE，適用於脫離能量供應執行網路的情況和處理大型[空間儲存](../ae2_mechanics/spatial_io.md)的巨量瞬時能量消耗。
*   <ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyCell" />是用於測試的創造模式物品，能提供無！限！能！量！

## 配方

<Row>
  <RecipeFor id="appliedenergistics2:tile.BlockEnergyCell" />

  <RecipeFor id="appliedenergistics2:tile.BlockDenseEnergyCell" />
</Row>
