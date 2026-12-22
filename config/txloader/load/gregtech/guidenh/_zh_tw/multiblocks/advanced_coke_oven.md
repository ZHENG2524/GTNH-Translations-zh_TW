---
item_ids:
  - Railcraft:machine.alpha:12
quest_ids:
  - AAAAAAAAAAAAAAAAAAAMHw==
navigation:
  title: 高階焦爐
  parent: ./multiblocks_index.md
  icon: Railcraft:machine.alpha:12
  position: -2001
---

# 高階焦爐

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="Railcraft:machine.alpha:12" />
</GameScene>

<ItemImage id="Railcraft:machine.alpha:12" />高階焦爐（ACO）是 MV 等級的多方塊機器，可將原木燒製成木炭。

ACO 是基礎[<ItemLink id="gregtech:gt.blockmachines:236" showIcon="left" />](./coke_oven.md)的直接升級版，速度快 90 倍，但需要可燃燃料（例如它生產的木炭本身），並且不會產出雜酚油。因此，ACO 的最高產量為每秒 1 個木炭，淨產量則為每 16 秒 15 個木炭。

ACO 不消耗電力，初期速度快於[<ItemLink id="gregtech:gt.blockmachines:15546" showIcon="left" />](./pyrolyse_oven.md)，但隨著更好的加熱爐線圈和能源倉解鎖，這種情況很快就會改變。

到 EV 階段，[<ItemLink id="gregtech:gt.blockmachines:15543" showIcon="left" />](./industrial_coke_oven.md)會取代 ACO。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | MV |
| 結構尺寸（長×寬×高） | 3x3x4 |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 產生 80 gibbl/s 汙染 |

## 合成與建造

### 合成

<RecipesFor id="dreamcraft:AdvancedCokeOvenBrick" handlerId="gt.recipe.blastfurnace" />

<RecipesFor id="Railcraft:machine.alpha:12" />

### 結構

ACO 僅由一種方塊構成，沒有控制器，也沒有任何匯流排/倉。<ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" />無法預覽/建造其結構，但手動搭建十分簡單。

ACO 完全無法旋轉。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="Railcraft:machine.alpha:12" showIcon="left" /> | 34 個，3x3x4，中間挖空 1x1x2 |

### 共用牆壁

作為 Railcraft 多方塊機器，**ACO 的結構任何部分都<Color id="red">不能共用牆壁</Color>**，且必須與其他 ACO 至少間隔一個方塊才能成型。

## 用途

<GameScene wrap="square" align="right" width="300" height="300">
  <ImportStructure src="/assets/structures/aco_loop.snbt" />
</GameScene>

ACO 可將原木製成木炭，每秒產出 1 個。速度是基礎[<ItemLink id="gregtech:gt.blockmachines:236" showIcon="left" />](./coke_oven.md)的 90 倍，但需要可燃燃料（例如它生產的木炭本身），並且不產出雜酚油。木炭燃燒時間為 1600 tick，可為 ACO 提供 16 秒燃料，因此總產量僅損失 1/16。ACO 還可將煤製成焦煤、將糖炭製成糖焦炭、將仙人掌炭製成仙人掌焦炭（各需 1 秒）。

可從結構任意一側的任意方塊輸入物品，也可從任意一側的任意方塊提取產物。ACO 不會自動從相鄰容器拉取物品，但會自動推送物品。

側邊示意圖展示了使用Ender IO管道實現自動供料循環的範例。

### 木炭產速對比

遊戲前期也可以使用[<ItemLink id="gregtech:gt.blockmachines:15546" showIcon="left" />](./pyrolyse_oven.md)將原木製成木炭；它可以超頻、透過氮氣加速，且效能會隨加熱爐線圈等級提升。

為幫助玩家在 ACO 和熱解爐之間做出選擇，下表對比了不同配方、加熱爐線圈和超頻條件下兩者平均每秒的木炭產量。綠色單元格表示熱解爐速度快於 ACO，紅色單元格表示熱解爐速度較慢。請注意，ACO 不消耗 EU，但也不會產出流體副產物；根據當前情況，這也可能影響選擇。

| 超頻 | 熱解爐（普通） ||| 熱解爐（使用氮氣） ||| ACO |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ^^ | 白銅 | 坎塔爾 | 鎳鉻合金 | 白銅 | 坎塔爾 | 鎳鉻合金 | ^^ |
| 0(MV) | <Color id="red">0.313/s</Color> | <Color id="red">0.625/s</Color> | <Color id="green">0.939/s</Color> | <Color id="red">0.625/s</Color> | <Color id="green">1.250/s</Color> | <Color id="green">1.887/s</Color> | 0.938/s |
| 1(HV) | <Color id="red">0.625/s</Color> | <Color id="green">1.250/s</Color> | <Color id="green">1.887/s</Color> | <Color id="green">1.250/s</Color> | <Color id="green">2.500/s</Color> | <Color id="green">3.774/s</Color> | ^^ |
| 2(EV) | <Color id="green">1.250/s</Color> | <Color id="green">2.500/s</Color> | <Color id="green">3.774/s</Color> | <Color id="green">2.500/s</Color> | <Color id="green">5.000/s</Color> | <Color id="green">7.692/s</Color> | ^^ |

## 參考資料

- [GTNH Wiki：高階焦爐](https://wiki.gtnewhorizons.com/wiki/Advanced_Coke_Oven)