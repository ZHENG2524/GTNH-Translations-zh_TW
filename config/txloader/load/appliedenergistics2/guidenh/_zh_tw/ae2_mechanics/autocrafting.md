---
navigation:
  parent: /ae2_mechanics_index.md
  title: 自動合成
  icon: appliedenergistics2:item.ItemEncodedPattern
---

# 自動合成

### 來個大的

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/structures/autocraft_setup_greebles.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

自動合成是AE2的基礎功能之一。不需再像某些*庸人*一樣疲於手工合成正確數量的子材料，你可以讓ME系統為你合成。或是自動合成並輸出到其他地方。還可透過智慧的<a title="譯註：湧現（Emergence），指多個個體間的相互作用遵循簡單的規則，而它們所組成的系統擁有了個體不具備的特性，這種特性僅存在於系統的層面。">湧現</a>行為在庫存中自動維持一定數量的物品。它對流體也有效；假如安裝有某些相容更多材料類型的附屬，如神秘時代（Thaumcraft）的源質，則也對那些類型有效。確實非常不錯。 

這個話題相當複雜，所以閒話少說，馬上開始學習吧。

自動合成設施由3部分組成：
- 傳送合成請求的事物
- 合成CPU
- <ItemLink id="appliedenergistics2:tile.BlockInterface" />

具體過程如下：

1.  某物發出一份合成請求。可以是你在終端中點選某些可自動合成的事物，也可以是裝有合成卡的輸出匯流排或介面請求其設定輸出或儲存的物品。

*   （**重要：**使用綁定在「選取方塊」（通常是滑鼠中鍵）的按鍵以請求合成庫存中已有的事物，可能與物品欄整理模組衝突）

2.  ME系統計算請求所需的材料和前置合成步驟，並將材料儲存在所選合成CPU中。

3.  裝有相關[樣板](../items_blocks/patterns.md)的<ItemLink id="appliedenergistics2:tile.BlockInterface" />將樣板中需求的材料輸出至任意相鄰容器。
    如果是工作台配方（「合成配方」），輸出目標是<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />。
    如果不是工作台配方（「處理配方」），輸出目標是其他方塊、機器，或是複雜的紅石控制設施。

4.  所得產物透過某種方式送回系統，可以透過輸入匯流排、介面等。
    **注意，必須發生一次「物品輸入系統」事件，不能只將產物輸入接有<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />的箱子。**

5.  如果該合成過程是請求內另一合成過程的前置，則產物會存入該CPU供後續使用。

## 遞迴配方

自動合成演算法*無法*處理的事情之一是遞迴配方。例如，將紅石投入植物魔法（Botania）魔力池所致的、類似「1x 紅石粉 = 2x 紅石粉」的複製配方。不過，確實[有方法處理這些配方](../tricks_example/recursive_crafting_setup.md)。

# 樣板

<ItemImage id="appliedenergistics2:item.ItemEncodedPattern" scale="4" />

樣板可在<ItemLink id="appliedenergistics2:item.ItemMultiPart:340" />中以空白樣板製作而得。

有若干種不同的樣板，分別為不同處理方式設計：

*   <ItemLink id="appliedenergistics2:item.ItemEncodedPattern" />能編碼工作台的配方。可將此類樣板直接放入<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />以令其在收到材料時自動合成，但它們的主要用途是放在與分子裝配室相鄰的<ItemLink id="appliedenergistics2:tile.BlockInterface" />中。ME介面在此情況下有特殊行為，會將相關樣板和材料輸入相鄰裝配室。因為裝配室會將產物自動彈出到相鄰容器，相鄰放置的裝配室和ME介面就是自動化合成樣板所需的一切了。

***

*   <ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />則是自動合成的靈活性所在。它們是最通用的樣板類型，簡單來說，「如果ME介面將這些材料輸出到相鄰容器，則ME系統會在未來某時間點收到這些物品」。它們是配合幾乎所有其他模組機器（或者說熔爐類的機器）自動合成的方式。原因在於它們非常通用，且完全不關心輸出材料和輸入產物間發生了什麼。你大可做些古怪透頂的事，比如將材料輸入一整條複雜工廠產線進行分揀，再從無限生產的農場中運出其他材料，列印出一整篇《蜜蜂總動員》的劇本；只要ME系統能拿到樣板指明的產物，它就完全不會關心這些。實際上，它甚至不會關心材料和產物之間有沒有聯絡。你可以告訴系統「1x 櫻花木板 = 1x 地獄之星」，然後讓凋零農場每接收到一個櫻花木板時殺一隻凋零即可，完全不會出任何問題。

原始碼還註冊了<ItemLink id="appliedenergistics2:item.ItemTunnelPattern" />，它是處理樣板的隧道變體，僅在隧道樣板設施中使用。

多個擁有相同樣板的<ItemLink id="appliedenergistics2:tile.BlockInterface" />會並行工作；並且，還可以設定諸如「8x 圓石 = 8x 石頭」的配方，而非「1x 圓石 = 1x 石頭」：ME介面每次執行都會向燒煉設施輸入8個圓石而非每次1個。

連接[樣板最佳化矩陣](../items_blocks/pattern_optimization_matrix.md)後，合成確認介面可最佳化樣板中的批次數量；使用此功能前還需在介面中啟用「允許樣板最佳化」。

## 最為通用的「樣板」

還有一種比處理樣板更為「通用」的「樣板」種類。裝有合成卡的<ItemLink id="appliedenergistics2:item.ItemMultiPart:280" />可設定為發出紅石訊號以合成物品。這種「樣板」不會定義也不會關心合成材料。換言之，「如果在此標準發信器發出紅石訊號，則ME系統會在未來某時間點收到這些物品」。其通常用於啟用或禁用不需要輸入材料的無限農場，或是啟用處理遞迴配方（標準自動合成無法處理）的系統，例如「1x 圓石 = 2x 圓石」，如果有一臺能複製圓石的機器的話。

# 合成CPU

<GameScene zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/crafting_cpus.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

合成CPU管理合成請求與合成任務。它們會在執行多步驟合成任務時將中間產物存於自身，並影響合成任務的大小上限，某種程度上也會影響這些任務的完成速度。它們是多方塊結構，必須是長方體，且必須包含至少1個合成儲存器。

合成CPU的構成如下：

*   （必需）[合成儲存器](../items_blocks/crafting_cpu.md)，支援所有標準元件大小（1k、4k、16k、64k、256k）；它們會將與合成相關的材料和中間材料存於自身，因此處理所需材料更多的合成任務需要更大的或更多個合成儲存器
*   （可選）<ItemLink id="appliedenergistics2:tile.BlockAdvancedCraftingUnit" />，它們能讓系統從單個ME介面更迅速地傳送材料批次；比如說，可以讓ME介面同時將材料送至相鄰的六個裝配室，而非一次一個
*   （可選）<ItemLink id="appliedenergistics2:tile.BlockCraftingMonitor" />，它們會顯示CPU當前正在處理的任務；可用<ItemLink id="appliedenergistics2:item.ToolColorApplicator" />染色
*   （可選）<ItemLink id="appliedenergistics2:tile.BlockCraftingUnit" />，它們僅用於填上空隙，以使得CPU的形狀為長方體

每個合成CPU能處理1個合成請求或任務，因此如果需要同時合成運算處理器和256個平滑石頭，就需要有2個CPU多方塊結構。

它們可設定為僅接受玩家請求、僅接受自動化系統（輸出匯流排與介面）請求，或兩者均接受。

# ME介面

<Row>
<BlockImage id="appliedenergistics2:tile.BlockInterface" scale="4" />

<BlockImage id="appliedenergistics2:tile.BlockInterface" meta="0" nbt='{LOCK_CRAFTING_MODE:"NONE",orientation_up:"DOWN",BLOCK:"NO",PATTERN_OPTIMIZATION:"YES",waitingToSend:[],priority:0,orientation_forward:"SOUTH",INSERTION_MODE:"DEFAULT",inv:{item0:{},item2:{},item1:{},item8:{},item7:{},item4:{},item3:{},item6:{},item5:{}},proxy:{p:0,g:457L,k:-1L},ADVANCED_BLOCKING_MODE:"DEFAULT",id:"BlockInterface",pointAt:1,SMART_BLOCK:"NO",FUZZY_MODE:"IGNORE_ALL",INTERFACE_TERMINAL:"YES"}' />

<GameScene zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/cable_interface.snbt" />
</GameScene>
</Row>

<ItemLink id="appliedenergistics2:tile.BlockInterface" />是自動合成系統與世界互動的基礎方式。它們會將[樣板](../items_blocks/patterns.md)指明的材料輸出至相鄰容器，並且也可向其輸入物品以輸入網路。通常可將機器的產物傳輸給附近的ME介面（一般就是輸出材料的那個）以節省頻道，而非讓<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />提取產物。

需要注意，它們會直接從合成CPU中的[合成儲存器](../items_blocks/crafting_cpu.md#合成儲存器)中輸出物品；因此，ME介面本身並不儲存物品，也就不能直接從此抽取物品：需要將物品輸出至另一個容器（比如木桶），再從那裡抽取才行。

此外，介面會同時輸出整份材料，不會輸出半份。這一特性非常有用。

ME介面和ME介面之間有一特殊互動效果⸺[子網路](subnetworks.md)：如果介面未經修改（請求槽內無內容），則ME介面會跳過這個介面，直接輸出到該子網路的[儲存模組](import_export_storage.md)，而非輸出到介面的儲存槽；更重要的是，只要對應的儲存模組沒有足夠的空間，下一批物品就不會輸出。

允許存在多個擁有相同樣板的ME介面，它們會並行工作。

ME介面會嘗試在其所有面輪詢材料批次，從而並行使用所有相鄰的機器。

## 變種

當前版本的介面沒有新版ME介面的普通、方向和面板三種形態。介面本體可以從各面連接網路並收發物品；扁平介面是線纜子部件，可在同一線纜上緊湊放置多個，但正面不提供網路連接。普通介面和扁平介面可在合成方格中轉換。

## 設定

ME介面有多種模式：

*   **阻擋模式**能在機器中已有材料時阻止介面輸出新批次
*   **鎖定合成**能在多種紅石訊號狀況下鎖定介面，也可在前一批材料的合成產物未返回該介面前將其鎖定
*   介面可在<ItemLink id="appliedenergistics2:item.ItemMultiPart:480" />上顯示或隱藏

## 優先順序

可點選GUI右上角扳手以設定優先順序。有多個[樣板](../items_blocks/patterns.md)對應同一物品時，在高優先順序介面中的樣板會先於低優先順序介面中樣板使用，除非網路無法向高優先順序樣板供給所需材料。

# 分子裝配室

<BlockImage id="appliedenergistics2:tile.BlockMolecularAssembler" scale="4" />

<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />會接收輸入其中的物品並執行相鄰<ItemLink id="appliedenergistics2:tile.BlockInterface" />設定的操作，或執行其中<ItemLink id="appliedenergistics2:item.ItemEncodedPattern" />設定的操作，並將產物輸出到相鄰容器。

它們的主要用途是放在<ItemLink id="appliedenergistics2:tile.BlockInterface" />的相鄰位置。ME介面在此情況下有特殊行為，會將相關樣板和材料輸入相鄰裝配室。因為裝配室會將產物自動彈出到相鄰容器（也即彈出到ME介面的返回欄內），相鄰放置的裝配室和ME介面就是自動化合成樣板所需的一切了。

<GameScene zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/assembler_tower.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>