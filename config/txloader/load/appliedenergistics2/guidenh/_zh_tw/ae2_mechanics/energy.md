---
navigation:
  parent: /ae2_mechanics_index.md
  title: 能量
  icon: appliedenergistics2:tile.BlockDenseEnergyCell
item_ids:
- appliedenergistics2:tile.BlockEnergyCell
- appliedenergistics2:tile.BlockDenseEnergyCell
- appliedenergistics2:tile.BlockCreativeEnergyCell
---

# 能源

# 能量快取
ME網路需要能源來執行，整個網路共用同一個能量快取，AE的裝置執行或者外部向ME網路輸入或提取物品都會直接從中抽取能量，而<ItemLink id="appliedenergistics2:tile.BlockVibrationChamber" showIcon="left" />、<ItemLink id="appliedenergistics2:tile.BlockEnergyAcceptor" showIcon="left" />（以及 <ItemLink id="appliedenergistics2:tile.BlockController" showIcon="left" />）則向快取存入能量。你可以使用 <ItemLink id="appliedenergistics2:item.ToolNetworkTool" showIcon="left" /> 右鍵點選網路上的任意位置來檢視該網路的能量統計資訊。這種網路範圍內的儲存與分配機制意味著
不存在能量傳輸速率限制，因此裝置可以抽取任意大量的能量，唯一的限制就是你的儲存容量。可以使用[能源元件](../items_blocks/energy_cells.md)來拓展ME網路的能量快取。

## 能量接收

<Row>
  <BlockImage id="appliedenergistics2:tile.BlockEnergyAcceptor" meta="0" nbt='{inv:{},orientation_up:"UP",id:"BlockEnergyAcceptor",orientation_forward:"EAST",internalCurrentPower:0.0d}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockController" meta="1" nbt='{inv:{},proxy:{p:0,g:6L,k:-1L},orientation_up:"UP",id:"BlockController",orientation_forward:"EAST",internalCurrentPower:0.0d}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockCreativeEnergyController" meta="1" nbt='{inv:{},proxy:{p:0,g:11L,k:-1L},orientation_up:"UP",id:"BlockCreativeEnergyController",orientation_forward:"EAST",internalCurrentPower:"9.22337203685477E14d"}' scale="4" />

   <BlockImage id="appliedenergistics2:tile.BlockCableBus" nbt='{__guidenh_encoded_keys_v1:[0:{v:{id:"appliedenergistics2:item.ItemMultiPart",Count:1b,Damage:36s},k:"def:6"},1:{v:{id:"appliedenergistics2:item.ItemMultiPart",Count:1b,Damage:690s},k:"def:1"},2:{v:{},k:"extra:6"},3:{v:{},k:"extra:1"}],id:"BlockCableBus",hasRedstone:2}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockVibrationChamber" meta="0" nbt='{inv:{item0:{}},proxy:{p:0,g:12L,k:-1L},burnSpeed:100,orientation_up:"UP",burnTime:0.0d,id:"BlockVibrationChamber",maxBurnTime:0.0d,orientation_forward:"NORTH"}' scale="4" />
</Row>

AE2 在內部不使用 FE、RF或EU，而是將這些能量轉換為自己的能量————AE。其他能量單位可以透過 <ItemLink id="appliedenergistics2:tile.BlockEnergyAcceptor" showIcon="left" /> 和<ItemLink id="appliedenergistics2:tile.BlockController" showIcon="left" /> 來轉換為AE。此轉換是單向的，在GTNH中，你無法將AE轉換為EU。除了從外部接收，你也可以使用<ItemLink id="appliedenergistics2:item.ItemMultiPart:690" showIcon="left" />和<ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyController" showIcon="left" />來獲取無限的AE能源。

<GameScene zoom="3" rotateX={10} rotateY={200} width="400" height="150" >
    <ImportStructure src="../assets/structures/energy_receive.snbt" />
</GameScene>
能量除了從外部接收也可以由 <ItemLink id="appliedenergistics2:tile.BlockVibrationChamber" showIcon="left" /> 生成，但AE2的設計初衷是與其他擁有更好能量產生方式的科技模組（例如 GregTech或 IndustrialCraft2等）配合使用。

因此，在規劃你基地的能量分配基礎設施時，最好把 AE2 網路當作一個單一的大型耗電多方塊機器來考慮。

FE、RF以及EU與AE的轉換比率為：

*   2 FE/RF = 1 AE
*   1 EU  = 2 AE

## 能量儲存

<Row>
  <BlockImage id="appliedenergistics2:tile.BlockEnergyCell" meta="7" nbt='{proxy:{p:0,g:14L,k:-1L},id:"BlockEnergyCell",internalCurrentPower:200000.0d}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockDenseEnergyCell" meta="7" nbt='{proxy:{p:0,g:15L,k:-1L},id:"BlockDenseEnergyCell",internalCurrentPower:1600000.0d}' scale="4" />

  <BlockImage id="appliedenergistics2:tile.BlockCreativeEnergyCell" scale="4" />
</Row>

出於顯而易見的原因，ME網路在一個遊戲刻內能夠輸入或消耗的能量不能超過它能儲存的總能量上限。如果一個網路的能量快取上限是800AE，那當它的裝置請求能量時，它們最多只能使用 800AE（假設儲存已滿），且能量接收器1tick只能向網路中輸入最多800AE（假設儲存為空）。這個設定在使用[空間IO](./spatial_io.md)時體現得尤為明顯，你需要準備很多能源元件才能啟動[空間塔](../items_blocks/spatial_pylon.md)。

這是一些奇怪現象發生的常見原因。例如，你製作了一個僅有能量接收器、儲存容器、終端和一些裝置的小型網路，然後試圖將物品欄中滿滿的圓石倒入網路，此時在1tick內輸入所有圓石需要的能量超過了網路的快取上限。由此網路能量耗盡，圓石並未全部輸入，並且網路會重啟。**你可以透過新增能源元件來解決這個問題。**

* 網路中每根線纜、裝置或元件都有內建的25AE能量快取。

* <ItemLink id="appliedenergistics2:tile.BlockController" showIcon="left" /> 擁有少量內部能量儲存，即 8000 AE。

* <ItemLink id="appliedenergistics2:tile.BlockEnergyCell" showIcon="left" /> 可以儲存 200000 AE，對於大多數使用場景來說一個就足夠了，能夠輕鬆應對
正常網路使用中的能量波動。

* <ItemLink id="appliedenergistics2:tile.BlockDenseEnergyCell" showIcon="left" /> 可以儲存 1600000 AE，適用於
處理大型[空間IO](spatial_io.md)系統的巨大瞬時能量消耗等情況。

* <ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyCell" showIcon="left" /> 是一個後期(UHV時期)遊戲物品，提供無限能量（無限的拋瓦！！）。

* <ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyController" showIcon="left" /> 是終極版ME控制器，它將 <ItemLink id="appliedenergistics2:tile.BlockController" showIcon="left" /> 與 <ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyCell" showIcon="left" /> 合併到一個方塊中！