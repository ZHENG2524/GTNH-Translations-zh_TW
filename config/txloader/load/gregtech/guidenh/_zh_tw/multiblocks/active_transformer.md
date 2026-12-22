---
item_ids:
  - gregtech:gt.blockmachines:15300
quest_ids:
  - AAAAAAAAAAAAAAAAAAAKqw==
  - AAAAAAAAAAAAAAAAAAAKqg==
navigation:
  title: 有源變壓器
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:15300
  position: -7001
---

# 有源變壓器

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15300" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15300" showIcon="left" />（AT）是 ZPM 等級的多方塊機器，可將任意電壓等級的電力轉換為其他任意電壓等級，且幾乎不受安培數吞吐量限制。

AT 是單方塊變壓器和降壓轉換器的直接升級版，支援多A倉、雷射能源倉/動力倉；無需建造新機器即可更改輸入/輸出電壓，並支援多個不同電壓的輸入/輸出。

唯一的缺點是所有流經機器的 EU 都會損失 0.004% 的電力。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | ZPM |
| 結構尺寸 | 3×3×3 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |


## 合成與建造

### 合成
<RecipesFor id="gregtech:gt.blockmachines:15300" handlerId="gt.recipe.assembler"/>

<RecipesFor id="tectech:gt.blockcasingsTT" handlerId="gt.recipe.assembler" />

AT 需要 1 個 <ItemLink id="gregtech:gt.blockcasings:15" showIcon="left" />（將滑鼠懸停在物品連結上時按 <KeyBind id="nei.options.keys.recipe.recipe" /> 可檢視其配方）。你可以使用符合當前超導等級的配方來合成。

### 結構
AT 可以朝任意方向旋轉，包括向上和向下。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15300" showIcon="left" /> | 1 個，正面中央，第 2 層。 |
| <ItemLink id="tectech:gt.blockcasingsTT" showIcon="left" /> | 5-24 |
| <ItemLink id="gregtech:gt.blockcasings:15" showIcon="left" /> | 1 個，結構中央。 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多安培或雷射型</Tooltip> | 1 個以上，任意機械方塊。 |
| <ItemImage id="gregtech:gt.blockmachines:31" noTooltip /><Tooltip label="Dynamo Hatch">可使用普通、多安培或雷射型</Tooltip> | 0 個以上，任意機械方塊。 |

### 共用牆壁

AT 的每一側都可以與其他機器共用牆壁，以節省機械方塊，甚至分配電力。在滿負荷吞吐時，共用同一個能源倉或雷射靶倉的 AT 會平均分配輸入 EU/t。如果其中一臺已滿或不再消耗電力，差額會分配給其餘 AT。

## 用途
AT 從能源倉接收電力，並透過動力倉輸出，類似 [<ItemLink id="gregtech:gt.blockmachines:13106" showIcon="left" />](./lapotronic_supercapacitor.md)。電壓和電流都無關緊要。

這意味著輸入/輸出電壓和電流完全由能源倉/動力倉的電壓和最大電流決定，不會 銷毀 多餘電力，也不會產生新電力。

由於 AT 可以有多個輸入和輸出，它可以將多個電源整合到一個單元中，也可以透過多個動力倉或雷射源倉將整合後的電力分配給多臺機器。

在 UHV+ 階段解鎖 <ItemLink id="gregtech:gt.blockmachines:15466" showIcon="left" /> 之前，AT 主要用於轉接雷射電力線路。

## 參考資料
- [GTNH Wiki：有源變壓器](https://wiki.gtnewhorizons.com/wiki/Active_Transformer)