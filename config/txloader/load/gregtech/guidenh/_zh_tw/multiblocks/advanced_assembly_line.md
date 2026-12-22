---
item_ids:
  - gregtech:gt.blockmachines:13532
quest_ids:
  - ZIotzqvnRiKu1_1Hb9i1dg==
navigation:
  title: 進階裝配線
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:13532
  position: -5001
---

# 進階裝配線

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:13532" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" />（AAL）是 IV 等級的多方塊機器，透過物品流水線並行執行[<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />](./assembly_line.md)配方；原料按片逐批消耗，而非一次性全部消耗，類似真正的裝配線。因此，最大並行數取決於配方中的固體原料數量。

AAL 支援多A能源倉和雷射倉，可實現高強度超頻和大規模並行，但**無法**升壓，且比普通[<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />](./assembly_line.md)更難自動化，因此 AAL 專用於遊戲後期的大規模生產（如星門材料），而非前期發展。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | IV |
| 結構尺寸（長×寬×高） | 3x5-16x4 |
| 電力 | 允許使用任意倉，包括多A倉和雷射倉 |
| 超頻 | 獨特 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

### 合成
<RecipesFor id="gregtech:gt.blockmachines:13532" handlerId="gt.recipe.fakeAssemblylineProcess" />

<RecipesFor id="gregtech:gt.blockcasings3:10" />

<RecipesFor id="gregtech:gt.blockcasings2" handlerBlacklist="codechicken.nei.recipe.ShapelessRecipeHandler" />

<RecipesFor id="gregtech:gt.blockcasings2:5" />

<RecipesFor id="gregtech:gt.blockcasings2:9" />

### 結構
AAL 與[<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />](./assembly_line.md)唯一的結構差異在於控制器。

AAL 可以旋轉或翻轉。

玻璃可以是任意等級，不會影響機器執行。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構；使用子通道「glass」指定玻璃等級，使用子通道「length」指定片數 $$(\text{Slices} = \text{Length} + 4)$$

#### 基礎結構（最低要求）
| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" /> | 第一片，第 3 層 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 10 個，第 2 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 8 個，第 3 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings2" showIcon="left" /> | 0-12 個，第 1 層兩側及第 4 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:5" showIcon="left" /> | 5 個，第 2 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:9" showIcon="left" /> | 5 個，第 3 層中央 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">可使用普通、多A或雷射型</Tooltip> | 1 個以上，任意第 4 層機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，任意第 1 層側面機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:145" noTooltip />資料存取倉 | 1 個，位於第 3 層任意一側，但<Color id="red">**不得**</Color>位於第一片 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 5 個，第 1 層中央 |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，第 1 層任意側面機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個，最後一片的第 1 層任意位置 |

#### 每額外一片

<GameScene interactive={true} wrap="square" align="right" width="170" height="130">
  <Block id="gregtech:gt.blockmachines:71" />
  <Block id="gregtech:gt.blockcasings2" x="-1"/>
  <Block id="gregtech:gt.blockcasings2" x="1"/>
  <Block id="gregtech:gt.blockcasings2:5" y="1" />
  <Block id="gregtech:gt.blockglass1:10" y="1" x="-1" />
  <Block id="gregtech:gt.blockglass1:10" y="1" x="1" />
  <Block id="gregtech:gt.blockcasings2:9" y="2" />
  <Block id="gregtech:gt.blockcasings3:10" y="2" x="-1" />
  <Block id="gregtech:gt.blockcasings3:10" y="2" x="1" />
  <Block id="gregtech:gt.blockcasings2" y="3"/>
</GameScene>

每增加一片（長度 +1），都需要以下方塊：

| 部件 | 數量與位置 |
| --- | --- |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 2 個，第 2 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 2 個，第 3 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings2" showIcon="left" /> | 0-3 個，第 1 層兩側及第 4 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:5" showIcon="left" /> | 1 個，第 2 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:9" showIcon="left" /> | 1 個，第 3 層中央 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個，第 1 層中央 |

在任意一片中，<ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatches">可使用普通、多A或雷射型</Tooltip>可以替代第 4 層機械方塊；第 1 層的<ItemLink id="gregtech:gt.blockcasings2" showIcon="left" />可以替換為<ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉。

請注意，延長 AAL 的片時，必須將<ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排移至最後一片。

### 共用牆壁

AAL 的每一側都可以與其他機器共用牆壁，以節省機械方塊、玻璃和匯流排/倉，包括輸入倉、維護倉、資料存取倉和輸出匯流排。共用資料存取倉尤其有助於節省 TPS，並減少執行所需的[<ItemLink id="gregtech:gt.blockmachines:15313" showIcon="left" />](./data_bank.md)多方塊機器數量。

## 用途

<GameScene wrap="square" align="right" width="300" height="300">
  <ImportStructure src="/assets/structures/aal_operation_ponder.snbt" />
  <ImportPonder src="/assets/ponders/multiblocks/aal/aal_operation_ponder.json" />
</GameScene>

當匯流排/倉中的內容與已儲存的快閃記憶體匹配時，AAL 就會開始處理，類似普通的[<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />](./assembly_line.md)。每個配方都必須經過機器的 N 片，N 為固體原料數量。每片花費 $$\text{T} = (\text{base duration} / \text{N})$$ 秒處理其輸入匯流排中的一種物品，然後前往下一片處理下一種物品。如此重複，直到所有原料耗盡，最終產物送入輸出匯流排供取出。所有流體都會在處理開始時立即消耗。

第一道配方經過第一片後，AAL 就可以開始下一道配方，從而支援並行處理。這會形成錯開的處理節奏，使每片都能同時工作，前提是有足夠的資源。

如果下一片的輸入匯流排缺少所需物品，當前片就會進入**卡住**狀態，導致整臺機器停機，直到找到/補回缺失物品。控制器正面的狀態燈會變為橙色，表示機器已卡住。使用 WAILA 查詢具體問題位置。

右側示意圖展示了 AAL 如何逐片同時處理相同配方、機器為何會卡住，以及如何解決。

### 雷射超頻

AAL 的耗電量等於活動片數量乘以基礎 EU/t，類似並行處理。隨後 AAL 最多進行 N 次有損超頻，其中 N 為最低等級能源倉的電壓等級與配方電壓等級之差。

之後的超頻均為雷射超頻，耗電更多，且增長幅度比有損超頻更糟。第一次雷射超頻以 4.3 倍功耗實現 2 倍速度；此後每次超頻的功耗倍率增加 0.3，且可無限提升。

- 有損超頻 - 以 4.0 倍功耗實現 2 倍速度（2/4.0）。
- 第 1 次雷射超頻 - 以 4.3 倍功耗實現 2 倍速度（2/4.3）。
- 第 2 次雷射超頻 - 以 4.6 倍功耗實現 2 倍速度（2/4.6）。
- 第 3 次雷射超頻 - 以 4.9 倍功耗實現 2 倍速度（2/4.9）。

雷射超頻會增加功耗，因此升級能源倉不一定能讓機器超頻。實際效果取決於配方基礎 EU/t 和最大並行數。

以 UIV 力場發生器配方為例。最多可同時啟用 14 片，每個消耗 15/16A 的 UEV 電力，總計 13.1A。這意味著 16A 的 UEV 能源倉足以滿足配方基礎耗電，但無法提供任何雷射超頻。升級到 64A 能源倉後，可獲得一次雷射超頻，因為其電流大於 13.1 x 4.3 = 56.4A；但升級到 256A 能源倉**無法**獲得第二次雷射超頻，因為其電流低於 56.4 x 4.6 = 259A。下表列出指定雷射超頻次數所需的電流，適用於同等級配方（例如使用一個 UEV 雷射能源倉的 UEV 配方），耗電均為 15/16A。


| 片 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 64 | 256 | 1,024 | 4,096 | 16,384 | 65,536 | 1,048,576 | 4,194,304 | 
| 5 | 64 | 256 | 1,024 | 4,096 | 16,384 | 262,144 | 1,048,576 | 4,194,304 | 
| 6 | 64 | 256 | 1,024 | 4,096 | 16,384 | 262,144 | 1,048,576 | 4,194,304 |
| 7 | 64 | 256 | 1,024 | 4,096 | 65,536 | 262,144 | 1,048,576 | 4,194,304 | 
| 8 | 64 | 256 | 1,024 | 4,096 | 65,536 | 262,144 | 1,048,576 | 16,777,216 | 
| 9 | 64 | 256 | 1,024 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 | 
| 10 | 64 | 256 | 1,024 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 | 
| 11 | 64 | 256 | 1,024 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |
| 12 | 64 | 256 | 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |
| 13 | 64 | 256 | 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |
| 14 | 64 | 1,024 | 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |
| 15 | 64 | 1,024 | 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |
| 16 | 256 | 1,024 | 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 | 16,777,216 |


## 參考資料

- [GTNH Wiki：進階裝配線](https://wiki.gtnewhorizons.com/wiki/Advanced_Assembly_Line)