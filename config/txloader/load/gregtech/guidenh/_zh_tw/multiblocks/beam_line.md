---
navigation:
  title: Beam Line
  parent: ./multiblocks_index.md
  icon: gtnhlanth:particle:5
  position: -7001
---
# 束流線
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructure src="/assets/structures/beamline.snbt" />
</GameScene>

**束流線**由四臺 ZPM 等級的多方塊機器串聯而成，使用光子束和超高精度光罩對晶圓進行蝕刻。

束流線始於[<ItemLink id="gregtech:gt.blockmachines:10506" showIcon="left" />](./source_chamber.md)，它使用七種不同源材料之一生成粒子束。隨後，[<ItemLink id="gregtech:gt.blockmachines:10505" showIcon="left">線性加速器（LINAC）</ItemLink>](./linear_accelerator.md)會加速粒子束，以犧牲聚焦度為代價提高總能量。[<ItemLink id="gregtech:gt.blockmachines:10507" showIcon="left" />](./synchrotron.md)會進一步加速粒子束，直到高速粒子輻射產生光子束。[<ItemLink id="gregtech:gt.blockmachines:10508" showIcon="left" />](./target_chamber.md)捕獲光子束並將其精確聚焦到晶圓上進行蝕刻。

每臺多方塊機器都需要獨立供電，但大部分電力應集中供應給同步加速器，以提高最終配方的處理速度。其他輸入只有 LINAC 和同步加速器所需的冷卻劑，兩者都能將其完全回收為熱冷卻劑。

束流線可作為晶圓蝕刻的替代方法。與[<ItemLink id="gregtech:gt.blockmachines:3004" showIcon="left">高強度雷射蝕刻機（HILE）</ItemLink>](./hyper_intensity_laser_engraver.md)相比，束流線從建造之初就能使用多A/雷射倉進行高強度超頻（HILE 則需 UEV+），並且省去了[<ItemLink id="gregtech:gt.blockmachines:1169" showIcon="left">大型化學反應釜（LCR）</ItemLink>](./large_chemical_reactor.md)等中間步驟；但其建造需要大量材料，而且要生產所有晶圓，總共必須建造**5**臺不同的束流線多方塊機器。此外，雖然繞過 LCR 可節省銦和陽光化合物，但會改用硼砂和鑭作為材料。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | ZPM |
| 結構尺寸（長×寬×高） | 不定 |
| 電力 | 不定 |
| 超頻 | 不定 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

檢視每臺多方塊機器的文件，瞭解束流線機器的合成與建造方法。
- [<ItemLink id="gregtech:gt.blockmachines:10506" showIcon="left" />](./source_chamber.md)
- [<ItemLink id="gregtech:gt.blockmachines:10505" showIcon="left" />](./linear_accelerator.md)
- [<ItemLink id="gregtech:gt.blockmachines:10507" showIcon="left" />](./synchrotron.md)
- [<ItemLink id="gregtech:gt.blockmachines:10508" showIcon="left" />](./target_chamber.md)

### 合成

束流線需要 <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:10504" showIcon="left" />和<ItemLink id="gregtech:gt.blockmachines:10502" showIcon="left" />，以連接不同的束流線多方塊機器。

<RecipesFor id="gregtech:gt.blockmachines:10503" handlerBlacklist="gt.recipe.scanner" />

<RecipesFor id="gregtech:gt.blockmachines:10504" handlerBlacklist="gt.recipe.scanner" />

<RecipesFor id="gregtech:gt.blockmachines:10502" handlerBlacklist="bq_quest" />

### 結構
按順序使用 <ItemLink id="gregtech:gt.blockmachines:10502" showIcon="left" />連接四臺多方塊機器，即可使束流線運作。管道無需染色，但不能交叉或彎曲。

1. [<ItemLink id="gregtech:gt.blockmachines:10506" showIcon="left" />](./source_chamber.md)
1. [<ItemLink id="gregtech:gt.blockmachines:10505" showIcon="left" />](./linear_accelerator.md)
1. [<ItemLink id="gregtech:gt.blockmachines:10507" showIcon="left" />](./synchrotron.md)
1. [<ItemLink id="gregtech:gt.blockmachines:10508" showIcon="left" />](./target_chamber.md)

> [!WARNING]
> 所有束流線多方塊機器都需要 <ItemLink id="bartworks:BW_TieredGlass:3" showIcon="left">LuV 或更高等級的玻璃方塊</ItemLink>才能執行。

可選：在 UV+ 階段使用[<ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" />](./beam_mirror.md)、[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)和/或[<ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" />](./beam_stabilizer.md)，按需轉向或最佳化粒子束。它們主要用於輔助[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)，但也完全相容束流線。

## 用途

### 配方

<RecipeUsage id="gregtech:gt.blockmachines:10508" handlerId="gtnhlanth.recipe.tc" wrap="square" align="right" />

NEI 中的束流線（更準確地說是[<ItemLink id="gregtech:gt.blockmachines:10508" showIcon="left" />](./target_chamber.md)）配方僅以光子、光罩和摻雜晶圓為輸入，蝕刻晶圓為輸出。但光子只是象徵性顯示，並非配方的實際物品或輸入。它只是表示最終粒子束必須是光子束，而不能是電子束或其他類型。

配方底部還列出粒子束特性的其他要求：能量須在特定範圍內，聚焦度須大於或等於指定值，而基礎數量或速率決定配方處理速度。

要執行配方，必須調節束流線多方塊機器，使其滿足配方要求。

#### 工作流程
束流線配方的常規處理流程如下，後續各小節會對每臺多方塊機器作更詳細的說明。

1. [<ItemLink id="gregtech:gt.blockmachines:10506" showIcon="left" />](./source_chamber.md)根據輸入/源材料和機器電壓設定粒子束的初始資料。有關各類材料可產生哪些粒子的詳情，請檢視機器指南。&b✓ 能量  &b✓ 聚焦度  &b✓ 速率
1. [<ItemLink id="gregtech:gt.blockmachines:10505" showIcon="left">線性加速器（LINAC）</ItemLink>](./linear_accelerator.md)加速粒子束，以犧牲聚焦度為代價提高總能量。增加 LINAC 長度或提高供電功率，可增強效果並達到更高能量。供應冷卻流體，儘可能保留聚焦度。冷卻流體會以加熱狀態返回，經過適當處理後可回收利用。 &a↑ 能量  &c↓ 聚焦度  &7→ 速率
1. [<ItemLink id="gregtech:gt.blockmachines:10507" showIcon="left" />](./synchrotron.md)會再次加速粒子束，直到高速粒子輻射產生光子束。升級天線外殼可保持較高束流能量，並更高效地提高束流速率。再次供應冷卻流體，以儘可能保留聚焦度。冷卻流體會以加熱狀態返回，經過適當處理後可回收利用。提高供電功率會增加束流速率，而不會降低能量和聚焦度，因此只需提高同步加速器能源倉的等級和吞吐量即可輕鬆升級束流線。升級同步加速器能源倉是提高束流速率的唯一方法，而束流速率決定配方處理時間。 &c↓ 能量  &c↓ 聚焦度  &a↑ 速率
1. [<ItemLink id="gregtech:gt.blockmachines:10508" showIcon="left" />](./target_chamber.md)捕獲最終的光子束，並實際執行雷射蝕刻。束流靶室不會改變同步加速器輸出束流的任何特性。它只會檢查束流能量和聚焦度是否滿足配方要求，並根據束流速率決定配方時長。

### 可合成晶圓
由於束流能量、聚焦度和速率的要求範圍很廣，單條束流線無法滿足所有配方需求。

至少需要五條束流線，配置不同長度的[<ItemLink id="gregtech:gt.blockmachines:10505" showIcon="left">LINAC</ItemLink>](./linear_accelerator.md)、能源倉和冷卻劑。下表按組列出束流線可處理的配方。

| 按組分類的產物 || 最低功率 | 束流能量 || 最低聚焦度 |
| --- | --- | --- | --- | --- | --- |
| ^^ | ^^ | 最低 | 最高 | ^^ |
| 1 | <ItemLink id="gregtech:gt.metaitem.03:32036" showIcon="left" /> | 1,920 EU/t（EV） | 0.5 eV | 4 eV | 35 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32038" showIcon="left" /> | 1,920 EU/t（EV） | 2 eV | 4 eV | 40 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32060" showIcon="left" /> | 1,920 EU/t（EV） | 2 eV | 4 eV | 25 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32062" showIcon="left" /> | 1,920 EU/t（EV） | 2 eV | 4 eV | 30 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32064" showIcon="left" /> | 1,920 EU/t（EV） | 2 eV | 4 eV | 30 |
| 2 | <ItemLink id="gregtech:gt.metaitem.03:32046" showIcon="left" /> | 1,920 EU/t（EV） | 3 eV | 10 eV | 45 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32056" showIcon="left" /> | 1,920 EU/t（EV） | 3 eV | 10 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32054" showIcon="left" /> | 1,920 EU/t（EV） | 5 eV | 10 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32050" showIcon="left" /> | 1,920 EU/t（EV） | 5 eV | 10 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32044" showIcon="left" /> | 1,920 EU/t（EV） | 6 eV | 12 eV | 45 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32040" showIcon="left" /> | 1,920 EU/t（EV） | 7 eV | 12 eV | 40 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32042" showIcon="left" /> | 1,920 EU/t（EV） | 8 eV | 10 eV | 40 |
| 3 | <ItemLink id="gregtech:gt.metaitem.03:32048" showIcon="left" /> | 1,920 EU/t（EV） | 100 eV | 200 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32052" showIcon="left" /> | 1,920 EU/t（EV） | 100 eV | 200 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32058" showIcon="left" /> | 1,920 EU/t（EV） | 190 eV | 200 eV | 50 |
| 4 | <ItemLink id="gregtech:gt.metaitem.01:32714" showIcon="left" /> | 30,720 EU/t（LuV） | 1,000 eV | 3,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32160" showIcon="left" /> | 1,920 EU/t（EV） | 1,000 eV | 4,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32070" showIcon="left" /> | 30,720 EU/t（LuV） | 1,000 eV | 3,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32071" showIcon="left" /> | 30,720 EU/t（LuV） | 2,000 eV | 7,000 eV | 50 |
| 5 | <ItemLink id="gregtech:gt.metaitem.03:32162" showIcon="left" /> | 1,920 EU/t（EV） | 1,500 eV | 10,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32164" showIcon="left" /> | 1,920 EU/t（EV） | 3,200 eV | 9,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32266" showIcon="left" /> | 1,920 EU/t（EV） | 6,000 eV | 14,000 eV | 50 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32068" showIcon="left" /> | 30,720 EU/t（LuV） | 3,000 eV | 9,000 eV | 55 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.01:32668" showIcon="left" /> | 30,720 EU/t（LuV） | 5,000 eV | 12,000 eV | 60 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32071" showIcon="left">晶體SoC（Ce:LuAG）</ItemLink> | 30,720 EU/t（LuV） | 5,000 eV | 12,000 eV | 60 |
| ^^ | <ItemLink id="gregtech:gt.metaitem.03:32068" showIcon="left">先進晶體晶片原料（Ce:LuAG）</ItemLink> | 30,720 EU/t（LuV） | 6,000 eV | 14,000 eV | 70 |
{: widths="10, 300, 110, 65, 65, 50"}

如你所見，處理分為 5 組，按能量範圍劃分：
- 第 1 組（2-4 eV）
- 第 2 組（8-10 eV）
- 第 3 組（190-200 eV）
- 第 4 組（2,000-3,000 eV）
- 第 5 組（6,000-9,000 eV）

只需升級同步加速器的能源倉，即可提高束流線的吞吐量。大多數其他變數都是專門設計為維持在特定能量範圍內或高於最低聚焦度。束流靶室的電壓僅為最低要求，不會影響機器執行，因為它不會提高束流速率，只會提高能量。

> [!TIP]
> 你可能已經注意到，第 2 組中的<ItemLink id="gregtech:gt.metaitem.03:32046" showIcon="left" />和<ItemLink id="gregtech:gt.metaitem.03:32056" showIcon="left" />也可以歸入第 1 組，前提是第 1 組的能量高於 3 eV！記得留意最低聚焦度要求。

## 參考資料
- [GTNH Wiki：束流線](https://wiki.gtnewhorizons.com/wiki/Beam_Line)