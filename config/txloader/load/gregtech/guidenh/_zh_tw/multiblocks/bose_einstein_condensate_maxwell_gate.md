---
item_ids:
  - gregtech:gt.blockmachines:15760
quest_ids:
  - HvtY6xu3RAKjwhAZCTwK8A==
navigation:
  title: 玻色-愛因斯坦凝聚態物質麥克斯韋門
  parent: ./bose_einstein_condensate_line.md
  icon: gregtech:gt.blockmachines:15760
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質麥克斯韋門
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15760" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left" />是 UIV 等級的多方塊機器，用於在[BEC 生產線](./bose_einstein_condensate_line.md)中單向限制凝聚態物質流動，類似 ME 儲存匯流排。

麥克斯韋門可放置在 BEC 網路中的任意位置，並將網路有效分割為兩個子網路，分別連接到結構兩側的 <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" />。左側網路中的所有內容都可供右側網路存取，反之則不行。

麥克斯韋門還可以篩選特定凝聚態物質，且啟用時無論兩側網路狀態如何，都只消耗 1A UIV。

可在控制器 GUI 中手動設定過濾器，也可將目標凝聚態物質對應的原始流體裝入輸入倉。

> [!WARNING]
> 本指南中，「左側網路」指可見網路，「右側網路」指監視網路。為便於說明，統一使用這些術語。
>
> 應檢查機器朝向及翻轉狀態 - `left`和`right`是基於機器預設成型方向的稱呼 - 翻轉控制器會改變方向。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 11x17x11 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

> [!TIP]
> 可透過控制器動畫判斷麥克斯韋門朝向 - 動畫會顯示一些從輸入網路流向輸出網路的「流體」。

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:15760" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:3" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:1" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:2" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockglass1:9" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:4" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:5" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:6" handlerBlacklist="gt.recipe.researchStation" />

### 結構

麥克斯韋門沒有任意等級部件，可以旋轉或翻轉。

能源倉可替換結構任意位置的電磁隔離機械方塊。

支援多A能源倉和雷射能源倉，但無論如何都只消耗 1A UIV（33,554,432 EU/t）。能源等級無關緊要，因此可使用 4A UEV、16A UHV 等能源倉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left" /> | 1 個，正面中央，第 6 層 |
| <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 148 |
| <ItemLink id="gregtech:gt.blockcasings.bec:3" showIcon="left" /> | 92 |
| <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 75-90 |
| <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 84 |
| <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 70 |
| <ItemLink id="gregtech:gt.blockcasings.bec:4" showIcon="left" /> | 68 |
| <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 40 |
| <ItemLink id="gregtech:gt.blockcasings.bec:6" showIcon="left" /> | 24 |
| <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" /> | 2 個，左右兩側中央 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |

### 共用牆壁

麥克斯韋門的每一側都可以與其他機器共用牆壁，以節省少量方塊；兩臺機器還可以共用一個能源倉。

## 用途

麥克斯韋門（或 BEC 二極體）是[BEC 生產線](./bose_einstein_condensate_line.md)中用於控制凝聚態物質可見性（暴露關係）的可選步驟。麥克斯韋門本身不會推送、拉取或快取任何凝聚態物質。

麥克斯韋門可放置在 BEC 網路中的任意位置，並將網路有效分割為兩個子網路，分別連接到結構兩側的 <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" />。左側網路中的所有內容都可供右側網路存取，反之則不行。

若要讓[<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left">糾纏裝置</ItemLink>](./bose_einstein_condensate_entanglement_apparatus.md)透過麥克斯韋門將凝聚態物質推送至[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)，糾纏裝置**必須**位於右側網路，約束場**必須**位於左側網路，如下圖所示。物質仍按比例分配；若有多個約束場，凝聚態物質會按其場強總量的比例分配。

若要讓[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)透過麥克斯韋門從約束場拉取凝聚態物質，觀測陣列**必須**位於右側網路，約束場**必須**位於左側網路，如下圖所示。汙染物懲罰仍然生效；每種未請求的凝聚態物質都會顯著降低處理速度，如果網路中同時存在超過三種未請求物質，配方會立即失敗並銷毀。

![Valid and invalid Maxwell Gate setups - Image from Fox](/assets/images/multiblocks/bec_diode_setup.png)

麥克斯韋門預設允許所有凝聚態物質通過，但也可以篩選特定類型。可在控制器 GUI 中手動設定過濾器<FloatingImage src="gtnhintergalactic:textures/gui/overlay_button/options.png" wrap="inline" x={0} y={0} w={16} h={16} scaleX={4.0} scaleY={4.0} />，也可將目標凝聚態物質對應的原始流體裝入輸入倉。

過濾功能特別適用於被動生產凝聚態物質，可防止汙染物暴露給觀測陣列。否則必須按需請求凝聚態物質；由於糾纏裝置無法超頻，這可能需要很長時間。

### OpenComputers 整合
麥克斯韋門可透過 OpenComputers 自動化；與普通 GregTech 多方塊機器相比，它還提供一些額外功能/方法，如下所示。可透過指令碼動態更改凝聚態物質過濾器，而無需使用實際流體和輸入倉。

```lua
-- List all available methods for the Maxwell Gate
local component = require('component')
local bec_diode = component.bec_diode

for k,v in pairs(bec_diode) do print(k,v) end

-- Returns the fluid name of the current condensate filter
bec_diode.getCondensateFilter()

-- Sets the condensate filter to the given fluid name
bec_diode.setCondensateFilter('name')
```

下表列出 OpenComputers 使用的流體名稱以及對應的凝聚態物質。
| 凝聚態物質 | OC 中的名稱 |
| --- | --- |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:941" showIcon="left" /> | entangled_neutronium |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:942" showIcon="left" /> | entangled_cosmicneutronium |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:943" showIcon="left" /> | entangled_bedrockium |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:944" showIcon="left" /> | entangled_chromaticglass |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:945" showIcon="left" /> | entangled_celestialtungsten |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:946" showIcon="left" /> | entangled_infinity |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:947" showIcon="left" /> | entangled_hypogen |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:948" showIcon="left" /> | entangled_transcendentmetal |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:949" showIcon="left" /> | entangled_dimshiftedsuperfluid |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:950" showIcon="left" /> | entangled_phononmedium |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:951" showIcon="left" /> | entangled_quarkgluonplasma |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:952" showIcon="left" /> | entangled_spacetime |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:953" showIcon="left" /> | entangled_time |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:954" showIcon="left" /> | entangled_space |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:955" showIcon="left" /> | entangled_cosmicsolder |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:956" showIcon="left" /> | entangled_mhdcsm |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:957" showIcon="left" /> | entangled_magmatter |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:958" showIcon="left" /> | entangled_universium |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:959" showIcon="left" /> | entangled_eternity |


## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質麥克斯韋門](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Maxwell_Gate)