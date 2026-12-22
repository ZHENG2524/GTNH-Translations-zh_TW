---
item_ids:
  - gregtech:gt.blockmachines:3011
quest_ids:
  - 3SzKMSj0StOAOzVmInDjZQ==
navigation:
  title: 大型啤酒釀造室
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:3011
  position: -3001
---
# 大型啤酒釀造室
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3011" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:3011" showIcon="left">大型啤酒釀造室（BBB）</ItemLink>是 HV 等級的多方塊機器，用於大規模釀造。BBB 是單方塊釀造室的直接升級版，速度為 150%，且每個電壓等級支援 4 並行。BBB 主要用於為[<ItemLink id="gregtech:gt.blockmachines:12712" showIcon="left" />](./bacterial_vat.md)生產生物質和細菌。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | HV |
| 結構尺寸（長×寬×高） | 3x3x5 |
| 電力 | 普通 |
| 超頻 | 有損 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:3011" />

<RecipesFor id="gregtech:gt.blockcasings10:15" />

<RecipesFor id="gregtech:gt.blockframes:305" />

### 結構
BBB 沒有任意等級部件。玻璃可使用任意等級，不會影響機器執行。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉進行超頻/並行。

BBB 可以旋轉或翻轉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:3011" showIcon="left" /> | 1 個，正面中央，第 3 層 |
| <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> | 14-22 |
| <ItemLink id="gregtech:gt.blockframes:305" showIcon="left" /> | 4 個，第 1 層的每個角落 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 6 個 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 0 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:61" noTooltip />輸出倉 | 1 個以上，可替換任意 <ItemLink id="gregtech:gt.blockcasings10:15" showIcon="left" /> |

### 共用牆壁
BBB 的每一側都可以與其他機器共用牆壁，以節省機械方塊、框架、玻璃和匯流排/倉。

沒有配方耗電超過 1A，因此兩臺機器可以共用一個能源倉。

## 用途
BBB 可以以 150% 速度處理[釀造室](/singleblock/brewery.md)配方。

並行數每個電壓等級增加 4，如下表所示：

|  | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 並行數 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |
{: widths="60"}

即使單個能源倉可以向機器供應 2A，機器仍會按每個倉 1A 來處理配方。因此，單個提供 2A 的能源倉無法並行處理同等級配方。

## 參考資料
- [GTNH Wiki：大型啤酒釀造室](https://wiki.gtnewhorizons.com/wiki/Big_Barrel_Brewery)