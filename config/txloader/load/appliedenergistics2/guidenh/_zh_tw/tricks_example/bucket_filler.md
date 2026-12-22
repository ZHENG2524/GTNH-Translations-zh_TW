---
navigation:
  parent: ../tricks_example_index.md
  title: 裝桶器
  icon: minecraft:water_bucket
---

# 鐵桶填充器

參閱[鐵桶清空器](bucket_emptier.md)。

需注意，此設施使用了<ItemLink id="appliedenergistics2:tile.BlockInterface" />，也即需與你的[自動合成](../ae2_mechanics/autocrafting.md)設施配合使用。

生活總有不順心時，有些時候你需要桶裝的流體而非流體本身。有些時候會有一種機器幫你完成這些任務，比如熱力膨脹（Thermal Expansion）裡的流體轉置機；但這種模組並不一定一直都有。好在原版也有一種稍微不那麼方便的處理方式，那就是<ItemLink id="minecraft:dispenser" />。

**需注意，這一設施通常並非必要，[樣板編碼終端](../items_blocks/terminals.md#樣板編碼終端)中的流體替換選項允許你在合成配方中使用流體本身，而非桶裝流體。**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/structures/bucket_filler.snbt" />

  <BoxAnnotation color="#dddddd" min="2 1 3" max="3 2 4">
  （1）ME介面：設定為「有紅石訊號時」鎖定合成，裝有相應處理樣板。

  <Row>
    <FloatingImage src="../assets/images/water_fill_pattern.png" displayWidth="150" />
    <FloatingImage src="../assets/images/lava_fill_pattern.png" displayWidth="150" />
  </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.8 1.1 3.1" max="2 1.9 3.9">
  （2）介面：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.1 1.1 3" max="1.9 1.9 3.2">
  （3）儲存匯流排#1：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0.05 1.05 3" max="0.95 1.95 3.2">
  （4）成型面板：透過反相卡設定為排除鐵桶。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.2 2 2.2" max="1.8 2.2 2.8">
  （5）輸入匯流排：透過反相卡設定為排除鐵桶。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.1 2 3.1" max="2.9 2.2 3.9">
  （6）儲存匯流排#2：預設配置。
  </BoxAnnotation>

  <DiamondAnnotation pos="5 1.5 3.5" color="#00ff00">
  至主網路
  </DiamondAnnotation>

  <IsometricCamera yaw="225" pitch="45" />
</GameScene>

## 配置

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（1）設定為「有紅石訊號時」鎖定合成，裝有相應<ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />。

    ![充能器樣板](../assets/images/water_fill_pattern.png)
    ![充能器樣板](../assets/images/lava_fill_pattern.png)

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（2）處於預設配置。
* 第一個<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（3）處於預設配置。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:320" />（4）透過反相卡設定為排除鐵桶。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" /></Row>
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />（5）透過反相卡設定為排除鐵桶。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" /></Row>
* 第二個<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（6）處於預設配置。

## 工作原理

1. <ItemLink id="appliedenergistics2:tile.BlockInterface" />將材料送入介面。
   （作為最佳化，實際上其會直接向儲存匯流排輸出，這些儲存匯流排類似於供應器自身的輸出面。物品並不會真正進入介面。）
2. 經過[管道子網路](pipe_subnet.md#向多處提供材料)中所述的設施，鐵桶會抵達<ItemLink id="minecraft:dispenser" />，流體則使用<ItemLink id="appliedenergistics2:item.ItemMultiPart:320" />放置。
3. <ItemLink id="minecraft:comparator" />檢測發射器中的鐵桶，並由此同時啟用發射器和鎖定ME介面。
4. 發射器用鐵桶裝起流體，此時發射器內為裝有流體的桶。
5. <ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />將發射器中的空桶抽出，透過<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />存入ME介面，並返回至主網路。
6. 比較器發現發射器已空，從而解鎖供應器。