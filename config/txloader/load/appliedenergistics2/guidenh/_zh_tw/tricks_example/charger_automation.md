---
navigation:
  parent: ../tricks_example_index.md
  title: 充能器自動化
  icon: appliedenergistics2:tile.BlockCharger
---

# 充能器自動化

需注意，此設施使用了<ItemLink id="appliedenergistics2:tile.BlockInterface" />，也即需與你的[自動合成](../ae2_mechanics/autocrafting.md)設施配合使用。如需獨立自動化<ItemLink id="appliedenergistics2:tile.BlockCharger" />，則應使用漏斗，箱子等。

自動化<ItemLink id="appliedenergistics2:tile.BlockCharger" />相對簡單。<ItemLink id="appliedenergistics2:tile.BlockInterface" />將材料送入充能器，再由[管道子網路](pipe_subnet.md)或其他物品管道將產物送回ME介面即可。

<GameScene>
  <ImportStructure src="../assets/structures/charger_automation.snbt" />
  <BlockAnnotation pos="1 0 0">
  （1）ME介面：預設配置，裝有相應樣板。同時提供能量。
        
  <FloatingImage src="../assets/images/charger_pattern.png" displayWidth="150" title="充能器樣板" />
  </BlockAnnotation>
  <BoxAnnotation min="0.25 1 0.25" max="0.75 1.3 0.75">
  （2）輸入匯流排：預設配置。
  </BoxAnnotation>
  <BoxAnnotation min="1.15 1 0.15" max="1.85 1.25 0.85">
  （3）儲存匯流排：預設配置。
  </BoxAnnotation>
</GameScene>

## 配置

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（1）處於預設配置並裝有相應<ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />。其也同時為<ItemLink id="appliedenergistics2:tile.BlockCharger" />提供[能量](../ae2_mechanics/energy.md)，類似[線纜](../items_blocks/cables.md)。
  
  <FloatingImage src="../assets/images/charger_pattern.png" displayWidth="150" title="充能器樣板" />

* <ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />（2）處於預設配置。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（3）處於預設配置。

## 工作原理

1. <ItemLink id="appliedenergistics2:tile.BlockInterface" />將材料送入<ItemLink id="appliedenergistics2:tile.BlockCharger" />。
2. 充能器完成充能。
3. 綠色子網路上的<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />將充能產物抽出並嘗試存入[網路儲存](../ae2_mechanics/import_export_storage.md)。
4. 綠色子網路上的儲存位置僅有<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />，其會將產物送入ME介面並返回至主網路。