---
item_ids:
  - gregtech:gt.blockmachines:3015
quest_ids:
  - xTkeDXIZSlmRkde8LZgzLw==
navigation:
  title: 束流合成器
  parent: ./large_hadron_collider.md
  icon: gregtech:gt.blockmachines:3015
  position: -8001
---
# 束流合成器

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3015" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" />是 UV 等級的多方塊機器，可捕獲粒子束用於合成配方。

如有需要，可使用[<ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" />](./beam_mirror.md)、[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)和/或[<ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" />](./beam_stabilizer.md)，按照[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)控制粒子束流動。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UV |
| 結構尺寸（長×寬×高） | 11x17x5 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

### 合成

<RecipesFor id="gregtech:gt.blockmachines:3015" handlerBlacklist="gt.recipe.scanner" />

<RecipesFor id="gtnhlanth:casing.shielded_accelerator" handlerBlacklist="bq_quest" />

<RecipesFor id="gregtech:gt.blockcasings3:10" handlerBlacklist="bq_quest" />

<RecipesFor id="gregtech:gt.blockmachines:10503" handlerBlacklist="gt.recipe.scanner" />

### 結構

束流合成器沒有任意等級部件。玻璃可使用任意等級，不會影響機器執行。

束流合成器可以旋轉或翻轉。

<ItemLink id="gregtech:gt.blockmachines:2715" showIcon="left" />和<ItemLink id="gregtech:gt.blockmachines:2714" showIcon="left" />與束流合成器不相容，因此請使用普通或儲備型輸入匯流排/倉。

支援多A能源倉和雷射能源倉，但它們**不會使機器超頻**。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" /> | 1 個，正面中央，第 1 層 |
| <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> | 0-225 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 26 個 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 16 |
| <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" /> | 2 個，結構兩端的中央 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，可替換任意 <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換任意 <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，可替換任意 <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個以上，可替換任意 <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:61" noTooltip />輸出倉 | 0 個以上，可替換任意 <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> |

### 共用牆壁

束流合成器的每一側都可以與其他機器共用牆壁，以節省機械方塊和玻璃。但由於位置限制，束流輸入倉無法共用。

## 用途
束流合成器是[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)的最後一步，可捕獲一個或多個輸出粒子束用於配方。更具體地說，它會永久快取每種粒子，容量最高為 2B，只有配方需要時才會消耗。

粒子不會被動衰減，也不受粒子進入哪個束流輸入倉的影響。**但是，只有束流合成器正在處理配方時，粒子才會加入快取。**

束流合成器接收到任意有效輸入後便會立即開始配方，只有在機器接收到足夠的所需粒子後才會完成，類似[<ItemLink id="gregtech:gt.blockmachines:15331" showIcon="left" />](./research_station.md)消耗運算資源的方式。因此，配方時長完全取決於粒子消耗速率。如果快取粒子足夠，配方可以瞬間完成；如果 LHC 碰撞能量不足以產生所需粒子，配方則可能永遠無法完成。

下表列出所有可用配方、所需物品，以及可獨立產生兩種粒子的模組。「無」列表示僅使用[<ItemLink id="gregtech:gt.blockmachines:10506" showIcon="left" />](./source_chamber.md)來產生所需粒子，無需 LHC。

| 配方 | 等級 | 粒子 1 || 粒子 2 || 模組 |||||
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ^^ | ^^ | 類型 | 數量 | 類型 | 數量 | 無 | CMS | ATLAS | ALICE | LHCb |
| <ItemLink id="miscutils:dustNeptunium238" showIcon="left" /> | EV | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | &a✓ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="miscutils:particleBase:24" showIcon="left" />(1) | LuV | <ItemLink id="gtnhlanth:particle:11" showIcon="left" /> | 120 | <ItemLink id="gtnhlanth:particle:5" showIcon="left" /> | 720 | &a✓ | &a✓ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="miscutils:particleBase:24" showIcon="left" />(64) | ^^ | <ItemLink id="gtnhlanth:particle:11" showIcon="left" /> | 5 | <ItemLink id="gtnhlanth:particle:6" showIcon="left" /> | 3 | &c✗ | &a✓ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32300" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:11" showIcon="left" /> | 20 | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 20 | &a✓ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="ExtraUtilities:unstableingot:2" showIcon="left" /> | ZPM | <ItemLink id="gtnhlanth:particle:1" showIcon="left" /> | 5 | <ItemLink id="gtnhlanth:particle:2" showIcon="left" /> | 5 | &c✗ | &c✗ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:1306" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:15" showIcon="left" /> | 2 | <ItemLink id="gtnhlanth:particle:17" showIcon="left" /> | 2 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32301" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:5" showIcon="left" /> | 20 | <ItemLink id="gtnhlanth:particle:5" showIcon="left" /> | 20 | &a✓ | &a✓ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="miscutils:itemDustRadioactiveMineralMix" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | &a✓ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="miscutils:MU-metaitem.01:32105" showIcon="left" /> | UV | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 250 | &a✓ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.blockcasings13:11" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:5" showIcon="left" /> | 3000 | <ItemLink id="gtnhlanth:particle:5" showIcon="left" /> | 3000 | &a✓ | &a✓ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32302" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:15" showIcon="left" /> | 20 | <ItemLink id="gtnhlanth:particle:16" showIcon="left" /> | 20 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.blockcasings13:12" showIcon="left">ATLAS 外殼</ItemLink> | UHV | <ItemLink id="gtnhlanth:particle:7" showIcon="left" /> | 900 | <ItemLink id="gtnhlanth:particle:7" showIcon="left" /> | 900 | &c✗ | &a✓ | &a✓ | &c✗ | &c✗ |
| <ItemImage id="bartworks:BioLabParts" nbt='tag:{Name:"Xenoxene Xenoxsis"}' label="right" format='&7異氙培養皿' /> | ^^ | <ItemLink id="gtnhlanth:particle:4" showIcon="left" /> | 20 | <ItemLink id="gtnhlanth:particle:4" showIcon="left" /> | 20 | &c✗ | &c✗ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="gregtech:gt.blockcasings13:13" showIcon="left">ALICE 外殼</ItemLink> | UEV | <ItemLink id="gtnhlanth:particle:9" showIcon="left" /> | 450 | <ItemLink id="gtnhlanth:particle:9" showIcon="left" /> | 450 | &c✗ | &c✗ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="gregtech:gt.blockcasings13:14" showIcon="left">LHCb 外殼</ItemLink> | UIV | <ItemLink id="gtnhlanth:particle:17" showIcon="left" /> | 750 | <ItemLink id="gtnhlanth:particle:14" showIcon="left" /> | 750 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.01:32417" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:8" showIcon="left" /> | 50 | <ItemLink id="gtnhlanth:particle:10" showIcon="left" /> | 30 | &c✗ | &c✗ | &a✓ | &c✗ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32270" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:4" showIcon="left" /> | 20 | <ItemLink id="gtnhlanth:particle:4" showIcon="left" /> | 20 | &c✗ | &c✗ | &c✗ | &c✗ | &a✓ |
| <ItemLink id="gregtech:gt.metaitem.03:32235" showIcon="left" /> | UMV | <ItemLink id="gtnhlanth:particle:11" showIcon="left" /> | 1000 | <ItemLink id="gtnhlanth:particle:13" showIcon="left" /> | 1000 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32236" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:12" showIcon="left" /> | 1000 | <ItemLink id="gtnhlanth:particle:13" showIcon="left" /> | 1000 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32238" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:16" showIcon="left" /> | 1000 | <ItemLink id="gtnhlanth:particle:16" showIcon="left" /> | 1000 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32237" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:15" showIcon="left" /> | 1000 | <ItemLink id="gtnhlanth:particle:15" showIcon="left" /> | 1000 | &c✗ | &c✗ | &a✓ | &a✓ | &c✗ |
| <ItemLink id="gregtech:gt.metaitem.03:32239" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:17" showIcon="left" /> | 200 | <ItemLink id="gtnhlanth:particle:17" showIcon="left" /> | 200 | &c✗ | &c✗ | &a✓ | &c✗ | &a✓ |
| <ItemLink id="gregtech:gt.metaitem.03:32240" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:3" showIcon="left" /> | 25 | <ItemLink id="gtnhlanth:particle:3" showIcon="left" /> | 25 | &c✗ | &c✗ | &a✓ | &c✗ | &a✓ |
| <ItemLink id="NotEnoughItems:neiFluidDisplay:183" showIcon="left" /> | ^^ | <ItemLink id="gtnhlanth:particle:4" showIcon="left" /> | 50 | <ItemLink id="gtnhlanth:particle:3" showIcon="left" /> | 5 | &c✗ | &c✗ | &c✗ | &c✗ | &a✓ |
{: widths="200, 30, 90, 40, 90, 40, 32, 32, 32, 32, 32"}

CMS 模組僅支援少數基礎配方，例如未知粒子的兩種配方。ATLAS 模組擁有龐大的粒子池，因此幾乎支援所有配方，但也因此難以獲得某種特定粒子。ALICE 模組也相當靈活，但粒子池小得多，更適合專門化合成。LHCb 模組支援最先進的配方，例如 仄米功率IC晶圓和穩定玻色子約束單元，並且兩種最稀有粒子的產量更高。

## 參考資料

- [GTNH Wiki：束流合成器](https://wiki.gtnewhorizons.com/wiki/Beam_Crafter)