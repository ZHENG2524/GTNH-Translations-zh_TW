---
navigation:
  parent: ../tricks_example_index.md
  title: 投水自動化
  icon: appliedenergistics2:item.ItemMultiMaterial:7
---

# 自動化投水配方

需注意，此設施使用了<ItemLink id="appliedenergistics2:tile.BlockInterface" />，也即需與你的[自動合成](../ae2_mechanics/autocrafting.md)設施配合使用。

某些配方可能要求將物品投入水中（不過同種設施也可用於處理其他物品投入某處的要求）。可用<ItemLink id="appliedenergistics2:item.ItemMultiPart:320" />、<ItemLink id="appliedenergistics2:item.ItemMultiPart:300" />，以及輔助基礎設施（也即2個經調整的[管道子網路](pipe_subnet.md)）自動化這類配方。

此設施可與[充能器自動化](charger_automation.md)配合使用以生產<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:1" />。

<GameScene offsetX="-85" offsetY="-70">
  <ImportStructure src="../assets/structures/throw_in_water.snbt" />
  <IsometricCamera yaw="180" pitch="0" />
  <BlockAnnotation pos="1 0 0">
  （1）ME介面：預設配置，裝有相應處理樣板。
  <Row>
    <FloatingImage src="../assets/images/fluix_pattern.png" displayWidth="150" title="福魯伊克斯樣板" />
  </Row>
  </BlockAnnotation>
  <BoxAnnotation min="0.7 0 0" max="1 1 1">
    （2）介面：預設配置。
  </BoxAnnotation>
  <BoxAnnotation min="0 0.7 0" max="1 1 1">
  （3）成型面板：設定為以物品形式掉落。
  </BoxAnnotation>
  <BoxAnnotation min="0.027999878 2 -0.0032958984" max="1 2.3 1">
  （4）破壞面板：無可用GUI。
  </BoxAnnotation>
  <BoxAnnotation min="1 1 0" max="2 1.3 1">
  （5）儲存匯流排：過濾樣板輸出。
  </BoxAnnotation>
  <DiamondAnnotation pos="2.5 0.5 0.5">
  至主網路或充能器自動化設施
  </DiamondAnnotation>
</GameScene>

## 配置與樣板

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（1）處於預設配置，裝有相關<ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />。
  * 對於<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:7" />，NEI的預設配方就可以了：

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:7" handlerId="NEIWorldCrafting"  />

  * 對於<ItemLink id="etfuturum:budding_amethyst" />，直接用<ItemLink id="etfuturum:amethyst_block" />製造更佳，否則輸入輸出的物品可能重疊，不利於配置過濾：

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（2）處於預設配置。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:320" />（3）設定為以物品形式掉落。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:300" />（4）沒有GUI且無法配置。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（5）設定為過濾樣板產物。

## 工作原理

1.  <ItemLink id="appliedenergistics2:tile.BlockInterface" />將材料送入相鄰的<ItemLink id="appliedenergistics2:tile.BlockInterface" />（位於綠色子網路）。
2.  介面（預設設定為不儲存任何物品）嘗試將其中事物送入[網路儲存](../ae2_mechanics/import_export_storage.md)。
3.  綠色子網路上的儲存位置僅有<ItemLink id="appliedenergistics2:item.ItemMultiPart:320" />，其會將接收到的物品投入水中。
4.  橙色子網路上的<ItemLink id="appliedenergistics2:item.ItemMultiPart:300" />會嘗試撿起剛投入的物品，但由於ME介面上的<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（也即橙色子網路唯一的儲存位置）設定為過濾合成產物，該面板不會撿起配方材料。
5.  物品在世界中發生變化。
6.  由於儲存匯流排可以儲存產物，破壞面板此時能撿起其前方的物品。
7.  儲存匯流排將產物存入ME介面，並返回至主網路。