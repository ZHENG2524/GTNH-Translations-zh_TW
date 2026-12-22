---
item_ids:
  - gregtech:gt.blockmachines:1170
quest_ids:
  - AAAAAAAAAAAAAAAAAAAFhA==
navigation:
  title: 裝配線
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:1170
  position: -5001
---

# 裝配線

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:1170" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" />（裝配線，簡稱 AL）是 IV 等級的多方塊機器，用於合成 LuV 及以上等級的元件。

該機器由一系列片構成，必須按照 NEI 中顯示的準確順序輸入原料。

配方也不會自動識別，必須透過 <ItemLink id="gregtech:gt.metaitem.01:32708" showIcon="left" /> 明確共享給 AL。這與玩家此前遇到的多方塊機器都不同，因此自動化需要更高階的技巧。普通組裝機配方請參見[<ItemLink id="gregtech:gt.blockmachines:32018" showIcon="left" />](./precise_auto_assembler_mt_3662.md)或[<ItemLink id="gregtech:gt.blockmachines:876" showIcon="left" />](./large_scale_auto_assembler_v101.md)。

通常，擁有並行處理能力且支援多A能源倉和雷射能源倉的[<ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" />](./advanced_assembly_line.md)會取代 AL；但 AL 可以升壓，因此 AAL 無法完全取代 AL，因為 AAL 不能升壓。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | IV |
| 結構尺寸（長×寬×高） | 3×5–16×4 |
| 電力 | 普通 |
| 超頻 | 有損 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

### 合成
<RecipesFor id="gregtech:gt.blockmachines:1170" handlerBlacklist="gt.recipe.scanner" />

<RecipesFor id="gregtech:gt.blockcasings3:10" />

<RecipesFor id="gregtech:gt.blockcasings2" handlerBlacklist="codechicken.nei.recipe.ShapelessRecipeHandler" />

<RecipesFor id="gregtech:gt.blockcasings2:5" />

<RecipesFor id="gregtech:gt.blockcasings2:9" />

### 結構

AL 由一系列片組成，每片底部中央都有一個輸入匯流排，用於放置一種獨特原料。因此，所需總片數取決於配方中的原料總數。例如，LuV 電動馬達有五種固體原料，因此需要五片才能合成。原料插入順序與 NEI 中的順序相同。

AL 可以旋轉和鏡像翻轉，控制器所在位置即為第一片。

玻璃可以是任意等級，不會影響機器執行。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉進行超頻。AL 只能跳一級（例如，IV 能源倉最高可執行 LuV 配方）。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級、透過「length」指定片數 $$(\text{Slices} = \text{Length} + 4)$$。

輸入匯流排可以是任意等級，但建議使用 <ItemLink id="gregtech:gt.blockmachines:70" showIcon="left" />，因為其容量有限（1 個槽位），非常適合自動化。

設定為自動拉取的 <ItemLink id="gregtech:gt.blockmachines:2711" showIcon="left" /> 和共享輸入匯流排，若在每片中提供了不止一種物品，均<Color id="red">**無法**</Color>正常工作。

達到最大長度時，應將輸出匯流排放在最後一片第 1 層的位置，替換一個脫氧鋼機械方塊，而非替換最後一個輸入匯流排。

只需要四個輸入倉，因為沒有配方會使用超過四種流體；<ItemImage id="gregtech:gt.blockmachines:200" noTooltip />四重輸入倉<Color id="red">**無法**</Color>正常工作，但必要時輸入倉之間可以留空位。

#### 基礎結構（最低要求）
| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:1170" showIcon="left" /> | 第一片，第 3 層 |
| <ItemImage id="bartworks:BW_TieredGlass" />任意等級玻璃 | 10 個，第 2 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings3:10" showIcon="left" /> | 8 個，第 3 層兩側 |
| <ItemLink id="gregtech:gt.blockcasings2" showIcon="left" /> | 0-12 個，第 1 層兩側及第 4 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:5" showIcon="left" /> | 5 個，第 2 層中央 |
| <ItemLink id="gregtech:gt.blockcasings2:9" showIcon="left" /> | 5 個，第 3 層中央 |
| <ItemImage id="gregtech:gt.blockmachines:145" noTooltip />資料存取倉 | 1 個，位於第 3 層任意一側，但<Color id="red">**不得**</Color>位於第一片 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 1 個以上，任意第 4 層機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，任意第 1 層側面機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 5 個，第 1 層中央 |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，任意第 1 層側面機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 1 個，最後一片第 1 層的側面機械方塊 |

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
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 0 個以上，任意第 4 層機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個，第 1 層中央 |

請注意，延長 AL 的片時，必須將<ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排移至最後一片。

### 共用牆壁

AL 的每一側都可以與其他機器共用牆壁，以節省機械方塊、玻璃和匯流排/倉，包括輸入倉、維護倉、資料存取倉和輸出匯流排。共用資料存取倉尤其有助於節省 TPS，並減少所需的快閃記憶體數量。

## 用途

### 掃描配方

僅將配方原料按正確順序放入 AL 並不足以讓機器開始執行。必須透過 <ItemLink id="gregtech:gt.metaitem.01:32708" showIcon="left" /> 將配方明確共享給 AL；該物品需在單方塊掃描器中掃描所需資訊。

例如，要掃描<ItemLink id="gregtech:gt.metaitem.01:32606" showIcon="left" />配方，可將一個 IV 電動馬達和快閃記憶體放入掃描機，如下方配方所示。產物是專用於 LuV 電動馬達的快閃記憶體，應放入 AL 的資料存取倉。IV 電動馬達會在過程中消耗。所有快閃記憶體配方及其掃描所需物品都可在 NEI 中檢視。請注意，GTNH 更新可能會更改配方，玩家需要相應更新快閃記憶體。

<Recipe id="gregtech:gt.metaitem.01:32606" handlerId="gt.recipe.scanner" /> 

遊戲後期，掃描器將被[<ItemLink id="gregtech:gt.blockmachines:15331" showIcon="left" />](./research_station.md)和[<ItemLink id="gregtech:gt.blockmachines:15311" showIcon="left" />](./quantum_computer.md)取代。這兩種多方塊機器需要配合使用，才能解鎖 GTNH 中一些最先進物品的配方。

### 資料存取倉
資料存取倉有以下四種類型。每臺 AL 只能安裝一個，但可供多臺機器安全共用。

- <ItemLink id="gregtech:gt.blockmachines:145" showIcon="left" /> - 最多存放四根快閃記憶體
- <ItemLink id="gregtech:gt.blockmachines:146" showIcon="left" /> - 最多存放十六根快閃記憶體
- <ItemLink id="gregtech:gt.blockmachines:147" showIcon="left" /> - 最多存放十六根快閃記憶體，並允許輸入/輸出快閃記憶體
- <ItemLink id="gregtech:gt.blockmachines:15442" showIcon="left" /> - 從[<ItemLink id="gregtech:gt.blockmachines:15313" showIcon="left" />](./data_bank.md)讀取任意數量的快閃記憶體

### 故障排查

1. **未找到可用合成表。**此錯誤可能由多種原因導致，例如缺少物品/流體、原料順序錯誤、輸出匯流排不止一個等。請檢查所有物品是否都放在正確的輸入匯流排/倉中。
1. **未找到快閃記憶體。**控制器找不到任何快閃記憶體。資料存取倉可能是空的，或快閃記憶體尚未掃描配方。按住 Shift 可檢視快閃記憶體掃描的物品，類似 AE2 樣板。
1. **配方不斷重疊。**你可能忘了插入阻擋卡，或未在儲存樣板的介面上啟用阻擋模式。

## 參考資料

- [GTNH Wiki：裝配線](https://wiki.gtnewhorizons.com/wiki/Assembly_Line)