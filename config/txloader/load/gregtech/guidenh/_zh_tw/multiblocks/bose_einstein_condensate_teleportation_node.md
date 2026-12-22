---
item_ids:
  - gregtech:gt.blockmachines:15757
quest_ids:
  - 52NvoXdXSuCp2hCvV_otBA==
navigation:
  title: 玻色-愛因斯坦凝聚態物質傳送節點
  parent: ./bose_einstein_condensate_line.md
  icon: gregtech:gt.blockmachines:15757
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質傳送節點

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15757" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">玻色-愛因斯坦凝聚態物質傳送節點（IO 節點）</ItemLink>是 UIV 等級的多方塊機器，用於在[BEC 生產線](./bose_einstein_condensate_line.md)中輸入和提取物品，類似輸入/輸出匯流排。但實際上物品不會離開 IO 節點，配方也在本地處理，而非在[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)中處理；嚴格來說，IO 節點才是組裝機，觀測陣列則是負責電力、凝聚態物質和奈米蜂群的大型路由器。

每臺觀測陣列最多可透過視線連接倉連接 16 個 IO 節點，但不建議同時執行不同配方，因為可能產生懲罰，甚至銷毀產物。

可選：使用 <ItemLink id="gregtech:gt.blockmachines:15758" showIcon="left" />讀取當前所需奈米蜂群的等級，或使用 <ItemLink id="gregtech:gt.blockmachines:15759" showIcon="left" />暫停機器。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 13x7x23 |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

> [!NOTE]
> IO 節點與觀測陣列配合工作，因此大部分機制說明都寫在觀測陣列指南中。
> 
> 本指南僅介紹 IO 節點的結構、建造、自動化用倉以及 OpenComputers 整合。
>
> 有關整體機制和詳細配方，請參閱[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)和[BEC 生產線](./bose_einstein_condensate_line.md)指南。

## 合成與建造
### 合成

<RecipesFor id="gregtech:gt.blockmachines:15757" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:3" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockglass1:9" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:1" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:2" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:5" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:4" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:6" handlerBlacklist="gt.recipe.researchStation" />

### 結構

IO 節點沒有任意等級部件，可以旋轉或翻轉。

<ItemLink id="gregtech:gt.blockmachines:15481" showIcon="left" />必須正對[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)上的一個倉才能建立連接；中間無需佈線，必要時兩者距離最多可達 128 格。確保中間沒有不透明方塊即可。

IO 節點沒有維護倉，甚至沒有能源倉，因為所有電力都由觀測陣列提供。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left" /> | 1 個，正面中央，第 12 層 |
| <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 94 |
| <ItemLink id="gregtech:gt.blockcasings.bec:3" showIcon="left" /> | 88 |
| <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 56 |
| <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 18-48 |
| <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 44 |
| <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 44 |
| <ItemLink id="gregtech:gt.blockcasings.bec:4" showIcon="left" /> | 32 |
| <ItemLink id="gregtech:gt.blockcasings.bec:6" showIcon="left" /> | 20 |
| <ItemLink id="gregtech:gt.blockmachines:15481" showIcon="left" /> | 1 個，背面中央機械方塊 |
| <ItemLink id="gregtech:gt.blockmachines:15758" showIcon="left" /> | 0 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15759" showIcon="left" /> | 0 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |

### 共用牆壁

玻色-愛因斯坦凝聚態物質傳送節點可以共用牆壁，但通常無用，因為多個 IO 節點的位置通常會被[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)及其倉位隔開。

## 用途

IO 節點有 2 種可輔助自動化的專用倉：<ItemLink id="gregtech:gt.blockmachines:15758" showIcon="left" />和<ItemLink id="gregtech:gt.blockmachines:15759" showIcon="left" />。

<!-- This contents are from BEC line guide - should update both if there are any changes -->
- <ItemLink id="gregtech:gt.blockmachines:15758" showIcon="left" />：當 GUI 中設定的條件成立時發出紅石訊號。可設定比較運算子和閾值，判斷當前請求奈米蜂群的等級。
- <ItemLink id="gregtech:gt.blockmachines:15759" showIcon="left" />：接收到紅石訊號後，可立即暫停機器，或在切換至新的輸入步驟/奈米蜂群時暫停。暫停機器會停止所有配方進度並阻止凝聚態物質輸入，但 IO 節點仍會讀取觀測陣列中的奈米蜂群、繼續更新奈米蜂群等級探測倉，並持續消耗電力。

### OpenComputers 整合
IO 節點可透過 OpenComputers 自動化；與普通 GregTech 多方塊機器相比，它還提供一些額外功能/方法，如下所示。可用於動態調整速度除數，並獲取奈米蜂群、凝聚態物質和當前配方的資訊。
```lua
-- List all available methods for the IO Node
local component = require('component')
local bec_io_node = component.bec_io_node

for k,v in pairs(bec_io_node) do print(k,v) end

-- Returns the requested nanite tier as a table {name, tier}
bec_io_node.getRequiredTier()

-- Returns the provided nanite tier as a table {name, tier}
bec_io_node.getProvidedTier()

-- Returns the provided nanite amount as a number
bec_io_node.getAvailableNanites()

-- Returns the current types and amounts of condensate required as a table
bec_io_node.getRequiredCondensate()

-- Returns the current types and amounts of condensate consumed as a table
bec_io_node.getConsumedCondensate()

-- Returns all recipe steps as a table. Each step has a nanite (table), start tick (number), end tick (number), and index (number)
bec_io_node.getRecipeSteps()

-- Returns the amount of slowdowns currently applied as a number
bec_io_node.getSlowdowns()

-- Returns the speed divisor of the IO Node as a number
bec_io_node.getManualSlowdown()

-- Sets the speed divisor of the IO Node from a number
bec_io_node.setSpeedDivisor(divisor)
```

## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質傳送節點](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Teleportation_Node)