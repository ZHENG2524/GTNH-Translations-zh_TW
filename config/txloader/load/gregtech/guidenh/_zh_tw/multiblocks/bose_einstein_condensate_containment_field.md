---
item_ids:
  - gregtech:gt.blockmachines:15755
quest_ids:
  - 0U_ex_O9TKWF-ShWD_4UuQ==
navigation:
  title: 玻色-愛因斯坦凝聚態物質約束場
  parent: ./bose_einstein_condensate_line.md
  icon: gregtech:gt.blockmachines:15755
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質約束場
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15755" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left" />是 UIV 等級的多方塊機器，用於在[BEC 生產線](./bose_einstein_condensate_line.md)中儲存糾纏凝聚態物質，類似流體儲罐。

糾纏凝聚態物質由[<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left">玻色-愛因斯坦凝聚態物質糾纏裝置</ItemLink>](./bose_einstein_condensate_entanglement_apparatus.md)生成，並透過玻色-愛因斯坦凝聚態倉（BEC 倉）輸送至約束場。

儲存的凝聚態物質會提供給當前網路中的所有[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)，僅當玻色-愛因斯坦凝聚態物質傳送節點（IO 節點）為配方發出請求時，才會離開約束場。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 45x45x17 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:15755" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockglass1:9" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:4" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:6" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:2" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:1" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:5" handlerBlacklist="gt.recipe.researchStation" />

### 結構

約束場沒有任意等級部件。

支援多A能源倉和雷射能源倉，可大幅提高機器容量。

約束場可以旋轉或翻轉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

約束場獨有<ItemLink id="gregtech:gt.blockmachines:15761" showIcon="left" />：當 GUI 中設定的條件成立時，它會發出紅石訊號。可設定過濾器指定特定類型的糾纏凝聚態物質、比較運算子和閾值。例如，糾纏無限凝聚態物質大於或等於 100,000L 時發出紅石訊號。過濾器留空則會彙總所有已儲存的凝聚態物質。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left" /> | 1 個，正面中央，第 3 層 |
| <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 1236 |
| <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 1045 |
| <ItemLink id="gregtech:gt.blockcasings.bec:4" showIcon="left" /> | 896 |
| <ItemLink id="gregtech:gt.blockcasings.bec:6" showIcon="left" /> | 568 |
| <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 508 |
| <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 439-442 |
| <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 324-343 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" /> | 1-4 個，替換第 9 層四側各自的 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15761" showIcon="left" /> | 0 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |

### 共用牆壁

約束場的每一側都可以與其他機器共用牆壁，以節省大量方塊；不過，單臺約束場即可透過 GUI 將容量近乎無限地提高，因此通常不會建造多臺。

## 用途

約束場是[BEC 生產線](./bose_einstein_condensate_line.md)的第二步，用於儲存糾纏凝聚態物質，直到[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)為配方發出請求。凝聚態物質透過結構側面的玻色-愛因斯坦凝聚態倉進出約束場，並提供給當前網路中的所有[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)。可以選擇使用[<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left">玻色-愛因斯坦凝聚態物質麥克斯韋門</ItemLink>](./bose_einstein_condensate_maxwell_gate.md)過濾並限制凝聚態物質流向，類似二極體和流體過濾器。

在控制器 GUI 中點選「編輯參數」按鈕<FloatingImage src="gtnhintergalactic:textures/gui/overlay_button/options.png" wrap="inline" x={0} y={0} w={16} h={16} scaleX={4.0} scaleY={4.0} />（或透過 OpenComputers），即可手動設定約束場的場強；該數值決定機器的最大容量和被動耗電量。場強每增加 1 單位，最大容量增加 1L，代價為 1 EU/t。無法根據凝聚態物質類型過濾或劃分儲存空間。

最大容量只是軟上限，超過容量的凝聚態物質仍可進入約束場，但每秒會有 11% 的所有凝聚態物質被銷毀，直到容量降回上限以下。該懲罰平均作用於所有已儲存凝聚態物質，不會優先處理任何一種。將場強設得足夠高，或在凝聚態物質過多時使用未過濾的<ItemLink id="gregtech:gt.blockmachines:15761" showIcon="left" />配合機器控制覆蓋板禁用[<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left">糾纏裝置</ItemLink>](./bose_einstein_condensate_entanglement_apparatus.md)，即可避免此懲罰。

> [!CAUTION]
>如果約束場發生電力故障或被手動禁用，其所有內容都會被 銷毀。使用期間應始終保持執行，除非絕對有必要停機。

如果同一網路上有多個約束場，注入網路的凝聚態物質會按各自場強總量的比例分配。例如，一個約束場場強為 150,000，另一個為 50,000，則前者接收 75% 的凝聚態物質，後者接收 25%。

### OpenComputers 整合

約束場可透過 OpenComputers 自動化；與普通 GregTech 多方塊機器相比，它還提供一些額外功能/方法，如下所示。這些功能可根據當前凝聚態物質儲量動態調整約束場場強，作為防止凝聚態物質被銷毀的額外保護。

```lua
-- List all available methods for the Containment Field
local component = require('component')
local bec_storage = component.bec_storage

for k,v in pairs(bec_storage) do print(k,v) end

-- Returns all stored condensate as a table mapping fluid names to amounts
bec_storage.getStoredCondensate()

-- Returns the field strength of the Containment Field as a number
bec_storage.getFieldStrength()

-- Sets the field strength of the Containment Field from a number
bec_storage.setFieldStrength(strength)
```
```lua
---@meta

-- Stub for the OpenComputers `bec_storage` component.

---@class BecStorageComponentProxy: ComponentProxy
BecStorageComponentProxy = {}

---Get all condensates stored in **current** Containment Field.
---@return table[string, number] table of condensates stored.
function BecStorageComponentProxy.getStoredCondensate() end

---Get the current field strength of the Containment Field connected.
---@return number current field strength.
function BecStorageComponentProxy.getFieldStrength() end
  
---Config the field strength of the Containment Field. number below 0 will be interpreted as 1.
---@param  strength number
function BecStorageComponentProxy.setFieldStrength(strength) end
```

## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質約束場](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Containment_Field)