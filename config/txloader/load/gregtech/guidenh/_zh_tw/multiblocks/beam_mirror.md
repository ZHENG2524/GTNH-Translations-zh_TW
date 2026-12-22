---
item_ids:
  - gregtech:gt.blockmachines:3016
quest_ids:
  - _xupoCqbT52qN_3zQonWNg==
navigation:
  title: 束流反射鏡
  parent: ./large_hadron_collider.md
  icon: gregtech:gt.blockmachines:3016
  position: -8001
---
# 束流反射鏡
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3016" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" />是 UV 等級的多方塊機器，可將粒子束彎折 90° 或 180°。

束流反射鏡僅支援一個束流輸入倉和一個束流輸出倉，但執行無需電力或維護。粒子束透過機器時也不會受到任何減益或損失任何屬性。

束流反射鏡完全可選，但可輔助[束流線](./beam_line.md)和/或[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)。請檢視[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)和[<ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" />](./beam_stabilizer.md)，在[<ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" />](./beam_crafter.md)處理配方前調整粒子束。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UV |
| 結構尺寸（長×寬×高） | 5x3x5（90°） |
| ^^ | 5x3x6（180°） |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:3016" />

<RecipesFor id="gregtech:gt.blockcasings3:10" />

<RecipesFor id="gtnhlanth:casing.shielded_accelerator" handlerBlacklist="bq_quest" />

### 結構
束流反射鏡沒有任意等級部件。

玻璃可以是任意等級，不會影響機器執行。

束流反射鏡可以旋轉或翻轉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級，透過投影器堆疊數量指定角度（1 為 90°，2 為 180°）。

<ContentTabs>
  <Tab title="90° 結構">
  | 部件 | 數量與位置 |
  | --- | --- |
  | <ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" /> | 1 個，正面底部中央 |
  | <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> | 31 |
  | <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 9 個，覆蓋機器兩端 |
  | <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 5 個 |
  | <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" /> | 1 個，控制器上方 |
  | <ItemImage id="gregtech:gt.blockmachines:10504" noTooltip /><Tooltip label="束流輸出倉">普通/過濾型均可</Tooltip> | 1 個，位於控制器對側頂部，旋轉方向須使背面朝向玻璃 |
  </Tab>

  <Tab title="180° 結構">
  | 部件 | 數量與位置 |
  | --- | --- |
  | <ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" /> | 1 個，正面底部中央 |
  | <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> | 52 |
  | <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 9 個，覆蓋機器兩端 |
  | <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 8 個 |
  | <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" /> | 1 個，控制器上方 |
  | <ItemImage id="gregtech:gt.blockmachines:10504" noTooltip /><Tooltip label="束流輸出倉">普通/過濾型均可</Tooltip> | 1 個，位於控制器對側頂部，旋轉方向須使背面朝向玻璃 |
  </Tab>
</ContentTabs>


### 共用牆壁

束流反射鏡的每一側都可以與其他機器共用牆壁，以節省機械方塊。共用[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)的輸出端很有用，因為束流輸出倉彼此距離很近。

## 參考資料

- [GTNH Wiki：束流反射鏡](https://wiki.gtnewhorizons.com/wiki/Beam_Mirror)