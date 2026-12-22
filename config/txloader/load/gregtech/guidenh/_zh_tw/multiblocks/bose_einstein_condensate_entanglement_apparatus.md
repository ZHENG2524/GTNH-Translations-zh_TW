---
item_ids:
  - gregtech:gt.blockmachines:15754
quest_ids:
  - So7OhYd8SVO3_Jl370cogA==
navigation:
  title: 玻色-愛因斯坦凝聚態物質糾纏裝置
  parent: ./bose_einstein_condensate_line.md
  icon: gregtech:gt.blockmachines:15754
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質糾纏裝置
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15754" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left" />是 UIV 等級的多方塊機器，可將流體轉化為[BEC 生產線](./bose_einstein_condensate_line.md)中的糾纏凝聚態物質，類似輸入倉。

糾纏裝置不會超頻，但並行數無限，會根據供電量儘可能處理。支援多A能源倉和雷射能源倉以實現高吞吐量，且可以同時糾纏不同流體；處理時長始終等於所有活動配方中的最長時長。配方中的 EU 配額僅表示每增加一個並行所需的 EU/t，但每個並行實際消耗量僅為該數值的 5%。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 34x19x19 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:15754" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:3" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:2" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:4" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:1" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockglass1:9" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings.bec:5" handlerBlacklist="gt.recipe.researchStation" />

### 結構

糾纏裝置沒有任意等級部件。

糾纏裝置可以旋轉或翻轉。

支援多A能源倉和雷射能源倉，以實現高吞吐量。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left" /> | 1 個，正面中央，第 10 層 |
| <ItemLink id="gregtech:gt.blockcasings.bec:3" showIcon="left" /> | 236 |
| <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 232 |
| <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 216 |
| <ItemLink id="gregtech:gt.blockcasings.bec:4" showIcon="left" /> | 184 |
| <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 136-158 |
| <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 148 |
| <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 101 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，可替換控制器周圍的任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 1 個以上，可替換控制器周圍的任意 <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> |
| <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" /> | 1 個，背面中央 |

### 共用牆壁

糾纏裝置的每一側都可以與其他機器共用牆壁，以節省少量方塊；不過糾纏裝置可透過無限並行持續擴充處理能力，也能同時執行多個配方，因此通常不會建造多臺。

## 用途

糾纏裝置（或 BEC 發生器）是[BEC 生產線](./bose_einstein_condensate_line.md)的第一步，會消耗電力將流體轉化為糾纏凝聚態物質。糾纏裝置不會超頻，但並行數無限，會根據供電量儘可能處理。

透過結構正面的輸入倉輸入流體。糾纏裝置可以同時糾纏不同流體，但處理時間始終等於所有活動配方中的最長時長。例如，同時輸入熔融中子（20 tick）和熔融時空（60 tick），且電力足以支援兩者時，處理時間為 60 tick，因為這是兩者中的最長時間。如果電力不足以支援兩者，則按標準多方塊順序確定優先順序，包括倉的顏色、位置等。

糾纏凝聚態物質透過結構背面的<ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" />輸出，並儲存在[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)中，直到[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)將其抽取至[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">IO 節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)用於配方。但糾纏裝置開始處理前不會檢查凝聚態物質是否有足夠儲存空間。若不注意，可能會導致網路儲存溢位並銷毀凝聚態物質。解決方法是在約束場上使用<ItemLink id="gregtech:gt.blockmachines:15761" showIcon="left" />，當凝聚態物質過多時暫時禁用糾纏裝置；也可以透過 OpenComputers 動態調整約束場場強。

如果同一網路上有多個約束場，糾纏裝置生成的凝聚態物質會按各自場強總量的比例分配。例如，一個約束場場強為 150,000，另一個為 50,000，則前者接收 75% 的凝聚態物質，後者接收 25%。

### 配方

每個配方都包含一種輸入流體、用於糾纏的 EU 配額和固定時長。該配額表示每個並行所需的 EU/t，但每個並行實際消耗量僅為該數值的 5%。例如，中子的配額為 7,864,320 EU，意味著吞吐量每增加 7,864,320 EU/t，就能增加一個並行，但每個並行實際只消耗 393,216 EU/t。配方時長很長，鼓勵被動生產凝聚態物質，之後再用[<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left">玻色-愛因斯坦凝聚態物質麥克斯韋門</ItemLink>](./bose_einstein_condensate_maxwell_gate.md)篩選出需要的種類。

| 糾纏凝聚態物質 | 每並行產量 | 時長 | 電力 |||
| --- | --- | --- | --- | --- | --- |
| ^^ | ^^ | ^^ | 每並行所需 || 每並行消耗 |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:941" showIcon="left">中子</ItemLink> | 144 L | 30 s | 7,864,320 EU/t | 1A UEV | 393,216 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:942" showIcon="left">宇宙中子態素</ItemLink> | 144 L | 30 s | 7,864,320 EU/t | 1A UEV | 393,216 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:943" showIcon="left">基岩</ItemLink> | 144 L | 30 s | 7,864,320 EU/t | 1A UEV | 393,216 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:944" showIcon="left">彩色玻璃</ItemLink> | 144 L | 30 s | 31,457,280 EU/t | 1A UIV | 1,572,864 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:945" showIcon="left">天體鎢</ItemLink> | 144 L | 30 s | 31,457,280 EU/t | 1A UIV | 1,572,864 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:946" showIcon="left">無盡</ItemLink> | 144 L | 30 s | 125,829,120 EU/t | 1A UMV | 6,291,456 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:949" showIcon="left">維度偏移超流體</ItemLink> | 1,000 L | 60 s | 125,829,120 EU/t | 1A UMV | 6,291,456 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:950" showIcon="left">無損聲子傳輸介質</ItemLink> | 1,000 L | 90 s | 125,829,120 EU/t | 1A UMV | 6,291,456 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:951" showIcon="left">簡併夸克膠子電漿</ItemLink> | 1,000 L | 120 s | 125,829,120 EU/t | 1A UMV | 6,291,456 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:947" showIcon="left">海珀珍</ItemLink> | 144 L | 60 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:948" showIcon="left">超時空金屬</ItemLink> | 144 L | 60 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:952" showIcon="left">時空</ItemLink> | 144 L | 120 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:953" showIcon="left">富快子時間流體</ItemLink> | 144 L | 120 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:954" showIcon="left">擴大化空間流體</ItemLink> | 144 L | 120 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:955" showIcon="left">無界寰宇焊料</ItemLink> | 1,000 L | 120 s | 503,316,480 EU/t | 1A UXV | 25,165,824 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:956" showIcon="left">磁流體約束恆星物質</ItemLink> | 144 L | 180 s | 2,013,265,920 EU/t | 1A MAX | 100,663,296 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:957" showIcon="left">磁物質</ItemLink> | 144 L | 180 s | 2,013,265,920 EU/t | 1A MAX | 100,663,296 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:958" showIcon="left">宇宙素</ItemLink> | 144 L | 180 s | 2,013,265,920 EU/t | 1A MAX | 100,663,296 EU/t |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:959" showIcon="left">永恆</ItemLink> | 144 L | 180 s | 2,013,265,920 EU/t | 1A MAX | 100,663,296 EU/t |
{: widths="220,60,60, 120, 40, 120"}


## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質糾纏裝置](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Entanglement_Apparatus)