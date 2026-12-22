---
navigation:
  parent: /items_blocks_index.md
  title: 終端
  icon: appliedenergistics2:item.ItemMultiPart:380
categories:
- devices
item_ids:
- appliedenergistics2:item.ItemMultiPart:380
- appliedenergistics2:item.ItemMultiPart:370
- appliedenergistics2:item.ItemMultiPart:360
- appliedenergistics2:item.ItemMultiPart:340
- appliedenergistics2:item.ItemMultiPart:500
- appliedenergistics2:item.ItemMultiPart:480
- ae2fc:part_level_terminal
- thaumicenergistics:part.base:4632:5
---

# 終端

<GameScene zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/terminals.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<ItemLink id="appliedenergistics2:tile.BlockInterface" />、<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />和<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />等是AE2網路與世界互動的基礎方式，終端則是AE2網路與*你*互動的基礎方式。終端有多種功能各異的變種。

終端會繼承支援其的[線纜](cables.md)的顏色。

它們是[線纜子部件](../ae2_mechanics/cables_subparts.md)。

## 終端的放置

終端通常是最先放置的[子部件](../ae2_mechanics/cables_subparts.md)，因此出現放置問題或反著放置等都是正常現象。應當做和不應當做的事見下方範例：

<GameScene width="350" height="250" zoom="6" showBackground={false}>
  <ImportStructure src="../assets/structures/terminal_placement.snbt" />
  <IsometricCamera yaw="195" pitch="30" />

  <LineAnnotation color="#ff3333" from="2.5 .5 .5" to="4.5 2.5 .5" alwaysOnTop={true} thickness="1"/>
  <LineAnnotation color="#ff3333" from="2.5 2.5 .5" to="4.5 .5 .5" alwaysOnTop={true} thickness="1"/>

  <LineAnnotation color="#33ff33" from="-.5 2.5 .5" to="1 .5 .5" alwaysOnTop={true} thickness="1"/>
  <LineAnnotation color="#33ff33" from="1 .5 .5" to="1.5 1 .5" alwaysOnTop={true} thickness="1"/>
</GameScene>

終端和能源接收器都還在，但終端的方向正確且網路連接正確，整體的空間佔用也更優。

<a name="terminal-ui"></a>

# 終端搜尋

搜尋框接受正規表示式，因此可以輸入「gtceu:.*ore」以搜尋所有格雷科技（Gregtech）的礦石。正規表示式的學習則留給讀者作為練習。

# 終端

<ItemImage id="appliedenergistics2:item.ItemMultiPart:380" scale="4" />

基礎終端，使你能存取[網路儲存](../ae2_mechanics/import_export_storage.md)的內容，也可向[自動合成](../ae2_mechanics/autocrafting.md)設施傳送請求。

## 介面

基礎終端的UI分為若干部分。

中間部分為網路儲存，可向其中存入或從中取出物品。此部分支援若干滑鼠/鍵盤快捷鍵：

*   左擊拿出一組，右擊拿出半組
*   如果某物品或流體等允許[自動合成](../ae2_mechanics/autocrafting.md)，綁定至「選取方塊」的按鍵（通常是滑鼠中鍵）會喚起設定自動合成數量的UI。也可輸入諸如`3*64/2`的公式，還可輸入`=32`以補齊網路儲存中距32個物品缺少的數量
*   按住Shift會將所展示物品固定，防止其在數量變動或物品進入系統時重新組織
*   手持桶或其他流體容器右擊可存入流體，以空流體容器左擊終端內流體可將其取出

左側部分有如下設定按鈕：

*   按物品名稱、物品數量、模組等排序
*   瀏覽已儲存、可合成，或兩者均顯示
*   瀏覽物品、流體，或兩者均顯示
*   更改排序順序
*   開啟詳細終端設定視窗
*   更改終端UI的高度

右側部分是<ItemLink id="appliedenergistics2:item.ItemViewCell" />槽位。

中間部分的右上角（錘子圖示）會顯示[自動合成](../ae2_mechanics/autocrafting.md)狀態UI，允許檢視自動合成的進度和各個[合成CPU](crafting_cpu.md)的當前任務。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:380" />

<a name="crafting-terminal-ui"></a>

# 合成終端

<ItemImage id="appliedenergistics2:item.ItemMultiPart:360" scale="4" />

合成終端和普通終端比較相似，它們的UI區域與設定均相同，但合成終端新增了可自動從[網路儲存](../ae2_mechanics/import_export_storage.md)中補充的合成方格。按住Shift合成時要小心謹慎！

應當**儘快**將普通終端升級為合成終端。

## 介面

合成終端的UI與普通終端的相同，並在中間加入了合成方格。

新增了2個按鈕，可將合成方格內物品清空至網路儲存或物品欄。
## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:360" />

<a name="pattern-encoding-terminal-ui"></a>

# 樣板編碼終端

<ItemImage id="appliedenergistics2:item.ItemMultiPart:340" scale="4" />

樣板編碼終端和普通終端比較相似，它們的UI區域與設定均相同，但樣板編碼終端新增了[樣板](patterns.md)編碼介面。其和合成終端的UI外形較為相似，不過此處的合成方格並不能真正進行合成。

應當在擁有合成終端後再配一個樣板編碼終端。

## 介面

樣板編碼終端的UI與普通終端的相同，並在中間加入了[樣板](patterns.md)編碼介面。

樣板編碼介面分為若干區域：

*   可放入<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:52" />的槽位
*   用於編碼樣板的大箭頭
*   可放入經過編碼的樣板的槽位；在此處放入經過編碼的樣板以修改，按下「編碼」箭頭即可儲存
*   右側用於切換樣板類型的兩個選項欄：
    *   合成
    *   處理

中間的UI會根據所選編碼類型而變：

*   合成模式：
    *   左擊或從NEI拖曳以將材料加至配方；右擊以移除材料
    *   允許替代配方可支援類似任意木板合成木棍的配方；應當僅在絕對必要時才啟用
    *   流體替代允許使用儲存中的流體替代桶裝流體
    *   也可直接從NEI配方介面中編碼樣板

*   處理模式：
    * 左擊，右擊或從NEI拖曳以設定配方的輸入和輸出
    * 以桶、流體儲罐等流體容器右擊可將其中流體，而非將桶或儲罐物品本身設為原材料
    * 持有一組物品時，左擊放入整組，右擊放入一個物品；左擊已有的材料移除整組，右擊則減少一個；綁定至「選取方塊」的按鍵（通常是滑鼠中鍵）可精確設定物品或流體所需量
    * 輸出槽中有一個主產物槽和若干副產物槽，方便自動合成演算法獲取資訊
    * 輸入和輸出槽都可滾動，共有81個材料槽和26個副產物槽
    * 也可直接從NEI配方介面中編碼樣板

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:340" />

<a name="pattern-access-terminal-ui"></a>

# ME介面終端

<ItemImage id="appliedenergistics2:item.ItemMultiPart:480" scale="4" />

ME介面終端可以解決此類問題：在一整個緊湊的<ItemLink id="appliedenergistics2:tile.BlockInterface" />和<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />陣列中無法直接向ME介面放入樣板。此外，也可解決不想跑到基地其他位置放[樣板](patterns.md)的懶惰問題。ME介面終端允許存取網路中的所有ME介面。

## 介面

ME介面終端的UI和其他終端不同。

此UI有UI高度和顯示何種ME介面的設定。

終端中每一行都對應一個ME介面。

各ME介面會根據其連接的方塊以及名稱（鐵砧或<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:21" />（賦予）分類。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiPart:480" />