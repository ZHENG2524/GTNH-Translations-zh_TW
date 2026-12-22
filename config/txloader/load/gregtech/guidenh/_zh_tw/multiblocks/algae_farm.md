---
item_ids:
  - gregtech:gt.blockmachines:15545
quest_ids:
  - Ds_ok-hRS2ODJNs3LUP9kw==
navigation:
  title: 藻類農場
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:15545
  position: -2001
---

# 藻類農場

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15545" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15545" showIcon="left" />是 MV 等級的多方塊機器，用於培育不同種類的藻類。藻類農場執行時除電力外無需其他輸入，也不會產生汙染。藻類的種類和數量取決於能源倉等級；輸入 GT++ 堆肥可使其提升一個等級。藻類主要用作[<ItemLink id="gregtech:gt.blockmachines:998" showIcon="left" />](./exxonmobil_chemical_plant.md)的可再生原料。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | MV |
| 結構尺寸（長×寬×高） | 10x3x6 |
| 電力 | 普通 |
| 超頻 | 獨特 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

### 合成

<RecipesFor id="gregtech:gt.blockmachines:15545" handlerId="gt.recipe.assembler" />

<RecipesFor id="gregtech:gt.blockcasings12:15" />

<RecipesFor 
  id="gregtech:gt.blockframes:306" 
  handlerBlacklist="neicustomdiagram.diagramgroup.gregtech.materialtools, neicustomdiagram.diagramgroup.gregtech.materialparts" />

<RecipesFor id="gregtech:gt.blockcasings3:11" />

### 結構

藻類農場有一個任意等級部件。玻璃決定能源倉的最高等級；UMV 等級玻璃不受任何限制。

藻類農場無法旋轉。

匯流排/倉可以替換結構任意位置的藻類機械方塊。

不支援多A能源倉和雷射能源倉，且只能安裝一個普通能源倉。

水僅用於啟動機器時的一次性灌注，可透過儲液倉或輸入倉注入結構。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15545" showIcon="left" /> | 1 個，正面中央，第 3 層 |
| <ItemImage id="bartworks:BW_TieredGlass" /><Color id="blue">任意等級</Color>玻璃 | 64 個 |
| <ItemLink id="gregtech:gt.blockcasings12:15" showIcon="left" /> | 20-25 |
| <ItemLink id="gregtech:gt.blockframes:306" showIcon="left" /> | 6 |
| <ItemLink id="gregtech:gt.blockcasings3:11" showIcon="left" /> | 5 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉，等級受玻璃限制</Tooltip> | 1 個，任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個，任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 0 個以上，任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個以上，任意機械方塊 |

### 共用牆壁

藻類農場的每一側都可以與其他機器共用牆壁，以節省機械方塊、玻璃和匯流排/倉。任何配方耗電都不超過 1A，因此兩臺機器可以共用一個能源倉。

## 用途

每次運作的時長以及藻類種類/數量取決於能源倉等級，如下表所示。許多產物並非必定產出，而是有 90% 的機率產出。例如，HV 藻類農場必定產出 1 個褐藻生物質，並有 90% 機率額外產出 4 個，總計每次 5 個，平均每秒產出 0.066 個。

請注意，LuV 及以上等級的產量提升幅度更大。配方時長每升一級減半，而非減少 10 秒，因此藻類平均產量大幅提高。最後一個等級目前無法獲得，因為 UXV 以上沒有可合成的能源倉。

可以選擇透過輸入匯流排提供 GT++ 堆肥，使機器等級提升一級。例如，MV 藻類農場可以產出原本無法生產的褐藻生物質，配方時長也會從 80 秒縮短至 70 秒。每次運作所需堆肥量隨等級翻倍，最多為 64。

下表列出了各等級的配方時間、升級所需堆肥量以及每秒平均藻類產量。

| 電壓 | 配方時間 | 所需堆肥 | <ItemImage id="miscutils:item.BasicAgrichemItem" />藻類生物質 | <ItemImage id="miscutils:item.BasicAgrichemItem:1" />綠藻生物質 | <ItemImage id="miscutils:item.BasicAgrichemItem:2" />褐藻生物質 | <ItemImage id="miscutils:item.BasicAgrichemItem:3" />金褐藻生物質 | <ItemImage id="miscutils:item.BasicAgrichemItem:4" />紅藻生物質 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ULV | 100.0s | 1 | 0.060 /s | 0.018 /s | - | - | - |
| LV | 90.0s | 1 | 0.111 /s | 0.082 /s | - | - | - |
| MV | 80.0s | 2 | 0.125 /s | 0.245 /s | - | - | - |
| HV | 70.0s | 4 | 0.143 /s | 0.337 /s | 0.066 /s | - | - |
| EV | 60.0s | 8 | 0.167 /s | 0.393 /s | 0.160 /s | 0.060 /s | - |
| IV | 50.0s | 16 | 0.200 /s | 0.472 /s | 0.272 /s | 0.112 /s | 0.072 /s |
| LuV | 25.6s | 32 | 0.391 /s | 1.078 /s | 0.648 /s | 0.453 /s | 0.539 /s |
| ZPM | 12.8s | 64 | 0.781 /s | 2.781 /s | 1.766 /s | 1.219 /s | 1.234 /s |
| UV | 6.40s | 64 | 1.563 /s | 7.438 /s | 4.938 /s | 3.375 /s | 2.938 /s |
| UHV | 3.20s | 64 | 3.125 /s | 19.88 /s | 13.63 /s | 9.250 /s | 7.125 /s |
| UEV | 1.60s | 64 | 6.250 /s | 52.25 /s | 36.63 /s | 24.75 /s | 17.38 /s |
| UIV | 0.80s | 64 | 12.50 /s | 134.5 /s | 95.75 /s | 64.50 /s | 42.25 /s |
| UMV | 0.40s | 64 | 25.00 /s | 339.0 /s | 244.0 /s | 164.0 /s | 102.0 /s |
| UXV | 0.20s | 64 | 50.00 /s | 838.0 /s | 608.0 /s | 408.0 /s | 244.0 /s |
| MAX | 0.10s | 64 | 100.0 /s | 2,036 /s | 1,486 /s | 996.0 /s | 578.0 /s |
| MAX+ | 0.05s | 64 | 200.0 /s | 4,872 /s | 3,572 /s | 2,392 /s | 1,356 /s |

藻類主要在[<ItemLink id="gregtech:gt.blockmachines:998" showIcon="left" />](./exxonmobil_chemical_plant.md)中用作甲烷、硫酸、乙烯和氨的可再生替代原料。褐藻生物質還可用於製作冶煉 MAR-Ce-M200 錠所需的氯化鋰，紅藻生物質則用於製作海晶碎片。

## 參考資料

- [GTNH Wiki：藻類農場](https://wiki.gtnewhorizons.com/wiki/Algae_Farm)