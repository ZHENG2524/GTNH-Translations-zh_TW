---
navigation:
  parent: /items_blocks_index.md
  title: ME線纜
  icon: appliedenergistics2:item.ItemMultiPart:36
categories:
- network infrastructure
item_id: "appliedenergistics2:item.ItemMultiPart 0-16,20-36,40-56,60-76,520-536"
---

# 線纜

<GameScene zoom="3" showBackground={false}>
  <ImportStructure src="../assets/structures/cables.snbt" />
  <IsometricCamera yaw="135" pitch="30" />
</GameScene>

雖然相鄰的ME機器也可建立ME網路，大面積擴充ME網路的主要方式仍是線纜。

線纜異色可避免相鄰的線纜連接，使得[頻道](../ae2_mechanics/channels.md)的分佈更有效率。它們也會影響其上終端的顏色，就不會只出現紫色的終端了。福魯伊克斯色線纜可與所有顏色的線纜相連。

需要注意，**頻道和線纜顏色沒有關係**。

## 重要備註

**如果你新入門AE2，還不熟悉頻道的話，可以在各處儘量使用智慧線纜和緻密線纜。它們會顯示頻道在網路中的路徑，方便理解頻道的行為。**

## 另一則備註

**頻道不是物品/流體/能量/其他類型的管道。** 頻道沒有內部儲存空間，ME介面和機器不會向頻道「輸入」物品，頻道唯一做的事情便是將AE2[裝置](../ae2_mechanics/devices.md)連成一個網路。

## 玻璃線纜

<ItemImage id="appliedenergistics2:item.ItemMultiPart:16" scale="4" />

<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />是最簡單的線纜，能傳輸能量，最多可傳輸8個[頻道](../ae2_mechanics/channels.md)。它共有17種顏色，預設為福魯伊克斯色，且可用16種染料染成相應顏色。

在合成方格內用8個線纜包圍染料以合成染色線纜（合成用線纜的顏色不要求一致，但必須是同種線纜，如玻璃，智慧等）。也可用任意Forge相容的顏料刷給世界中的線纜染色。

可將任意染色線纜放入工作台以洗去染料。

可用福魯伊克斯水晶包裹線纜製得<ItemLink id="appliedenergistics2:item.ItemMultiPart:36" />，也可合成<ItemLink id="appliedenergistics2:item.ItemMultiPart:56" />（以更好觀察[頻道](../ae2_mechanics/channels.md)的行為。

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:16" />

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:11" />

---

## 包層線纜

<ItemImage id="appliedenergistics2:item.ItemMultiPart:36" scale="4" />

相對<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />，包層線纜並未提供任何額外遊戲功能。不過如果喜歡包層線纜的外觀的話，也可以用作實用裝飾。

包層線纜可像<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />一樣染色。四個<ItemLink id="appliedenergistics2:item.ItemMultiPart:36" />就可合成<ItemLink id="appliedenergistics2:item.ItemMultiPart:536" />。

<Recipe id="appliedenergistics2:item.ItemMultiPart:36" />

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:31" />

---

## 緻密線纜

<ItemImage id="appliedenergistics2:item.ItemMultiPart:536" scale="4" />

高容量線纜，能傳輸32個頻道，而非普通線纜的8個。但是緻密線纜不支援匯流排，必須先將緻密線纜降為小型線纜（例如<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />和<ItemLink id="appliedenergistics2:item.ItemMultiPart:56" />），才能放上匯流排和面板。

緻密線纜會對頻道的「最短路徑」特性稍加修改：頻道會先沿最短路徑抵達致密線纜，再沿經過該緻密線纜的最短路徑抵達控制器。

<Recipe id="appliedenergistics2:item.ItemMultiPart:536" />

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:531" />

---

## 智慧線纜

<Row>
<GameScene zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/fluix_smart_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
</Row>

雖然外形與<ItemLink id="appliedenergistics2:item.ItemMultiPart:36" />較為相似，但智慧線纜能在其上顯示頻道的使用情況，具有診斷功能。頻道會顯示為線纜黑色條紋上的帶色細線，便於理解網路內頻道的使用狀況。普通智慧線纜上前四個頻道與線纜同色，後四個為白色。緻密線纜的每條細線則代表4個頻道。

在帶有<ItemLink id="appliedenergistics2:tile.BlockController" />的網路中，線纜上的細線和頻道的實際線路完全一致。

處於自組織網路的智慧線纜則會顯示全網路所佔用的頻道數，而非經過自身的頻道數。

智慧線纜可像<ItemLink id="appliedenergistics2:item.ItemMultiPart:16" />一樣染色。

<Recipe id="appliedenergistics2:item.ItemMultiPart:56" />

<Recipe id="appliedenergistics2:item.ItemMultiPart:76" />

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:71" />