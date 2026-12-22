---
item_ids:
  - gregtech:gt.blockmachines:15513
quest_ids:
  - AAAAAAAAAAAAAAAAAAAH9w==
navigation:
  title: 亞馬遜倉庫
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:15513
  position: -5001
---

# 亞馬遜倉庫
<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15513" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:15513" showIcon="left" />（AWD）是 IV 等級的多方塊機器，用於包裝和拆包各種物品。

AWD 是單方塊打包機和解包機的直接升級版，因為它可以處理這兩類配方，速度最高可達 900%，僅消耗正常所需 EU/t 的 75%，並且每個電壓等級支援 16 並行。

使用不同設計圖時，應在 AWD 上啟用輸入隔離。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | IV |
| 結構尺寸（長×寬×高） | 3x5x3 |
| 電力 | 普通 |
| 超頻 | 不完美 |
| 維護 | 需要維護 |
| 汙染 | 產生 40 gibbl/s 汙染，需要消音倉 |

## 合成與建造

### 合成

<RecipesFor id="gregtech:gt.blockmachines:15513" handlerBlacklist="codechicken.nei.recipe.ShapelessRecipeHandler" />

<RecipesFor id="miscutils:gtplusplus.blockcasings.3:9" />

<RecipesFor id="gregtech:gt.blockframes:32" 
handlerBlacklist="neicustomdiagram.diagramgroup.gregtech.materialtools, neicustomdiagram.diagramgroup.gregtech.materialparts" />

### 結構

AWD 有一個任意等級部件 - 物品管道方塊，它決定機器的速度加成。

玻璃可以是任意等級，不會影響機器執行。

AWD 可以旋轉或鏡像翻轉。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「item_pipe」和「glass」指定這些部件的等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:15513" showIcon="left" /> | 1 個，正面右側，第 2 層 |
| <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> | 4-15 |
| <ItemImage id="gregtech:gt.blockcasings11" /><Color id="blue">任意等級</Color>物品管道方塊 | 3 個 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 3 個 |
| <ItemLink id="gregtech:gt.blockframes:32" showIcon="left" /> | 2 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 1 個以上，可替換 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，可替換 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:91" noTooltip />消音倉 | 1 個以上，可替換 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個以上，可替換 <ItemLink id="miscutils:gtplusplus.blockcasings.3:9" showIcon="left" /> |

### 共用牆壁

AWD 除右側（控制器會擋住）外，每一側都可以與其他機器共用牆壁，以節省機械方塊、框架盒和匯流排/倉。沒有配方耗電超過 1A，因此兩臺機器可以共用一個能源倉。

## 用途

AWD 有以下兩種執行模式。可在控制器 GUI 中切換，也可手持螺絲刀右擊控制器切換。打包模式適用於處理[<ItemLink id="gregtech:gt.blockmachines:15563" showIcon="left" />](./electric_implosion_compressor.md)產生的小撮和小堆粉，以及製作廢料盒。解包模式則適合回收某些物品，例如舊款[<ItemLink id="gregtech:gt.blockmachines:13106" showIcon="left" />](./lapotronic_supercapacitor.md)電容器。

- 打包機 - **僅**執行打包配方。
- 解包機 - **僅**執行解包配方。

應在 AWD 上啟用輸入隔離<FloatingImage src="gregtech:textures/gui/overlay_button/input_separation_on.png" wrap="inline" x={0} y={0} w={16} h={16} scaleX={3.0} scaleY={3.0} />，以防不同輸入匯流排中的固體原料（包括設計圖）被用於同一配方。這樣一來，帶有多個輸入匯流排的單臺 AWD 就能同時支援多種不同設計圖。只要記得倉庫機械方塊數量不能低於最低要求。

### 物品管道方塊帶來的速度提升

AWD 可透過使用更高等級的物品管道方塊升級。各等級物品管道方塊提供的速度加成如下。

| 物品管道方塊 | 速度 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockcasings11" showIcon="left" /> | 200% |
| <ItemLink id="gregtech:gt.blockcasings11:1" showIcon="left" /> | 300% |
| <ItemLink id="gregtech:gt.blockcasings11:2" showIcon="left" /> | 400% |
| <ItemLink id="gregtech:gt.blockcasings11:3" showIcon="left" /> | 500% |
| <ItemLink id="gregtech:gt.blockcasings11:4" showIcon="left" /> | 600% |
| <ItemLink id="gregtech:gt.blockcasings11:5" showIcon="left" /> | 700% |
| <ItemLink id="gregtech:gt.blockcasings11:6" showIcon="left" /> | 800% |
| <ItemLink id="gregtech:gt.blockcasings11:7" showIcon="left" /> | 900% |

## 參考資料

- [GTNH Wiki：亞馬遜倉庫](https://wiki.gtnewhorizons.com/wiki/Amazon_Warehousing_Depot)