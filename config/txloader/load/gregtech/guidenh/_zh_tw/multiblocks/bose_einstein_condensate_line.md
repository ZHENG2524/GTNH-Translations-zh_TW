---
navigation:
  title: Bose-Einstein Condensate Line
  parent: ./multiblocks_index.md
  icon: NotEnoughItems:neiFluidDisplay:959
  position: -11001
---
# 玻色-愛因斯坦凝聚態物質生產線
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructure src="/assets/structures/bec_line.snbt" />
</GameScene>

**玻色-愛因斯坦凝聚態物質**（BEC）生產線由四臺（另有一臺可選）UIV 等級多方塊機器組成，用糾纏凝聚態物質組裝奇異機器部件。

生產線首先在[<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left">糾纏裝置</ItemLink>](./bose_einstein_condensate_entanglement_apparatus.md)中消耗電力，將普通流體轉化為凝聚態物質。無論約束場是否有足夠空間，凝聚態物質都會自動推送至網路中的任意[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)儲存。可選的[<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left">玻色-愛因斯坦凝聚態物質麥克斯韋門</ItemLink>](./bose_einstein_condensate_maxwell_gate.md)可使用單向過濾器控制糾纏凝聚態物質流向。物品直接送入任意一臺[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點（IO 節點）</ItemLink>](./bose_einstein_condensate_teleportation_node.md)，無論當前凝聚態物質存量如何，都會立即開始處理配方。[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)隨後會將所需凝聚態物質從約束場傳輸至 IO 節點，同時承擔其電力消耗，並持有配方所需的奈米蜂群。觀測陣列中的奈米蜂群必須及時更換，使其始終與請求的奈米蜂群完全匹配，從而最大限度提高 IO 節點處理速度。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UIV |
| 結構尺寸（長×寬×高） | 不定 |
| 電力 | 不定 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
檢視每臺多方塊機器的文件，瞭解 BEC 多方塊機器的合成與建造方法。
- [<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left" />](./bose_einstein_condensate_entanglement_apparatus.md)
- [<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left" />](./bose_einstein_condensate_containment_field.md)
- [<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left" />](./bose_einstein_condensate_observation_array.md) 
- [<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left" />](./bose_einstein_condensate_teleportation_node.md)
- [<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left" />](./bose_einstein_condensate_maxwell_gate.md)（可選）


### 結構
BEC 生產線需要 <ItemLink id="gregtech:gt.blockmachines:15476" showIcon="left" />，並透過 <ItemLink id="gregtech:gt.blockmachines:15475" showIcon="left" />或<ItemLink id="gregtech:gt.blockmachines:15477" showIcon="left" />連接，以便在多方塊機器之間傳輸凝聚態物質。玻色-愛因斯坦凝聚態物質導管可以自由彎曲、分流或合流，連接時無需染色。

> [!TIP]
> 兩個凝聚態倉直接相貼、無需管道，也會被視為已連接。

<ItemLink id="gregtech:gt.blockmachines:15481" showIcon="left" />還用於將[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)連接到周圍最多 16 個[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)。每對倉必須彼此相對，並沿某個座標軸形成完全筆直的連接（不能彎折或斜向），但中間無需佈線；必要時，兩者距離最多可達 128 格。有效的視線連接會在倉之間產生類似信標的動畫，表示連接正常。

可選：使用以下倉輔助 BEC 生產線自動化。OpenComputers 也能幫助獲取機器資訊，並動態更改其變數和過濾器。

- [<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)上的 <ItemLink id="gregtech:gt.blockmachines:15761" showIcon="left" />，當 GUI 中設定的條件成立時會發出紅石訊號。可設定過濾器指定特定凝聚態物質類型、比較運算子和閾值。過濾器留空則會彙總所有已儲存的凝聚態物質。
- [<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">IO 節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)上的 <ItemLink id="gregtech:gt.blockmachines:15758" showIcon="left" />，當 GUI 中設定的條件成立時會發出紅石訊號。可設定比較運算子和閾值，判斷當前請求奈米蜂群的等級。
- [<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">IO 節點</ItemLink>](./bose_einstein_condensate_teleportation_node.md)上的 <ItemLink id="gregtech:gt.blockmachines:15759" showIcon="left" />，接收到紅石訊號後可立即暫停機器，或在切換至新的輸入步驟/奈米蜂群時暫停。暫停機器會停止所有配方進度並阻止凝聚態物質輸入，但 IO 節點仍會讀取觀測陣列中的奈米蜂群、繼續更新奈米蜂群等級探測倉，並持續消耗電力。

## 用途

BEC 生產線本質上是一臺用於製造奇異機器部件的大型組裝機。它是製作[<ItemLink id="gregtech:gt.blockmachines:15410" showIcon="left" />](./eye_of_harmony.md)力場發生器、[<ItemLink id="gregtech:gt.blockmachines:14050" showIcon="left" />](./exo_foundry.md)的 T3 機架、所有[<ItemLink id="SGCraft:stargateBase" showIcon="left">星門</ItemLink>](./stargate.md)元件等物品的必需機器。

BEC 配方在 NEI 中顯示為裝配線配方，但無需遵循嚴格的物品或凝聚態物質順序。配方包含若干等長步驟，數量等同於固體原料數量。步驟並非完全停止點，但每一步都會請求特定等級或更高等級的奈米蜂群才能執行。BEC 配方的常規處理流程如下，各多方塊機器指南中會進一步詳述。

1. 將流體輸入[<ItemLink id="gregtech:gt.blockmachines:15754" showIcon="left">糾纏裝置</ItemLink>](./bose_einstein_condensate_entanglement_apparatus.md)，消耗電力將其轉化為凝聚態物質。
1. 無論約束場是否有足夠空間，凝聚態物質都會推送到網路中的任意[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)儲存。
1. 可選：使用[<ItemLink id="gregtech:gt.blockmachines:15760" showIcon="left">玻色-愛因斯坦凝聚態物質麥克斯韋門</ItemLink>](./bose_einstein_condensate_maxwell_gate.md)控制凝聚態物質流向並篩選可透過機器的種類，便於玩家囤積凝聚態物質，同時保持製作網路整潔。
1. 物品直接送入任意一臺[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點（IO 節點）</ItemLink>](./bose_einstein_condensate_teleportation_node.md)，無論當前凝聚態物質存量如何，都會立即開始處理配方。
1. [<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)接收 IO 節點的請求，並從已連接網路提供凝聚態物質，同時承擔電力消耗並持有所需的奈米蜂群。
1. 必須快速更換[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)中的奈米蜂群，使其始終與請求的奈米蜂群完全匹配，從而最大限度提高 IO 節點處理速度。

此外還存在一些挑戰，若不注意，可能導致懲罰或產物被銷毀。

- 當[<ItemLink id="gregtech:gt.blockmachines:15755" showIcon="left">約束場</ItemLink>](./bose_einstein_condensate_containment_field.md)容量超限時，多方塊機器每秒會銷毀11% 的所有凝聚態物質，直到容量降回上限以下。該懲罰平均作用於所有已儲存凝聚態物質，不會優先處理任何一種。
- 處理過程中，如果網路中存在未請求的凝聚態物質，[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點（IO 節點）</ItemLink>](./bose_einstein_condensate_teleportation_node.md)會減速；若網路中未請求的凝聚態物質超過三種，則會停止執行並銷毀收到的所有輸入。
- 如果[<ItemLink id="gregtech:gt.blockmachines:15756" showIcon="left">觀測陣列</ItemLink>](./bose_einstein_condensate_observation_array.md)提供的奈米蜂群等級高於當前步驟要求，[<ItemLink id="gregtech:gt.blockmachines:15757" showIcon="left">傳送節點（IO 節點）</ItemLink>](./bose_einstein_condensate_teleportation_node.md)會大幅減速。

### 配方

<details>
  <summary>UEV 配方</summary>

  | 配方 | 時長 | 所需凝聚態物質 | 各步驟所需奈米蜂群等級 ||||
  | --- | --- | --- | --- | --- | --- | --- |
  | <ItemLink id="gregtech:gt.metaitem.03:32319" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b4 | 1 | 2 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32323" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b4 | 1 | 2 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32327" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b4 | 1 | 2 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32331" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b4 | 1 | 2 | 1 |
  {: widths="200,65,75"}
  
</details>

<details>
  <summary>UIV 配方</summary>

  | 配方 | 時長 | 所需凝聚態物質 | 各步驟所需奈米蜂群等級 |||||||||||||
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | <ItemLink id="gregtech:gt.blockcasings.bec:6" showIcon="left" /> | 150 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 3 | 1 | 1 | 1 | &b4 | 2 | 1 | 1 |
  | <ItemLink id="gregtech:gt.blockglass1:9" showIcon="left" /> | 240 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 3 | &b4 | 1 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32320" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b5 | 2 | 3 | 2 |
  | <ItemLink id="gregtech:gt.metaitem.03:32324" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b5 | 2 | 3 | 2 |
  | <ItemLink id="gregtech:gt.metaitem.03:32328" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b5 | 2 | 3 | 2 |
  | <ItemLink id="gregtech:gt.metaitem.03:32332" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b5 | 2 | 3 | 2 |
  | <ItemLink id="gregtech:gt.metaitem.03:32307" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b4 | 1 | 1 | 3 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32310" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /> | &b4 | 1 | 1 | 3 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32313" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /> | &b4 | 1 | 1 | 3 | 1 |
  | <ItemLink id="gregtech:gt.metaitem.03:32316" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:949" /> | &b4 | 1 | 1 | 3 | 1 |
  | <ItemLink id="gregtech:gt.blockcasings.bec:5" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 2 | 1 | 2 | 1 | 3 | 3 | &b4 |
  | <ItemLink id="tectech:gt.godforgecasing:2" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:947" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 1 | 1 | 1 | 1 | 2 | 2 | &b4 | 3
  | <ItemLink id="tectech:gt.godforgecasing:1" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:947" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 1 | 2 | 2 | &b4 | 3 | 1 | 1 | 1
  | <ItemLink id="tectech:tile.spatiallyTranscendentGravitationalLens" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /> | 3 | 3 | 2 | &b4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2
  | <ItemLink id="tectech:gt.godforgecasing:5" showIcon="left" /> | 450 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /> | 1 | 2 | 1 | 1 | 1 | 1 | 3 | &b4 | 2 | 3 |
  | <ItemLink id="gregtech:gt.blockcasings.bec:2" showIcon="left" /> | 600 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 3 | &b4 | 1 | 1 | 3 | 2 | 1 | 1 |
  | <ItemLink id="gregtech:gt.blockcasings.bec:1" showIcon="left" /> | 1,200 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | &b4 | 1 | 1 | 1 | 3 | 2 | 1 | 1 |
  | <ItemLink id="gregtech:gt.blockcasings.bec" showIcon="left" /> | 1,200 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | &b4 | 1 | 1 | 2 | 1 | 3 | 1 | 1 |
  | <ItemLink id="tectech:gt.godforgecasing:3" showIcon="left" /> | 1,800 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:947" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 3 | &b4 |
  {: widths="200,65,75"}

</details>

<details>
  <summary>UMV 配方</summary>

  | 配方 | 時長 | 所需凝聚態物質 | 各步驟所需奈米蜂群等級 ||||||||||||||||
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | <ItemLink id="tectech:gt.blockcasingsBA0:10" showIcon="left" /> | 40,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /> | &b4 | 1 | 1 | 2 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 2 |  |  |  |  |
  | <ItemLink id="tectech:gt.blockcasingsBA0:11" showIcon="left" /> | 40,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /> | &b4 | 1 | 1 | 2 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 2 |  |  |  |  |
  | <ItemLink id="tectech:gt.blockcasingsBA0:12" showIcon="left" /> | 40,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b4 | 1 | 2 | 1 | 1 | 3 | 4 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:0" showIcon="left" /> | 100,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 3 | &b4 | 3 | 3 | 4 | 1 | 1 | 1 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:1" showIcon="left" /> | 150,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 4 | &b5 | 4 | 4 | 5 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:2" showIcon="left" /> | 200,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 4 | &b5 | 4 | 4 | 5 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:3" showIcon="left" /> | 250,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 4 | &b5 | 4 | 4 | 5 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:4" showIcon="left" /> | 5,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 5 | &b6 | 5 | 5 | 6 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:5" showIcon="left" /> | 6,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 5 | &b6 | 5 | 5 | 6 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:6" showIcon="left" /> | 7,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 5 | &b6 | 5 | 5 | 6 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:7" showIcon="left" /> | 8,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 5 | 5 | 5 | 5 | 5 | 4 | 4 | 4 | 6 | &b7 | 6 | 6 | 7 | 4 | 4 | 4 |
  | <ItemLink id="tectech:gt.time_acceleration_field_generator:8" showIcon="left" /> | 9,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /> | 5 | 5 | 5 | 5 | 5 | 4 | 4 | 4 | 6 | &b7 | 6 | 6 | 7 | 4 | 4 | 4 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:0" showIcon="left" /> | 100,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 3 | 3 | 2 | &b4 | 2 | 2 | 4 | 3 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:1" showIcon="left" /> | 150,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 4 | 4 | 3 | &b5 | 3 | 3 | 5 | 4 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:2" showIcon="left" /> | 200,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 4 | 4 | 3 | &b5 | 3 | 3 | 5 | 4 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:3" showIcon="left" /> | 250,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 4 | 4 | 3 | &b5 | 3 | 3 | 5 | 4 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:4" showIcon="left" /> | 5,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 5 | 5 | 4 | &b6 | 4 | 4 | 6 | 5 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:5" showIcon="left" /> | 6,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 5 | 5 | 4 | &b6 | 4 | 4 | 6 | 5 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:6" showIcon="left" /> | 7,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 5 | 5 | 4 | &b6 | 4 | 4 | 6 | 5 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:7" showIcon="left" /> | 8,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 6 | 6 | 5 | &b7 | 5 | 5 | 7 | 6 | 5 | 5 | 4 | 4 | 4 | 4 | 4 | 4 |
  | <ItemLink id="tectech:gt.spacetime_compression_field_generator:8" showIcon="left" /> | 9,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /> | 6 | 6 | 5 | &b7 | 5 | 5 | 7 | 6 | 5 | 5 | 4 | 4 | 4 | 4 | 4 | 4 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:0" showIcon="left" /> | 100,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 3 | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | &b4 | 4 | 1 | 1 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:1" showIcon="left" /> | 150,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 4 | 4 | 4 | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | &b5 | 5 | 2 | 2 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:2" showIcon="left" /> | 200,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 4 | 4 | 4 | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | &b5 | 5 | 2 | 2 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:3" showIcon="left" /> | 250,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 4 | 4 | 4 | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | &b5 | 5 | 2 | 2 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:4" showIcon="left" /> | 5,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 5 | 5 | 5 | 4 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | &b6 | 6 | 3 | 3 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:5" showIcon="left" /> | 6,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 5 | 5 | 5 | 4 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | &b6 | 6 | 3 | 3 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:6" showIcon="left" /> | 7,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 5 | 5 | 5 | 4 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | &b6 | 6 | 3 | 3 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:7" showIcon="left" /> | 8,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 6 | 6 | 6 | 5 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | &b7 | 7 | 4 | 4 |
  | <ItemLink id="tectech:gt.stabilisation_field_generator:8" showIcon="left" /> | 9,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | 6 | 6 | 6 | 5 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | &b7 | 7 | 4 | 4 |
  {: widths="200,65,75"}

</details>
  
<details>
  <summary>UXV 配方</summary>

  | 配方 | 時長 | 所需凝聚態物質 | 各步驟所需奈米蜂群等級 ||||||||||||||||
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | <ItemLink id="gregtech:gt.metaitem.03:32322" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b7 | 4 | 5 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32326" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b7 | 4 | 5 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32330" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b7 | 4 | 5 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32334" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | &b7 | 4 | 5 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32309" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b8 | 5 | 5 | 7 | 5 |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32312" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b8 | 5 | 5 | 7 | 5 |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32315" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:948" /> | &b8 | 5 | 5 | 7 | 5 |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="gregtech:gt.metaitem.03:32318" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:949" /> | &b8 | 5 | 5 | 7 | 5 |  |  |  |  |  |  |  |  |  |  |  |
  | <ItemLink id="tectech:gt.godforgecasing:8" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:947" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:945" /> | 1 | 1 | 2 | 3 | 4 | 3 | 2 | 1 |  |  |  |  |  |  |  |  |
  | <ItemLink id="tectech:gt.godforgecasing:7" showIcon="left" /> | 300 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:944" /><ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:959" /> | 1 | 3 | 2 | 2 | 4 | 2 | 1 | 7 | 8 | 6 | 6 | &b9 | 2 | 3 | 5 | 8 |
  | <ItemLink id="gregtech:gt.foundrycasings:3" showIcon="left" /> | 600 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:951" /><ItemImage id="NotEnoughItems:neiFluidDisplay:949" /><ItemImage id="NotEnoughItems:neiFluidDisplay:959" /> | 4 | 2 | 3 | 5 | 9 | 8 | &b10 | 6 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 |
  | <ItemLink id="tectech:item.tm.itemAstralArrayFabricator" showIcon="left" /> | 7,200 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /><ItemImage id="NotEnoughItems:neiFluidDisplay:959" /> | 6 | 6 | 6 | 8 | 6 | 6 | 6 | 3 | 1 | 1 | 2 | 9 | &b10 | 4 | 5 | 7 |
  | <ItemLink id="dreamcraft:CircuitArrayEmpty" showIcon="left" /> | 10,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:949" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:958" /><ItemImage id="NotEnoughItems:neiFluidDisplay:956" /> | 2 | 2 | 4 | &b10 | 1 | 3 | 4 | 3 | 6 | 6 | 7 | 7 | 5 | 5 | 8 | 9 |
  | <ItemLink id="dreamcraft:CircuitArrayULV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayLV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayMV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayHV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayEV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayIV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayLuV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayZPM" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUHV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUEV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUIV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUMV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayUXV" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:CircuitArrayMAX" showIcon="left" /> | 50,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:955" /><ItemImage id="NotEnoughItems:neiFluidDisplay:954" /><ItemImage id="NotEnoughItems:neiFluidDisplay:953" /><ItemImage id="NotEnoughItems:neiFluidDisplay:952" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="dreamcraft:StargateMaterialMesh" showIcon="left" /> | 1,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:951" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:957" /><ItemImage id="NotEnoughItems:neiFluidDisplay:958" /> | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 8 | 9 | &b10 |
  | <ItemLink id="dreamcraft:StargateFramePart" showIcon="left" /> | 4,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:951" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:957" /><ItemImage id="NotEnoughItems:neiFluidDisplay:959" /> | 3 | 7 | 7 | 2 | 5 | 1 | 8 | 6 | 5 | 9 | &b10 | 6 | 2 | 4 | 4 | 3 |
  | <ItemLink id="dreamcraft:StargateShieldingFoil" showIcon="left" /> | 8,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:951" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:957" /><ItemImage id="NotEnoughItems:neiFluidDisplay:956" /> | 7 | 6 | 5 | 5 | 3 | 3 | 2 | 2 | 9 | 4 | 4 | 1 | 6 | 7 | 8 | &b10 |
  | <ItemLink id="dreamcraft:StargateChevron" showIcon="left" /> | 8,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:951" /><ItemImage id="NotEnoughItems:neiFluidDisplay:950" /><ItemImage id="NotEnoughItems:neiFluidDisplay:957" /><ItemImage id="NotEnoughItems:neiFluidDisplay:955" /> | 2 | 2 | 4 | &b10 | 1 | 3 | 4 | 3 | 6 | 6 | 7 | 7 | 5 | 5 | 8 | 9 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:1" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:2" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:3" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:4" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:5" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:6" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:7" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:8" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit.singularity:9" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit2.singularity" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit2.singularity:1" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit2.singularity:2" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit2.singularity:3" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  | <ItemLink id="universalsingularities:universal.circuit2.singularity:4" showIcon="left" /> | 32,000,000 s | <ItemImage id="NotEnoughItems:neiFluidDisplay:946" /><ItemImage id="NotEnoughItems:neiFluidDisplay:941" /><ItemImage id="NotEnoughItems:neiFluidDisplay:942" /><ItemImage id="NotEnoughItems:neiFluidDisplay:943" /> | &b10 | 5 | 9 | 1 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 2 | 6 | 7 | 3 |
  {: widths="200,65,75"}

</details>

## 參考資料
- [GTNH Wiki：玻色-愛因斯坦凝聚態物質生產線](https://wiki.gtnewhorizons.com/wiki/Bose-Einstein_Condensate_Line)