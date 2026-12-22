---
navigation:
  parent: /items_blocks_index.md
  title: ME箱子
  icon: appliedenergistics2:tile.BlockChest
categories:
- devices
item_ids:
- appliedenergistics2:tile.BlockChest
---

# ME箱子

<BlockImage id="appliedenergistics2:tile.BlockChest" meta="0" nbt='{inv:{item0:{},item1:{id:"appliedenergistics2:item.ItemBasicStorageCell.1k",Count:1b,tag:{ic:1L,it:1s,__guidenh_encoded_keys_v1:[0:{v:1L,k:"@0"},1:{v:{Craft:0b,Cnt:1L,id:"minecraft:stone",Count:0b,Damage:0s,Req:0L},k:"#0"}]},Damage:0s}},proxy:{p:0,g:341L,k:-1L},orientation_up:"UP",SORT_BY:"NAME",terminalSettings:[0:{uuid_l:-8061629327903583552L,uuid_m:-937944366173238364L,savedString:"""",map:[]}],VIEW_MODE:"ALL",paintedColor:16b,id:"BlockChest",priority:0,SORT_DIRECTION:"ASCENDING",orientation_forward:"NORTH",internalCurrentPower:40.0d}' scale="4" />

ME箱子類似於帶有<ItemLink id="appliedenergistics2:item.ItemMultiPart:380" />、<ItemLink id="appliedenergistics2:tile.BlockDrive" />和<ItemLink id="appliedenergistics2:tile.BlockEnergyAcceptor" />的微縮網路。可將其用作小型網路儲存，但其僅能裝下單個[儲存元件](storage_cells.md)的容量則限制了其功能性。

它在與其中元件單獨互動方面非常有用。整合其中的終端只能存取箱子內的元件，而普通網路中的[裝置](../ae2_mechanics/devices.md)則能存取任何[網路儲存](../ae2_mechanics/import_export_storage.md)位置，包括ME箱子。

其有2個GUI，側面和頂面會開啟不同的GUI。與頂面的終端互動會開啟終端介面，儲存匯流排從任意沒有帶有元件槽的面可以存取ME箱子內元件的儲存。物流系統僅可向其輸入，而不能從中抽取物品。與其他面互動則會開啟放置儲存元件和優先順序設定的GUI。物品物流系統僅可透過帶有元件槽的面輸出元件。

可被<ItemLink id="appliedenergistics2:item.ToolCertusQuartzWrench" />旋轉。

其只有一小型AE能量快取，因此若不配備[能源元件](energy_cells.md)，對其同時輸入輸出過多物品可能會導致能量耗盡。

終端可用<ItemLink id="appliedenergistics2:item.ToolColorApplicator" />染色。

<GameScene width="250" height="100" zoom="4" showBackground={false} interactive={false}>
  <ImportStructure src="../assets/structures/chest_color.snbt" />
  <IsometricCamera yaw="105" pitch="30" />
</GameScene>

## 設定

ME箱子的設定與<ItemLink id="appliedenergistics2:item.ItemMultiPart:380" />和<ItemLink id="appliedenergistics2:item.ItemMultiPart:360" />的相同，但不支援<ItemLink id="appliedenergistics2:item.ItemViewCell" />。

## 元件狀態LED

箱子中的元件可透過其LED表明其狀態：

| 顏色 | 狀態                                                          |
| :--- | :------------------------------------------------------------ |
| 綠色 | 空                                                            |
| 藍色 | 裝有事物                                                      |
| 橙色 | [類型](../ae2_mechanics/bytes_and_types.md)已滿，不可新增類型 |
| 紅色 | [位元組](../ae2_mechanics/bytes_and_types.md)已滿，不可新增物品 |
| 黑色 | 無能量或箱子缺少[頻道](../ae2_mechanics/channels.md)          |

## 優先順序

可點選GUI右上角扳手以設定優先順序。輸入網路的物品會優先進入最高優先順序的儲存位置，如果有兩個優先順序相同的儲存位置，則會優先選擇已經存有該物品的那個。經過[分區](cell_workbench.md)的元件在同優先順序情況下視作已經存有該物品。從儲存中輸出的物品會優先從最低優先順序的位置輸出。這一優先順序系統使得在輸入輸出物品的過程中，高優先順序的儲存位置會被填滿，而低優先順序的會被搬空。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockChest" />