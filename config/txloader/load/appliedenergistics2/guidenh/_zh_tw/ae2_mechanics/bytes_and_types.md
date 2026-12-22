---
navigation:
  parent: /ae2_mechanics_index.md
  title: 位元組與類型
  icon: appliedenergistics2:item.ItemExtremeStorageCell.Universe
---

# Bytes and Types

<Column>
  <Row>
    <ItemImage id="appliedenergistics2:item.ItemBasicStorageCell.1k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemBasicStorageCell.4k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemBasicStorageCell.16k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemBasicStorageCell.64k" scale="4" />
  </Row>

  <Row>
    <ItemImage id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemAdvancedStorageCell.1024k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemAdvancedStorageCell.4096k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" scale="4" />
  </Row>
</Column>

[儲存元件](../items_blocks/storage_cells.md)由 **位元組（Bytes）** 和 **類型（Types）** 兩個屬性決定。位元組與現實中的電腦類似，用於衡量儲存元件能夠容納的總資料量；類型則表示儲存元件中可以儲存多少種不同的物品。

每一種唯一的物品都會佔用一個類型。例如：

- 4096 個圓石只佔用 **1 種類型**；
- 16 把附魔或耐久不同的劍則佔用 **16 種類型**。

每個儲存元件都擁有固定數量的位元組空間。每種類型在存入時都會預先消耗一定數量的位元組（具體數值取決於儲存元件容量），而每個物品則額外佔用 **1 bit（位）** 的儲存空間。因此：

- 8 個物品佔用 1 位元組；
- 一整組 64 個物品佔用 8 位元組；

無論這些物品在 ME 網路外是否能夠堆疊，其儲存開銷都相同。例如，64 個相同的馬鞍與 64 個圓石佔用的位元組數完全一致。

同樣地，每個物品佔用 1 bit，因此：

- 8 個物品 = 1 位元組；
- 對於流體儲存元件而言，1 位元組 = 2,048 mB 流體。

許多玩家會抱怨儲存元件能夠儲存的類型數量有限，但這實際上是一個**必要的限制**。

儲存元件會將資料直接儲存在物品自身的 NBT 中，因此具有較好的穩定性。然而，如果單個儲存元件記錄了過多類型的資料，就會導致需要向玩家同步的資料量過大，從而產生類似原版 Minecraft 中「禁人書（Book Ban）」的問題。

此外，系統中儲存的類型越多，排序和物品處理所需的運算量也會隨之增加。不過這一限制實際上並不會過於嚴苛。一個完整的<ItemLink id="appliedenergistics2:tile.BlockDrive" />最多可以容納 630 種類型，只要不把大量不可堆疊且屬性各異的物品直接存入網路，這個容量已經相當充裕。

因此，類型限制的存在，本質上是為了**強烈建議玩家不要將刷怪塔產出的數百件隨機耐久和附魔裝備直接存入 ME 網路**。

每件擁有不同耐久度或附魔的裝備都會被視為獨立類型，從而迅速消耗類型容量並造成儲存膨脹。建議在這些物品進入網路之前先進行過濾。

直接追求最高等級的儲存元件通常並不是最佳選擇。雖然高等級儲存元件擁有更多位元組容量，但其可儲存類型數量並不會增加。

因此，即使到了遊戲後期，各種容量等級的儲存元件仍然具有不同的應用場景和取捨。

## 儲存元件容量與成本對比

| 儲存元件 | 位元組數 | 類型數 | 每種類型開銷 |
| --- | ---: | ---: | ---: |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.1k" />        |      1,024 | 63 |       8 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.4k" />        |      4,096 | 63 |      32 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.16k" />       |     16,384 | 63 |     128 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.64k" />       |     65,536 | 63 |     512 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" />   |    262,144 | 63 |   2,048 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.1024k" />  |  1,048,576 | 63 |   8,192 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.4096k" />  |  4,194,304 | 63 |  32,768 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" /> | 16,777,216 | 63 | 131,072 |

<Column>
  <Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:35" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:37" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:57" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:59" />
  </Row>

  <Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:35" handlerId="gt.recipe.circuitassembler" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:37" handlerId="gt.recipe.circuitassembler" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:57" handlerId="gt.recipe.circuitassembler" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:59" handlerId="gt.recipe.circuitassembler" />
  </Row>
</Column>

## 不同類型數量下的實際儲存容量

類型所佔用的預留空間使得一個僅儲存 1 種類型的儲存元件，其可儲存容量約為存滿 63 種類型時的兩倍。

| 儲存元件 | 儲存 1 種類型時容量 | 儲存 63 種類型時容量 |
| --- | ---: | ---: |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.1k" />            |       8,128 |      4,160 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.4k" />            |      32,512 |     16,640 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.16k" />           |     130,048 |     66,560 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.64k" />           |     520,192 |    266,240 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" />       |   2,080,768 |  1,064,960 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.1024k" />      |   8,323,072 |  4,259,840 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.4096k" />      |  33,292,288 | 17,039,360 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" />     | 133,169,152 | 68,157,440 |

![A Cell With 1 Type](../assets/images/1_type_cell.png)

![A Cell With 63 Types](../assets/images/63_type_cell.png)