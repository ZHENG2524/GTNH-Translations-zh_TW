---
item_ids:
  - gregtech:gt.blockmachines:3017
quest_ids:
  - RLJR8nFySzSaZLeCRsabDg==
navigation:
  title: 束流分流器
  parent: ./large_hadron_collider.md
  icon: gregtech:gt.blockmachines:3017
  position: -8001
---
# 束流分流器
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3017" />
</GameScene>
<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />是 UV 等級的多方塊機器，用於過濾和/或分割粒子束。

束流分流器僅支援一個束流輸入倉和四個過濾式束流輸出倉，但執行無需電力或維護。

束流分流器完全可選，但可輔助[束流線](./beam_line.md)和/或[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)。在[<ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" />](./beam_crafter.md)處理配方前，也可以使用[<ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" />](./beam_mirror.md)和[<ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" />](./beam_stabilizer.md)。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UV |
| 結構尺寸（長×寬×高） | 9x9x3 |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:3017" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings3:10" />

<RecipesFor id="gtnhlanth:casing.shielded_accelerator" handlerBlacklist="bq_quest" />

### 結構
束流分流器沒有任意等級部件。玻璃可使用任意等級，不會影響機器執行。

束流分流器可以旋轉或翻轉。

束流分流器僅支援 <ItemLink id="gregtech:gt.blockmachines:3014" showIcon="left" />。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" /> | 1 個，正面底部中央 |
| <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> | 42 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 27 個，機器兩端的邊緣和角落 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 9 個 |
| <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" /> | 1 個，控制器上方 |
| <ItemLink id="gregtech:gt.blockmachines:3014" showIcon="left" /> | 4 個，控制器對側，每個間隔 1 格 |

### 共用牆壁

束流分流器的每一側都可以與其他機器共用牆壁，以節省機械方塊和玻璃。但由於位置限制，束流輸入倉和過濾式束流輸出倉無法共用。

## 用途

<GameScene interactive={true} wrap="square" align="right" width="300" height="300">
  <ImportStructure src="/assets/structures/beam_splitter_example_ponder.snbt" />
  <ImportPonder src="/assets/ponders/multiblocks/beam_splitter/beam_splitter_example_ponder.json" />
</GameScene>

束流分流器會將輸入粒子束過濾和/或分為 1-4 束，除非手動禁用，否則不會停機。粒子束透過機器時不會受到懲罰，也不會損失能量/聚焦度。只有速率會在所有有效輸出端之間平均分配。小數速率始終向下取整。

右側示意圖展示了束流分流器的執行範例。

束流分流器與[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)完美互補，因為後者會從相同束流輸出倉產生多種不同粒子，將它們全部送往同一個[<ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" />](./beam_crafter.md)會造成浪費。

粒子束無法合併，因此配方需要分配給多臺機器，粒子也應相應分流。

## 參考資料
- [GTNH Wiki：束流分流器](https://wiki.gtnewhorizons.com/wiki/Beam_Splitter)