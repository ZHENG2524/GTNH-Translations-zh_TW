---
item_ids:
  - gregtech:gt.blockmachines:3018
quest_ids:
  - RLJR8nFySzSaZLeCRsabDg==
navigation:
  title: 束流穩定器
  parent: ./large_hadron_collider.md
  icon: gregtech:gt.blockmachines:3018
  position: -8001
---
# 束流穩定器
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3018" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" />是 UV 等級的多方塊機器，可臨時快取粒子束，並按自定義通量重新釋放。束流穩定器執行無需電力或維護；粒子束通過時不會受到懲罰，也不會損失能量/聚焦度。只有通量會降低為控制器 GUI 中設定的數值，但不會有任何損失。

束流穩定器完全可選，但可輔助[束流線](./beam_line.md)和/或[<ItemLink id="gregtech:gt.blockmachines:3013" showIcon="left" />](./large_hadron_collider.md)。在[<ItemLink id="gregtech:gt.blockmachines:3015" showIcon="left" />](./beam_crafter.md)處理配方前，也可以使用[<ItemLink id="gregtech:gt.blockmachines:3016" showIcon="left" />](./beam_mirror.md)和[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | UV |
| 結構尺寸（長×寬×高） | 11x7x7 |
| 電力 | 無 |
| 超頻 | 無 |
| 維護 | 無需維護 |
| 汙染 | 不產生汙染 |

## 合成與建造
### 合成
<RecipesFor id="gregtech:gt.blockmachines:3018" handlerBlacklist="gt.recipe.researchStation" />

<RecipesFor id="gregtech:gt.blockcasings3:10" />

<RecipesFor id="gtnhlanth:casing.shielded_accelerator" handlerBlacklist="bq_quest" />

### 結構

束流穩定器沒有任意等級部件。玻璃可使用任意等級，不會影響機器執行。

束流穩定器可以旋轉或翻轉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:3018" showIcon="left" /> | 1 個，正面中央，第 3 層 |
| <ItemLink id="gtnhlanth:casing.shielded_accelerator" showIcon="left" /> | 95 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 15 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 9 個 |
| <ItemLink id="gregtech:gt.blockmachines:10503" showIcon="left" /> | 1 個，控制器上方 |
| <ItemLink id="gregtech:gt.blockmachines:10504" showIcon="left" /> | 1 個，控制器對側中央 |

### 共用牆壁
束流穩定器的每一側都可以與其他機器共用牆壁，以節省機械方塊。但由於位置限制，束流輸入倉和束流輸出倉無法共用。

## 用途
束流穩定器會臨時快取粒子束，並按自定義通量重新釋放。執行無需電力或維護，除非手動禁用，否則不會停機。粒子束通過時不會受到懲罰，也不會損失能量/聚焦度。只有通量會降低為控制器 GUI 中設定的數值，但不會有任何損失。例如，通量為 100 的電子束進入目標通量為 40 的束流穩定器後，機器先輸出兩束通量為 40 的粒子束，再輸出一束通量為 20 的粒子束。

快取容量最高為 100k 個粒子，並會忽略粒子類型、能量或聚焦度不同的粒子束。唯一可能不同的屬性是輸入束流通量，因此束流穩定器可以使用[<ItemLink id="gregtech:gt.blockmachines:3017" showIcon="left" />](./beam_splitter.md)在粒子束進入機器前進行過濾。機器禁用時，粒子不會加入或移出快取。

## 參考資料
- [GTNH Wiki：束流穩定器](https://wiki.gtnewhorizons.com/wiki/Beam_Stabilizer)