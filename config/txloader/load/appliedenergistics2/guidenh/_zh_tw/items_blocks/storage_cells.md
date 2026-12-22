---
navigation:
  parent: /items_blocks_index.md
  title: 儲存元件
  icon: appliedenergistics2:item.ItemBasicStorageCell.1k
categories:
- tools
item_ids:
- appliedenergistics2:item.ItemMultiMaterial:39
- appliedenergistics2:item.ItemMultiMaterial:61
- ae2fc:fluid_storage_housing
- ae2fc:fluid_storage_housing:2
- ae2fc:fluid_storage_housing:1
- ae2fc:fluid_storage_housing:3
- thaumicenergistics:storage.casing
- appliedenergistics2:item.ItemMultiMaterial:39
- ae2fc:fluid_storage_housing
- appliedenergistics2:item.ItemMultiMaterial:61
- ae2fc:fluid_storage_housing:1
- appliedenergistics2:item.ItemBasicStorageCell.1k
- appliedenergistics2:item.ItemBasicStorageCell.4k
- appliedenergistics2:item.ItemBasicStorageCell.16k
- appliedenergistics2:item.ItemBasicStorageCell.64k
- appliedenergistics2:item.ItemAdvancedStorageCell.256k
- appliedenergistics2:item.ItemAdvancedStorageCell.1024k
- appliedenergistics2:item.ItemAdvancedStorageCell.4096k
- appliedenergistics2:item.ItemAdvancedStorageCell.16384k
- appliedenergistics2:item.ItemExtremeStorageCell.Quantum
- appliedenergistics2:item.ItemExtremeStorageCell.Singularity
- appliedenergistics2:item.ItemExtremeStorageCell.Universe
- appliedenergistics2:item.ItemExtremeStorageCell.Container
- appliedenergistics2:item.ToolPortableCell
- appliedenergistics2:item.ItemVoidStorageCell
- appliedenergistics2:item.ItemMultiMaterial:35
- appliedenergistics2:item.ItemMultiMaterial:36
- appliedenergistics2:item.ItemMultiMaterial:37
- appliedenergistics2:item.ItemMultiMaterial:38
- appliedenergistics2:item.ItemMultiMaterial:57
- appliedenergistics2:item.ItemMultiMaterial:58
- appliedenergistics2:item.ItemMultiMaterial:59
- appliedenergistics2:item.ItemMultiMaterial:60
- ae2fc:fluid_storage1
- ae2fc:fluid_storage4
- ae2fc:fluid_storage16
- ae2fc:fluid_storage64
- ae2fc:fluid_storage256
- ae2fc:fluid_storage1024
- ae2fc:fluid_storage4096
- ae2fc:fluid_storage16384
- ae2fc:fluid_storage.quantum
- ae2fc:fluid_storage.singularity
- ae2fc:fluid_storage.Universe
- ae2fc:multi_fluid_storage1
- ae2fc:multi_fluid_storage4
- ae2fc:multi_fluid_storage16
- ae2fc:multi_fluid_storage64
- ae2fc:multi_fluid_storage256
- ae2fc:multi_fluid_storage1024
- ae2fc:multi_fluid_storage4096
- ae2fc:multi_fluid_storage16384
- ae2fc:portable_fluid_cell
- ae2fc:fluid_storage.void
- ae2fc:fluid_storage.infinity.water
- ae2fc:fluid_part
- ae2fc:fluid_part:1
- ae2fc:fluid_part:2
- ae2fc:fluid_part:3
- ae2fc:fluid_part:4
- ae2fc:fluid_part:5
- ae2fc:fluid_part:6
- ae2fc:fluid_part:7
- thaumicenergistics:storage.essentia
- thaumicenergistics:storage.essentia:1
- thaumicenergistics:storage.essentia:2
- thaumicenergistics:storage.essentia:3
- thaumicenergistics:storage.essentia:4
- thaumicenergistics:storage.essentia:5
- thaumicenergistics:storage.essentia:6
- thaumicenergistics:storage.essentia:7
- thaumicenergistics:storage.essentia:8
- thaumicenergistics:storage.essentia:9
- thaumicenergistics:storage.essentia:10
- thaumicenergistics:storage.component
- thaumicenergistics:storage.component:1
- thaumicenergistics:storage.component:2
- thaumicenergistics:storage.component:3
- thaumicenergistics:storage.component:5
- thaumicenergistics:storage.component:6
- thaumicenergistics:storage.component:7
- thaumicenergistics:storage.component:8
- appliedenergistics2:item.ItemCreativeStorageCell
- ae2fc:creative_fluid_storage
---

# 儲存元件

<Column>
  <Row>
    <ItemImage id="appliedenergistics2:item.ItemBasicStorageCell.1k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemExtremeStorageCell.Quantum" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemExtremeStorageCell.Singularity" scale="4" />

    <ItemImage id="appliedenergistics2:item.ItemExtremeStorageCell.Universe" scale="4" />
  </Row>

  <Row>
    <ItemImage id="ae2fc:fluid_storage1" scale="4" />

    <ItemImage id="ae2fc:fluid_storage16384" scale="4" />

    <ItemImage id="ae2fc:fluid_storage.quantum" scale="4" />

    <ItemImage id="ae2fc:fluid_storage.singularity" scale="4" />

    <ItemImage id="ae2fc:fluid_storage.Universe" scale="4" />
  </Row>
  
  <Row>
    <ItemImage id="thaumicenergistics:storage.essentia" scale="4" />

    <ItemImage id="thaumicenergistics:storage.essentia:8" scale="4" />

    <ItemImage id="thaumicenergistics:storage.essentia:9" scale="4" />

    <ItemImage id="thaumicenergistics:storage.essentia:10" scale="4" />

    <ItemImage id="thaumicenergistics:storage.essentia:4" scale="4" />
  </Row>
</Column>

儲存元件是 應用能源2 中主要的儲存方式之一。它們放置在<ItemLink id="appliedenergistics2:tile.BlockDrive" />或<ItemLink id="appliedenergistics2:tile.BlockChest" />中。

有關其容量（以位元組為單位）和類型的說明，請參閱[位元組與類型](../ae2_mechanics/bytes_and_types.md)。

如果儲存元件是空的，可以手持該元件並按住 Shift + 右鍵點選，將其從外殼中取出。

## 不同類型數量下的儲存容量

由於[類型開銷](../ae2_mechanics/bytes_and_types.md)的原因，只儲存 1 種類型的儲存元件，其容量可以達到同時使用全部 63 種類型時的約 2 倍。

| 儲存元件 | 可容納數量（使用1類型） | 可容納數量（最大種類） |
| --- | ---: | ---: |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.1k" scale="4" />            |       8,128 |      4,160 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.4k" scale="4" />            |      32,512 |     16,640 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.16k" scale="4" />           |     130,048 |     66,560 |
| <ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.64k" scale="4" />           |     520,192 |    266,240 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" scale="4" />       |   2,080,768 |  1,064,960 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.1024k" scale="4" />      |   8,323,072 |  4,259,840 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.4096k" scale="4" />      |  33,292,288 | 17,039,360 |
| <ItemLink id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" scale="4" />     | 133,169,152 | 68,157,440 |
| <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Container" scale="4" />   |     524,224 |          - |
| <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Quantum" scale="4" />     |       1.07G |          - |
| <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Singularity" scale="4" /> |       4.61E |          - |
| <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Universe" scale="4" />    |       4.61E |      4.61E |

---

| 流體儲存元件 | 可容納mB（使用1類型） | 可容納mB（最大種類） |
| --- | ---: | ---: |
| <ItemLink id="ae2fc:fluid_storage1" scale="4" />            |      2,080,768 |      2,015,232 |
| <ItemLink id="ae2fc:fluid_storage4" scale="4" />            |      8,372,224 |      8,060,928 |
| <ItemLink id="ae2fc:fluid_storage16" scale="4" />           |     33,538,048 |     32,243,712 |
| <ItemLink id="ae2fc:fluid_storage64" scale="4" />           |    134,201,344 |    128,974,848 |
| <ItemLink id="ae2fc:fluid_storage256" scale="4" />          |    536,854,528 |    515,899,392 |
| <ItemLink id="ae2fc:fluid_storage1024" scale="4" />         |  2,147,467,264 |  2,063,597,568 |
| <ItemLink id="ae2fc:fluid_storage4096" scale="4" />         |  8,589,918,208 |  8,254,390,272 |
| <ItemLink id="ae2fc:fluid_storage16384" scale="4" />        | 34,359,721,984 | 33,017,561,088 |
| <ItemLink id="ae2fc:fluid_storage.quantum" scale="4" />     |           275G |              - |
| <ItemLink id="ae2fc:fluid_storage.singularity" scale="4" /> |          4.61E |              - |
| <ItemLink id="ae2fc:fluid_storage.Universe" scale="4" />    |          9.22E |          9.22E |

---

| 源質儲存元件 |類型| 可容納源質（無類型懲罰） |
| --- | ---: | ---: |
| <ItemLink id="thaumicenergistics:storage.essentia" scale="4" />   | 12 |      2,048 |
| <ItemLink id="thaumicenergistics:storage.essentia:1" scale="4" /> | 12 |      8,192 |
| <ItemLink id="thaumicenergistics:storage.essentia:2" scale="4" /> | 12 |     32,768 |
| <ItemLink id="thaumicenergistics:storage.essentia:3" scale="4" /> | 12 |    131,072 |
| <ItemLink id="thaumicenergistics:storage.essentia:5" scale="4" /> | 24 |    524,288 |
| <ItemLink id="thaumicenergistics:storage.essentia:6" scale="4" /> | 36 |  2,097,152 |
| <ItemLink id="thaumicenergistics:storage.essentia:7" scale="4" /> | 48 |  8,388,608 |
| <ItemLink id="thaumicenergistics:storage.essentia:8" scale="4" /> | 60 | 33,554,432 |
| <ItemLink id="thaumicenergistics:storage.essentia:9" scale="4" /> |  1 |       268M |

## 分區

儲存元件可以設定過濾規則，僅接受特定物品，與<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />的過濾機制類似。

儲存元件還支援元件限制功能，可將其可用容量和類型數量限制在不超過原有上限的任意值。

上述操作可在<ItemLink id="appliedenergistics2:tile.BlockCellWorkbench" />中完成。

即使玩家實際上並未擁有對應物品，也可以直接從 NEI 將其拖入過濾槽位進行設定。

## 升級

儲存元件支援以下[升級卡](upgrade_cards.md)，可透過<ItemLink id="appliedenergistics2:tile.BlockCellWorkbench" />安裝：

*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> （流體元件不可使用）允許按耐久度進行分區，並可選擇忽略物品 NBT 資料
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" /> 將過濾模式從白名單切換為黑名單
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:69" /> 為每種類型平均分配儲存位元組空間，避免單一類型佔滿整個元件
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:68" /> 當元件已滿時，自動銷毀繼續輸入的物品（若安裝均衡分配卡，則僅銷毀超出該類型分配空間的物品）。這對於防止自動化農場因儲存堵塞而停機十分有用。建議配合分區功能使用。
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:55" /> 可輸入礦物辭典過濾規則，根據物品礦典進行匹配與篩選，支援正規表示式 
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:64" /> （僅在標記過濾後生效）指定物品或流體的儲存位置，被標記的物件會僅會存入安裝了黏性卡的儲存元件，並不會被存入網路中的其他儲存裝置

# 外殼

大部分儲存元件由對應的儲存元件與外殼組裝而成，不同類型和容量的儲存元件需要使用對應的外殼。部分特殊儲存元件無需外殼，直接透過配方製作。

*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:39" /> 用於製作 1k - 64k 物品儲存元件
<br> <RecipesFor id="appliedenergistics2:item.ItemBasicStorageCell.1k" output="appliedenergistics2:item.ItemBasicStorageCell.1k" />
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="appliedenergistics2:item.ItemMultiMaterial:39" limit="3" />

*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:61" /> 用於製作 256k - 16384k 物品儲存元件
<br> <RecipesFor id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" output="appliedenergistics2:item.ItemAdvancedStorageCell.256k" />
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="appliedenergistics2:item.ItemMultiMaterial:61" />

*   <ItemLink id="ae2fc:fluid_storage_housing" /> 用於製作 1k - 64k 流體儲存元件
<br> <RecipesFor id="ae2fc:fluid_storage1" output="ae2fc:fluid_storage1"/>
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="ae2fc:fluid_storage_housing" handlerId="gt.recipe.assembler" />

*   <ItemLink id="ae2fc:fluid_storage_housing:1" /> 用於製作 256k - 16384k 流體儲存元件
<br> <RecipesFor id="ae2fc:fluid_storage256" output="ae2fc:fluid_storage256"/>
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="ae2fc:fluid_storage_housing:1" />

*   <ItemLink id="ae2fc:fluid_storage_housing:2" /> 用於製作 1k - 64k 多流體儲存元件
<br> <RecipesFor id="ae2fc:multi_fluid_storage1" output="ae2fc:multi_fluid_storage1" />
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="ae2fc:fluid_storage_housing:2" />

*   <ItemLink id="ae2fc:fluid_storage_housing:3" /> 用於製作 256k - 16384k 多流體儲存元件
<br> <RecipesFor id="ae2fc:multi_fluid_storage256" output="ae2fc:multi_fluid_storage256" />
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="ae2fc:fluid_storage_housing:3" />

*   <ItemLink id="thaumicenergistics:storage.casing" /> 用於製作源質儲存元件
<br> <RecipesFor id="thaumicenergistics:storage.essentia" output="thaumicenergistics:storage.essentia" />
<br> 單獨製作外殼的配方如下：
<br> <RecipesFor id="thaumicenergistics:storage.casing" />

# 儲存元件

儲存元件是ME儲存元件的核心部分，其容量決定了儲存元件能夠儲存多少內容。

每提升一個等級，容量都會擴大 4 倍，並需要消耗 4 個上一等級的元件進行合成，也可透過電路組裝機直接製作。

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

# 儲存元件

常規物品儲存元件最多可儲存 63 種不同類型的物品，並提供所有標準容量等級。

<Column>
  <Row>
    <Recipe id="appliedenergistics2:item.ItemBasicStorageCell.1k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemBasicStorageCell.4k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemBasicStorageCell.16k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemBasicStorageCell.64k" handlerName="無序合成" />
  </Row>

  <Row>
    <Recipe id="appliedenergistics2:item.ItemAdvancedStorageCell.256k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemAdvancedStorageCell.1024k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemAdvancedStorageCell.4096k" handlerName="無序合成" />

    <Recipe id="appliedenergistics2:item.ItemAdvancedStorageCell.16384k" handlerName="無序合成" />
  </Row>
</Column>

## 非常規儲存元件

*   <ItemLink id="appliedenergistics2:item.ItemVoidStorageCell" /> 能銷毀儲存的所有物品
<br><Recipe id="appliedenergistics2:item.ItemVoidStorageCell" />
*   <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Container" /> 僅能儲存 1 種不同類型的物品，提供 65,536 位元組的容量
<br><Recipe id="appliedenergistics2:item.ItemExtremeStorageCell.Container" />
*   <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Quantum" /> 僅能儲存 1 種不同類型的物品，提供 134,217,727 位元組的容量
<br><Recipe id="appliedenergistics2:item.ItemExtremeStorageCell.Quantum" />
*   <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Singularity" /> 僅能儲存 1 種不同類型的物品，提供 576,460,752,303,423,487 位元組的容量
<br><Recipe id="appliedenergistics2:item.ItemExtremeStorageCell.Singularity" />
*   <ItemLink id="appliedenergistics2:item.ItemExtremeStorageCell.Universe" /> 能儲存 63 種不同類型的物品，提供 576,460,752,303,423,487 位元組的容量
<br><Recipe id="appliedenergistics2:item.ItemExtremeStorageCell.Universe" />

## 便攜元件

便攜元件相當於一個可以隨身攜帶的小型<ItemLink id="appliedenergistics2:tile.BlockChest" />，類似於背包。

它們可以透過<ItemLink id="appliedenergistics2:tile.BlockCharger" />進行充電。

與標準儲存元件不同，其可儲存的類型容量僅有 27 ，同時總位元組容量只有 512 位元組。

它們僅支援以下升級卡：

*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" />
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:31" />
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:55" />
*   <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:64" /> 

<RecipesFor id="appliedenergistics2:item.ToolPortableCell" />

# 流體儲存元件

流體儲存元件是ME流體儲存元件的核心部分，其容量決定了儲存元件能夠儲存多少內容。

每提升一個等級，容量都會擴大 4 倍，並需要消耗 4 個上一等級的元件進行合成，也可透過電路組裝機直接製作。

# 流體儲存元件

常規流體儲存元件分為流體儲存元件和多流體儲存元件。

流體儲存元件最多可儲存 1 種不同類型的流體，並提供所有標準容量等級。

多流體儲存元件最多可儲存 5 種不同類型的流體，並提供所有標準容量等級。

## 非常規流體儲存元件

*   <ItemLink id="ae2fc:fluid_storage.void" /> 能銷毀儲存的所有流體
<br><Recipe id="ae2fc:fluid_storage.void" />
*   <ItemLink id="ae2fc:fluid_storage.infinity.water" /> 能無限提供至多 4,503,599,627,370,495 mB的水
<br><Recipe id="ae2fc:fluid_storage.infinity.water" />
*   <ItemLink id="ae2fc:fluid_storage.quantum" /> 僅能儲存 1 種不同類型的流體，提供 134,217,727 位元組的容量
<br><Recipe id="ae2fc:fluid_storage.quantum" />
*   <ItemLink id="ae2fc:fluid_storage.singularity" /> 僅能儲存 1 種不同類型的流體，提供 2,251,799,813,685,247 位元組的容量
<br><Recipe id="ae2fc:fluid_storage.singularity" />
*   <ItemLink id="ae2fc:fluid_storage.Universe" /> 能儲存 63 種不同類型的物品，提供 4,503,599,627,370,495 位元組的容量
<br><Recipe id="ae2fc:fluid_storage.Universe" />

## 便攜流體元件

流體儲存元件最多可儲存 5 種不同類型的流體，同時總位元組容量只有 256 位元組。

不支援任何升級卡。

<RecipesFor id="ae2fc:portable_fluid_cell" />
# 流體儲存元件

流體儲存元件是ME流體儲存元件的核心部分，其容量決定了儲存元件能夠儲存多少內容。

每提升一個等級，容量都會擴大 4 倍，並需要消耗 4 個上一等級的元件進行合成，也可透過電路組裝機直接製作。

# 源質儲存元件

源質儲存元件是ME流體儲存元件的核心部分，其容量決定了儲存元件能夠儲存多少內容。

每提升一個等級，容量都會擴大 4 倍，並需要消耗 4 個上一等級的元件進行合成，也可透過電路組裝機直接製作。

# 源質儲存元件

1k - 64k 源質儲存元件類型數量為12

256k - 16384k 源質儲存元件每提高一級，類型數量 +12

## 非常規源質儲存元件

*   <ItemLink id="thaumicenergistics:storage.essentia:9" /> 僅能儲存 1 種不同類型的源質，提供 134,217,727 位元組的容量
<br><Recipe id="thaumicenergistics:storage.essentia:9" />
*   <ItemLink id="thaumicenergistics:storage.essentia:10" /> 僅能儲存 1 種不同類型的源質，提供 2,305,843,009,213,693,951 位元組的容量
<br><Recipe id="thaumicenergistics:storage.essentia:10" />
*   <ItemLink id="thaumicenergistics:storage.essentia:4" /> 無限提供所有種類的源質，每種源質至多 4,503,599,627,370,495 單位
<br><Recipe id="thaumicenergistics:storage.essentia:4" />

# 創造元件

<Row>
  <ItemImage id="appliedenergistics2:item.ItemCreativeStorageCell" scale="2" />

  <ItemImage id="ae2fc:creative_fluid_storage" scale="2" />
</Row>

創造儲存元件**並不會提供無限儲存空間**。

相反，它們可以作為無限的物品或液體來源和銷毀點，用於存放你根據 [分區設定](cell_workbench.md) 的物品或流體。

無限提供至多 4,503,599,627,370,495 單位的物品和流體。