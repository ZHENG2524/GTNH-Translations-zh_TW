---
item_ids:
  - gregtech:gt.blockmachines:15556
quest_ids:
  - AAAAAAAAAAAAAAAAAAABhQ==
navigation:
  title: 工業碎石機
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:15556
  position: -5001
---
# 工業碎石機
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15556" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15556" showIcon="left" />是 IV 等級的多方塊機器，用於生成並採集基礎岩石。

工業碎石機是[單方塊碎石機](/singleblock/rock_breaker.md)的直接升級版，速度為 300%，僅消耗正常所需 EU/t 的 75%，且每個電壓等級支援 8 並行。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | IV |
| 結構尺寸（長×寬×高） | 5x7x5 |
| 電力 | 普通 |
| 超頻 | 有損 |
| 維護 | 需要維護 |
| 汙染 | 產生 100 gibbl/s 汙染，需要消聲倉 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:15556" handlerBlacklist="codechicken.nei.recipe.ShapelessRecipeHandler" />

<RecipesFor id="miscutils:gtplusplus.blockcasings.2" />

<RecipesFor id="gregtech:gt.blockframes:81" />

### 結構

工業碎石機沒有任意等級部件。玻璃可使用任意等級，不會影響機器執行。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉進行超頻。

結構成型後會免費生成熔岩和水，因此**無需**手動放置。

工業碎石機可以旋轉或翻轉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15556" showIcon="left" /> | 1 個，正面中央，第 3 層 |
| <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> | 50-55 |
| <ItemLink id="gregtech:gt.blockframes:81" showIcon="left" /> | 36 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 12 個 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 1 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:91" noTooltip />消聲倉 | 1 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個以上，可替換任意 <ItemLink id="miscutils:gtplusplus.blockcasings.2" showIcon="left" /> |

### 共用牆壁

工業碎石機的每一側都可以與其他機器共用牆壁，以節省機械方塊、玻璃、框架和匯流排/倉。兩側的儲罐也可共用，但若要切換流體，必須先將其中一個控制器水平翻轉（手持扳手潛行右擊）。

沒有配方耗電超過 0.5A，因此四臺機器可以共用一個能源倉。

## 用途

工業碎石機可生成 <ItemLink id="minecraft:cobblestone" showIcon="left" />、<ItemLink id="minecraft:stone" showIcon="left" />、<ItemLink id="minecraft:netherrack" showIcon="left" />、<ItemLink id="Botania:stone:1" showIcon="left" />、<ItemLink id="etfuturum:cobbled_deepslate" showIcon="left" />、<ItemLink id="minecraft:obsidian" showIcon="left" />，並可模擬 <ItemLink id="thaumicbases:genLeaves:2" showIcon="left" />和<ItemLink id="thaumicbases:genLeaves:3" showIcon="left" />的行為（將下方方塊轉化為對應方塊，例如 <ItemLink id="minecraft:soul_sand" showIcon="left" />、<ItemLink id="minecraft:quartz_ore" showIcon="left" />和<ItemLink id="minecraft:end_stone" showIcon="left" />），但有 10% 的機率消耗樹葉。

工業碎石機每個電壓等級支援 8 並行。下表列出各等級的並行數和每種方塊的處理速率。

|  | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 並行數 | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 |
| <ItemLink id="minecraft:cobblestone" showIcon="left" />/s | 4 | 20 | 88 | 128 | 400 | 960 | 2,240 | 3,840 | 8,640 | 19,200 | 42,240 | 46,080 | 99,840 | 215,040 | 460,800 |
| <ItemLink id="minecraft:stone" showIcon="left" />/s | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ |
| <ItemLink id="minecraft:netherrack" showIcon="left" />/s | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ |
| <ItemLink id="Botania:stone:1" showIcon="left" />/s | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ |
| <ItemLink id="etfuturum:cobbled_deepslate" showIcon="left" />/s | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ | ^^ |
| <ItemLink id="minecraft:obsidian" showIcon="left" />/s | 0.5 | 2.4 | 10 | 15 | 38 | 96 | 225 | 640 | 1,440 | 3,200 | 5,280 | 5,760 | 12,480 | 26,880 | 57,600 |
{: widths="90"}

可以在 NEI 中檢視工業碎石機可處理的配方。配方會顯示處理所需物品，包括過程中會消耗和不會消耗的物品。目前有 4 種會消耗物品的配方：
1. <ItemLink id="minecraft:obsidian" showIcon="left" /> - 每次運作消耗 1 個紅石。
1. <ItemLink id="minecraft:netherrack" showIcon="left" /> - 每次運作消耗 1 個螢光石。
1. <ItemLink id="thaumicbases:genLeaves:2" showIcon="left" /> - 每次運作有 10% 機率消耗樹葉。
1. <ItemLink id="thaumicbases:genLeaves:3" showIcon="left" /> - 每次運作有 10% 機率消耗樹葉。

## 參考資料

- [GTNH Wiki：工業碎石機](https://wiki.gtnewhorizons.com/wiki/Boldarnator)