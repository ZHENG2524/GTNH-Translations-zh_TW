---
item_ids:
  - gregtech:gt.blockmachines:15756
quest_ids:
  - KV1vw68JTb-KiHQzBEPzBw==
navigation:
  title: 玻色-愛因斯坦凝聚態物質觀測陣列
  parent: ./bose_einstein_condensate_line.md
  icon: gregtech:gt.blockmachines:15756
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質觀測陣列

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15756" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left" />是 UIV 等級的多方塊機器，用於向[BEC 生產線](./bose_einstein_condensate_line.md)中所有已連接的[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">玻色-愛因斯坦凝聚態物質傳送節點（IO 節點）</ItemLink>](./bose_einstein_condensate_teleportation_node.md)供應電力、凝聚態物質和奈米蜂群。

觀測陣列其實只是大型路由器，而非組裝機，因為它不處理配方，也不儲存凝聚態物質。它只會在本地儲存奈米蜂群，供傳送節點讀取，並根據請求將凝聚態物質從[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)傳輸至傳送節點。

每臺觀測陣列最多可透過視線連接倉連接 16 個傳送節點，但不建議同時執行不同配方，因為可能產生懲罰，甚至銷毀產物。傳送節點沒有自己的能源倉，因此其耗電量會彙總並由觀測陣列承擔；觀測陣列支援多A能源倉和雷射能源倉，可實現高吞吐量。

BEC 配方在 NEI 中顯示為[<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />](./assembly_line.md)配方，但無需遵循嚴格的物品或凝聚態物質順序。配方會分為若干等長步驟，數量等同於固體原料數量。步驟並非完全停止點，但每一步都會請求特定等級或更高等級的奈米蜂群才能執行；超過請求等級會大幅降低傳送節點處理速度。奈米蜂群不會被實際消耗，但必須及時更換，使觀測陣列中的奈米蜂群始終與請求等級完全匹配。每種配方的奈米蜂群順序固定，但不同配方各不相同，因此自動化必須非常精準且靈活。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 61x31x31 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成

<RecipesFor id="gregtech:gt.blockmachines:15756" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:2" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:1" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:3" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:4" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockglass1:9" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:5" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:6" handlerBlacklist="gt.recipe.researchStation" />

### 結構

觀測陣列沒有任意等級部件，可以旋轉或翻轉。

每個 <ItemLink id="gregtech:gt.blockmachines:15481" showIcon="left" />都必須正對[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)上的一個倉才能建立連接；中間無需佈線，必要時兩者距離最多可達 128 格。

支援多A能源倉和雷射能源倉，以實現高吞吐量。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

<ItemLink id="gregtech:gt.blockmachines:9415" showIcon="left" />本質上是專供奈米蜂群使用的輸入匯流排，一次最多可容納 2,147,483,647 個奈米蜂群。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left" /> | 1 個，正面中央，第 16 層 |
| <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 1700 |
| <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 1515 |
| <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 1444-1458 |
| <ItemLink id="gregtech:gt.blockcasings.bec:3" showIcon="left" /> | 838 |
| <ItemLink id="gregtech:gt.blockcasings.bec:4" showIcon="left" /> | 790 |
| <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 664 |
| <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 560 |
| <ItemLink id="gregtech:gt.blockcasings.bec:6" showIcon="left" /> | 464 |
| <ItemLink id="gregtech:gt.blockmachines:9415" showIcon="left" /> | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15481" showIcon="left" /> | 1 個以上，可替換每個環邊緣中央的 <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" /> | 1-2 個，可替換機器左端或右端中央部分的 <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |

### 共用牆壁

共用牆壁可節省少量機械方塊，但會損失 4 個[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)連接位（兩臺觀測陣列總計損失 8 個），且凝聚態倉無法共用。

## 用途

觀測陣列作為路由器，向已連接的[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)供應電力、凝聚態物質和奈米蜂群。觀測陣列最多可連接 16 個傳送節點。雖然它被列為組裝機，但應將觀測陣列視作大型路由器，而傳送節點才是組裝機，因為後者才實際處理配方。

> [!NOTE]
> 有關 BEC 生產線的整體執行方式以及觀測陣列在其中的作用，請檢視[BEC 生產線](./bose_einstein_condensate_line.md)。本指南僅介紹觀測陣列的專屬資訊。

### 凝聚態物質

與[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)不同，觀測陣列本身不儲存任何凝聚態物質，只會根據請求將其從約束場傳輸至傳送節點。

當前配方未請求的網路中任何凝聚態物質都會被視為汙染物或減速因素。每種汙染物都會顯著降低傳送節點的處理速度；若網路中同時存在超過三種汙染物，配方會立即失敗並 銷毀。送入傳送節點的凝聚態物質不再計入網路，因此不會影響同一觀測陣列上處理其他配方的傳送節點。不過，仍建議一次只處理一個配方，以完全避免這些懲罰。

### 奈米蜂群

<LineChart 
  wrap="square" align="right"
  categories="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20"
  xAxisLabel="Nanite Count"
>
  <Series name="Δ=0, no unmatched contaminants" data="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20" />
  <Series name="Δ=3, no unmatched contaminants" data="0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,2,2,2,2,2" />
  <Series name="Δ=0, 2 unmatched contaminants" data="0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6" />
  <Series name="Δ=3, 2 unmatched contaminants" data="0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0" />
</LineChart>

配方按順序分成等長步驟，步驟數等同於固體原料數量。例如，<ItemLink id="gregtech:gt.metaitem.03:32310" />有五種固體原料，因此會分為五步處理，每步時長為總時長的 1/5。

步驟並非完全停止點，但每一步都會請求特定等級或更高等級的奈米蜂群才能執行；超過請求等級會大幅降低傳送節點處理速度，具體公式和圖表如下所示。

<Latex formula="\Delta = \text{Nanite Tier Provided} - \text{Nanite Tier Requested}" scale="0.8" />
<Latex formula="d = \text{Max}(1 + \text{Unrequested Contaminant}, \text{Speed Divisor})" scale="0.8" />
<Latex formula="+\text{Progress Ticks/t} = \Biggl\lfloor \frac{\text{Min}(30720, \text{ Nanites Available})}{\text{Active Parallels} \times 2^\Delta \times d } \Biggl\rfloor" scale="0.8" />

如果一次可提供足夠的奈米蜂群，則可以跳過步驟，甚至在一個 tick 內完成整個配方，但奈米蜂群數量上限為 30,720 個。

下表列出各奈米蜂群的等級。
| 等級 | 奈米蜂群 |
| --- | --- |
| 1 | <ItemLink id="gregtech:gt.metaitem.03:4010" showIcon="left" >碳</ItemLink>/<ItemLink id="gregtech:gt.metaitem.03:4811" showIcon="left" >螢光石</ItemLink> |
| 2 | <ItemLink id="gregtech:gt.metaitem.03:4054" showIcon="left" >銀</ItemLink>/<ItemLink id="gregtech:gt.metaitem.03:4129" showIcon="left" >中子</ItemLink> |
| 3 | <ItemLink id="gregtech:gt.metaitem.03:4086" showIcon="left" >金</ItemLink> |
| 4 | <ItemLink id="gregtech:gt.metaitem.03:4581" showIcon="left" >超時空金屬</ItemLink> |
| 5 | <ItemLink id="gregtech:gt.metaitem.03:4147" showIcon="left" >六相銅</ItemLink> |
| 6 | <ItemLink id="gregtech:gt.metaitem.03:4585" showIcon="left" >白矮星物質</ItemLink> |
| 7 | <ItemLink id="gregtech:gt.metaitem.03:4586" showIcon="left" >黑矮星物質</ItemLink> |
| 8 | <ItemLink id="gregtech:gt.metaitem.03:4139" showIcon="left" >宇宙素</ItemLink> |
| 9 | <ItemLink id="gregtech:gt.metaitem.03:4141" showIcon="left" >永恆</ItemLink> |
| 10 | <ItemLink id="gregtech:gt.metaitem.03:4143" showIcon="left" >磁物質</ItemLink> |
{: widths="30" width="220"}

### 配方

可以在[BEC 生產線指南 - 配方](./bose_einstein_condensate_line.md#配方)中檢視每個步驟所需奈米蜂群的配方。

## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質觀測陣列](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Observation_Array)