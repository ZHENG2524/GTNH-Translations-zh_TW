---
navigation:
  parent: ../tricks_example_index.md
  title: 處理器自動化
  icon: appliedenergistics2:item.ItemMultiMaterial:23
---

# 自動化生產處理器

自動化[處理器](../items_blocks/processors.md)有多種方式，如下是其一。

此通用設計也可用任意種類的物流管道、導管、管道或其他不同稱呼的同類事物完成，僅要求這些管道能設定過濾。

![流程圖](../assets/images/processor_flow_diagram.png)

如下則是僅使用AE2的實現細節，其中使用了[「管道」子網路](pipe_subnet.md)。

需注意，此設施使用了<ItemLink id="appliedenergistics2:tile.BlockInterface" />，也即需與你的[自動合成](../ae2_mechanics/autocrafting.md)設施配合使用。如需獨立自動化處理器，則應將ME介面換為木桶，並將材料直接放入上方的木桶中。

此設計也能在之前的AE2版本中使用，因為就算<ItemLink id="appliedenergistics2:tile.BlockInscriber" />對面敏感，管道子網路仍能對正確的面輸入或輸出。

## 樣板編碼的教訓

通常情況下，所需的[樣板](../items_blocks/patterns.md)和**JEI中所見的**，或是按下+按鈕時輸出的配方**對不上**。在本節的情況中，NEI會輸出2個樣板，其一是製造電路板，其二是最終的組裝步驟，且第一個樣板會包含一個[壓印模板](../items_blocks/presses.md)。很明顯不是我們需要的，它不符合設施的功能。我們需要的是1個樣板，輸入原材料然後輸出壓印好的處理器。而壓印模板已經在壓印器中，樣板不應當包含它。

---

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/structures/processor_automation.snbt" />

  <BoxAnnotation color="#dddddd" min="5 1 0" max="6 2 1">
  （1）ME介面：預設配置，裝有相關處理樣板。

  <Row>
    <FloatingImage src="../assets/images/logic_pattern.png" displayWidth="150" title="邏輯樣板" />
    <FloatingImage src="../assets/images/calculation_pattern.png" displayWidth="150" title="計算樣板" />
    <FloatingImage src="../assets/images/engineering_pattern.png" displayWidth="150" title="工程樣板" />
  </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4.7 2 0" max="5 3 1">
  （2）儲存匯流排#1：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="4.3 2 1">
  （3）輸出匯流排#1：過濾矽，裝有2張加速卡。
  <Row><ItemImage id="gregtech:gt.metaitem.01:17020" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="4.3 3 1">
  （4）輸出匯流排#2：過濾金錠，裝有2張加速卡。
  <Row><ItemImage id="minecraft:gold_ingot" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="4.3 4 1">
  （5）輸出匯流排#3：過濾賽特斯石英水晶，裝有2張加速卡。
  <Row><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:10" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 6 0" max="4.3 5 1">
  （6）輸出匯流排#4：過濾鑽石，裝有2張加速卡。
  <Row><ItemImage id="minecraft:diamond" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 0" max="2 2 1">
  （7）輸出匯流排#5：過濾紅石粉，裝有2張加速卡。
  <Row><ItemImage id="minecraft:redstone" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="3 2 1">
  （8）壓印器#1：預設配置。裝有矽壓印模板和4張加速卡。
  <Row><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:19" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 3 0" max="3 4 1">
  （9）壓印器#2：預設配置。裝有邏輯壓印模板和4張加速卡。
  <Row><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:15" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="3 5 1">
  （10）壓印器#3：預設配置。裝有計算壓印模板和4張加速卡。
  <Row><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:13" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="3 6 1">
  （11）壓印器#4：預設配置。裝有工程壓印模板和4張加速卡。
  <Row><ItemImage id="appliedenergistics2:item.ItemMultiMaterial:14" scale="2" /> <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 0" max="1 3 1">
  （12）壓印器#5：預設配置。裝有4張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 2 0" max="3 1 1">
  （13）輸入匯流排#1：預設配置，裝有2張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 4 0" max="3 3 1">
  （14）輸入匯流排#2：預設配置，裝有2張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 5 0" max="3 4 1">
  （15）輸入匯流排#3：預設配置，裝有2張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 6 0" max="3 5 1">
  （16）輸入匯流排#4：預設配置，裝有2張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 3 0" max="1 3.3 1">
  （17）儲存匯流排#2：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1.7 0" max="1 2 1">
  （18）儲存匯流排#3：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 0" max="0.7 3 1">
  （19）輸入匯流排#5：預設配置，裝有2張加速卡。
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="5 0.7 0" max="6 1 1">
  （20）儲存匯流排#4：預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3.3 2.7 0.3" max="3.7 3 0.7">
  石英纖維能為全部3臺壓印器供能，壓印器與線纜功能類似，能夠傳輸能量。
  </BoxAnnotation>

  <DiamondAnnotation pos="7 1.5 0.5" color="#00ff00">
  至主網路
  </DiamondAnnotation>

  <IsometricCamera yaw="185" pitch="5" />
</GameScene>

## 配置

* <ItemLink id="appliedenergistics2:tile.BlockInterface" />（1）處於預設配置，裝有相應<ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />。
  注意，此類樣板需直接從原材料加工為完整的處理器，且**不應**包含[壓印模板](../items_blocks/presses.md)。

  ![邏輯樣板](../assets/images/logic_pattern.png)
  ![計算樣板](../assets/images/calculation_pattern.png)
  ![工程樣板](../assets/images/engineering_pattern.png)

* <ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />（2、17、18、20）處於預設配置。
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:260" />（3-7）設定為過濾相應材料。均裝有2張<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" />。
<Row>
  <ItemImage id="gregtech:gt.metaitem.01:17020" scale="2" />
  <ItemImage id="minecraft:gold_ingot" scale="2" />
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:10" scale="2" />
  <ItemImage id="minecraft:diamond" scale="2" />
  <ItemImage id="minecraft:redstone" scale="2" />
</Row>
* <ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />（13-16、19）處於預設配置。均裝有2張<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" />。
* <ItemLink id="appliedenergistics2:tile.BlockInscriber" />處於預設配置。裝有相應[壓印模板](../items_blocks/presses.md)和4張加速卡。
<Row>
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:19" scale="2" />
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:15" scale="2" />
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:13" scale="2" />
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:14" scale="2" />
</Row>

## 工作原理

1. <ItemLink id="appliedenergistics2:tile.BlockInterface" />將材料存入木桶。
2. 第一個[管道子網路](pipe_subnet.md)（橙色）從木桶中抽取矽、紅石粉，以及相應壓印器的材料（金錠、賽特斯石英水晶、鑽石）並存入相應<ItemLink id="appliedenergistics2:tile.BlockInscriber" />。
3. 前四個<ItemLink id="appliedenergistics2:tile.BlockInscriber" />製造<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:20" />、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:22" />、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:23" />、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:24" />。
4. 第二個和第三個[管道子網路](pipe_subnet.md)（綠色）將電路板和矽板從前四個<ItemLink id="appliedenergistics2:tile.BlockInscriber" />中取出並放入第五個也是最終工序<ItemLink id="appliedenergistics2:tile.BlockInscriber" />。
5. 第五個<ItemLink id="appliedenergistics2:tile.BlockInscriber" />組裝[處理器](../items_blocks/processors.md)。
6. 第四個[管道子網路](pipe_subnet.md)（紫色）將處理器送入ME介面，並返回至主網路。