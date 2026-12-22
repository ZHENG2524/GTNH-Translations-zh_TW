---
item_ids:
  - gregtech:gt.blockmachines:140
quest_ids:
  - AAAAAAAAAAAAAAAAAAAAQQ==
  - AAAAAAAAAAAAAAAAAAAATA==
  - AAAAAAAAAAAAAAAAAAACuQ==
  - AAAAAAAAAAAAAAAAAAACug==
navigation:
  title: 磚高爐
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:140
  position: -501
---
# 磚高爐
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:140" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:140" showIcon="left">磚高爐（BBF）</ItemLink>是蒸汽等級的多方塊機器，用於將鐵冶煉成鋼。

合成所需耐火磚需要從玄武岩礦砂礦脈採集石膏粉、從青金石礦脈採集方解石粉等材料。

玩家通常會持續執行 4-8 臺 BBF，以滿足遊戲前期對鋼材的大量需求。

BBF 後期會被[<ItemLink id="gregtech:gt.blockmachines:1000" showIcon="left" />](./electric_blast_furnace.md)取代，但仍可保留幾臺，以便 EBF 冶煉其他材料時廉價、方便地生產鋼材。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | 蒸汽 |
| 結構尺寸（長×寬×高） | 3x3x4 |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 產生 200 gibbl/s 汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:140" />

<Row>
<RecipesFor id="gregtech:gt.blockcasings4:15" handlerId="codechicken.nei.recipe.ShapedRecipeHandler" input="dreamcraft:clayBucketConcrete" />
<RecipesFor id="gregtech:gt.blockcasings4:15" handlerId="gt.recipe.assembler" input="NotEnoughItems:neiFluidDisplay:224" />
</Row>

### 結構
BBF 由控制器方塊和圍繞中空內部的數層耐火磚組成。

沒有匯流排/倉，所有物品都要手動從控制器插入或取出。

與其他多方塊機器不同，結構未成型時不會顯示警告或錯誤資訊。判斷 BBF 是否成型的唯一方法是啟動配方：控制器會亮起，煙霧從結構頂部排出。

BBF 無法旋轉 - 煙囪必須朝上。

在遊戲中使用擴充 tooltip 和 NEI 結構預覽瞭解結構要求，並使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" />在世界中預覽/建造結構。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:140" showIcon="left" /> | 1 個，正面中央，第 2 層 |
| <ItemLink id="gregtech:gt.blockcasings4:15" showIcon="left" /> | 32 個，除控制器和第 2-4 層中空區域外的所有位置 |

### 共用牆壁
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructure src="/assets/structures/bbf_wallshare.snbt" />
</GameScene>

BBF 的每一側都可以與其他機器共用牆壁，以節省耐火磚。耐火磚合成昂貴且耗時，因此這在遊戲前期尤其有價值。

請注意，控制器不能用於共用牆壁，因此 BBF 通常採用 2xN 列式共用牆壁佈局。

右側示意圖展示了 BBF 共用牆壁範例。

## 用途

BBF 有多種將鐵冶煉成鋼的配方，主要區別在於吞吐量。每塊鋼錠使用煤或木炭冶煉需要 360 秒，使用焦煤則僅需 240 秒。壓縮燃料的燃料效率也略高，因為相同資源可一次處理 10 塊錠，而非 9 塊。

壓縮鐵不會帶來任何處理優勢。

下方彙總了相關配方。必要時可用鐵粉替代鐵錠。

<ContentTabs>
  <Tab title="燃料類型對比">
    | 燃料類型 | 數量 | 處理時間 |
    | --- | --- | --- |
    | <ItemLink id="Railcraft:fuel.coke" showIcon="left" /> | 2 | 240s |
    | <ItemLink id="miscutils:itemCactusCoke" showIcon="left" /> | 8 | 240s |
    | <ItemLink id="miscutils:itemSugarCoke" showIcon="left" /> | 8 | 240s |
    | <ItemLink id="minecraft:coal" showIcon="left" /> | 4 | 360s |
    | <ItemLink id="minecraft:coal:1" showIcon="left" /> | 4 | 360s |
  </Tab>
  <Tab title="壓縮燃料對比">
    | 燃料類型 | 數量 | 處理的鐵錠數 | 處理時間 |
    | --- | --- | --- | --- |
    | <ItemLink id="Railcraft:fuel.coke" showIcon="left" /> | 2 | 1 | 240s |
    | <ItemLink id="Railcraft:cube" showIcon="left" /> | 2(=<ItemImage id="Railcraft:fuel.coke" />18) | 10 | 2400s |
    | <ItemLink id="minecraft:coal:1" showIcon="left" /> | 4 | 1 | 360s |
    | <ItemLink id="gregtech:gt.blockgem3:4" showIcon="left" /> | 4(=<ItemImage id="minecraft:coal:1" />36) | 10 | 3600s |
  </Tab>
</ContentTabs>

BBF 還可以提高某些金屬氧化物粉（黃鐵礦、磁鐵礦、錫石等）的產量。具體而言，每 2 個粉可產出 3 個錠，相較原版熔爐或[<ItemLink id="gregtech:gt.blockmachines:31087" showIcon="left" />](./steam_hearth.md)提高 50%。問題在於，使用煤或木炭的配方需要 120 秒，使用焦煤則需要 80 秒，會延誤鋼材生產。

### 汙染
BBF 執行時會向空氣中釋放 200 gibbl/s 汙染。若不加控制，汙染會對玩家施加嚴重減益，並緩慢侵蝕周圍區塊。穿戴全套防化服可以避免減益，但直到 LV 階段前都無法阻止汙染對世界的影響。蒸汽時代有三種減輕汙染影響的方法：

- 將 BBF 放在遠離基地的地方，把汙染集中到其他區域。<ItemLink id="gregtech:gt.blockmachines:2701" showIcon="left" />可用於運輸資源。
- 將 BBF 放在地獄，把汙染集中到另一個維度。汙染不會透過地獄傳送門傳播。
- 在 .minecraft\config\GregTech\Pollution.cfg 中禁用汙染。

後期可使用汙染清除器和/或[<ItemImage id="gregtech:gt.blockmachines:12020" />大型空氣過濾機](./electric_air_filter.md)清除區塊中的汙染。更高等級的護甲（如奈米套裝）也可提供完整的防化保護。

## 參考資料

- [GTNH Wiki：磚高爐](https://wiki.gtnewhorizons.com/wiki/Bricked_Blast_Furnace)