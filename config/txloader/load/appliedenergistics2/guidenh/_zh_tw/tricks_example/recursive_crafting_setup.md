---
navigation:
  parent: ../tricks_example_index.md
  title: 遞迴合成
  icon: witchery:ingredient:130
---

# 遞迴合成設施

如[自動合成](../ae2_mechanics/autocrafting.md)中所說，自動合成規劃演算法無法處理首要輸出同時是輸入的配方。例如，它無法處理複製<ItemLink id="witchery:ingredient:130" />的配方。

解決方案之一便是將<ItemLink id="appliedenergistics2:item.ItemMultiPart:280" />用作[樣板](../items_blocks/patterns.md)。

此後，便可以運用該標準發信器，啟動一個持續合成的小設施即可。本節我們主要以複製<ItemImage id="witchery:ingredient:130" /><ItemLink id="witchery:ingredient:130" />的設施為例。

<RecipeFor id="witchery:ingredient:130" />

***

<GameScene zoom="6" width="350" interactive={true}>
  <ImportStructure src="../assets/structures/recursive_recipe_setup.snbt" />
  <IsometricCamera yaw="15" pitch="30" />
  <DiamondAnnotation pos="3.5 0.5 1.5" color="#00ff00">
    至主網路
  </DiamondAnnotation>
  <BlockAnnotation pos="2 0 1">
    （1）介面：設定為儲存所需的額外材料：岩漿膏、烈焰粉和小撮地獄之星粉。
    <Row>
      <ItemImage id="minecraft:magma_cream" scale="2" />
      <ItemImage id="minecraft:blaze_powder" scale="2" />
      <ItemImage id="gregtech:gt.metaitem.01:506" scale="2" />
    </Row>
  </BlockAnnotation>
  <BlockAnnotation pos="0 0 0">
    （5）分子裝配室：裝有複製<ItemLink id="witchery:ingredient:130" />的樣板。
    <Row><RecipeFor id="witchery:ingredient:130" /></Row>
    搭建時需向其中手動放入一個原料。
  </BlockAnnotation>
  <BoxAnnotation min="1.3 1 1.3" max="1.7 1.3 1.7">
    （2）標準發信器：配置為「<ItemLink id="witchery:ingredient:130" />」，設定為「發出紅石訊號以合成物品」。
    <Row>
      <ItemImage id="witchery:ingredient:130" scale="2" />
      <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:53" scale="2" />
    </Row>
  </BoxAnnotation>
  <BoxAnnotation min="1.7 0 1" max="2 1 2">
    （3）輸入匯流排#1：過濾介面所儲存的物品。裝有紅石卡。紅石模式設定為「有紅石訊號時啟用」。
    <Row>
      <ItemImage id="minecraft:magma_cream" scale="2" />
      <ItemImage id="minecraft:blaze_powder" scale="2" />
      <ItemImage id="gregtech:gt.metaitem.01:506" scale="2" />
      <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:26" scale="2" />
    </Row>
  </BoxAnnotation>
  <BoxAnnotation min="1 0 0" max="1.3 1 1">
    （6）輸入匯流排#2：預設配置。
  </BoxAnnotation>
  <BoxAnnotation min="0 1 0" max="1 1.3 1">
    （4）儲存匯流排#1：優先順序高於另一個儲存匯流排。非常重要。
  </BoxAnnotation>
  <BoxAnnotation min="2 0 0.7" max="3 1 1">
    （7）儲存匯流排#2：過濾「<ItemLink id="witchery:ingredient:130"/>」。優先順序低於另一個儲存匯流排。
    <Row>
      <ItemImage id="witchery:ingredient:130" scale="2" />
    </Row>
  </BoxAnnotation>
</GameScene>

## 配置

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（1）設定為儲存所需的額外材料：岩漿膏、烈焰粉和小撮地獄之星粉。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:280" />（2）配置為「<ItemLink id="witchery:ingredient:130" />」，設定為「發出紅石訊號以合成物品」。
* 第一個<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />（3）設定為過濾介面所儲存的物品。裝有紅石卡。紅石模式設定為「有紅石訊號時啟用」。
* 第一個<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（4）的[優先順序](../ae2_mechanics/import_export_storage.md#儲存優先順序)需*高於*第二個儲存匯流排。
* <ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />（5）裝有複製<ItemLink id="witchery:ingredient:130" />的樣板，以及一個手動放入的<ItemLink id="witchery:ingredient:130" />。

  *樣板*
  <RecipeFor id="witchery:ingredient:130" />

* 第二個<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />（6）處於預設配置。
* 第二個<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（7）設定為過濾「<ItemLink id="witchery:ingredient:130" />」。其[優先順序](../ae2_mechanics/import_export_storage.md#儲存優先順序)*低於*第一個儲存匯流排。

## 工作原理

1. 由於其裝有<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:53" />且設定為「發出紅石訊號以合成物品」，<ItemLink id="appliedenergistics2:item.ItemMultiPart:280" />相當於一個[樣板](../items_blocks/patterns.md)。「<ItemLink id="witchery:ingredient:130" />」會出現在[終端](../items_blocks/terminals.md)中作為可[自動合成](../ae2_mechanics/autocrafting.md)物品。
2. 收到來自玩家或系統的合成請求時，標準發信器會開啟。
3. 第一個<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />被標準發信器啟用，並從<ItemLink id="appliedenergistics2:tile.BlockInterface" />中抽出材料。
4. 網路中能儲存這些材料的<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />僅有裝配室上的。
5. <ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />收到材料（其中已有1個<ItemLink id="witchery:ingredient:130" />），開始合成，產出2個<ItemLink id="witchery:ingredient:130" />。
6. 第二個<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" /> 抽出1個<ItemLink id="witchery:ingredient:130" />。
7. 第一個儲存匯流排的優先順序更高，因此<ItemLink id="witchery:ingredient:130" />會返回裝配室。
8. 第二個<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" /> 抽出1個<ItemLink id="witchery:ingredient:130" />。
9. 裝配室無法再接受<ItemLink id="witchery:ingredient:130" />，因此第二個<ItemLink id="witchery:ingredient:130" />會進入低優先順序儲存匯流排，並送入介面。
10. <ItemLink id="appliedenergistics2:tile.BlockInterface" />（未設定儲存<ItemLink id="witchery:ingredient:130" />）會將其送回網路。