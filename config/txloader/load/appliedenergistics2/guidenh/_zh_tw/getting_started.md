---
navigation:
  title: 新手上路
  position: 10
  parent: /index.md
---
# 快速開始

# 簡單的儲存網路
為了讓你簡單入門AE2，我們先來搭建一個簡單的儲存網路，實現AE2的基礎功能————儲存。
## 前置科技
應用能源2其實是外星科技，你可以在世界各地找到[隕石](./ae2_mechanics/meteorites.md)，它們的核心中可能會有<ItemLink id="appliedenergistics2:tile.BlockSkyChest" showIcon="left"/>，箱子中有機率找到AE2的核心物品————<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:13" showIcon="left"/>、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:14" showIcon="left"/>、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:15" showIcon="left"/>和<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:19" showIcon="left"/>。有了它們你才能製作AE2的元件和方塊。此外，在GTNH中AE2被融合進了格雷科技，你需要到達EV階段獲取鈦之後才能製造AE系統。

## 材料
到達可以製造AE系統的科技水平後，你還需要以下的材料：
- <ItemImage id="gregtech:gt.blockores2:516" label="right"/>
  - 我們需要從中獲得製作AE物品與方塊的重要原料<ItemImage id="gregtech:gt.metaitem.01:2516"  label="right"/>與<ItemImage id="gregtech:gt.metaitem.01:8516" label="right"/>。
- <ItemImage id="gregtech:gt.blockores2:28" label="right"/>
  - 許多AE的方塊都要使用<ItemImage id="gregtech:gt.metaitem.01:17028" label="right" />來製作。
- 其他基礎材料如<ItemImage id="minecraft:redstone" label="right" />、<ItemImage id="minecraft:diamond" label="right"/>和<ItemImage id="dreamcraft:CircuitHV"  label="right"/>等，這些材料在來到EV階段的路上你一定已經遇到過了，這裡不再贅述。

## 搭建
一切準備就緒之後，來建造下面這個簡單的儲存網路吧。你需要搭建下面這個場景。

<GameScene zoom="5" interactive={true} width="400" height="300">
  <ImportStructure src="../assets/structures/getting_started.snbt" />
  <IsometricCamera yaw="200" pitch="30" />
  <BlockAnnotation pos="5 0 0" color="#e5e90c" alwaysOnTop={true}>
  <Color color="#e5e90c">這是為了演示放置的Debug發電機，無法在生存模式獲得，正常使用請接入你的電網。</Color>
  </BlockAnnotation>
</GameScene>

場景中的AE系統依賴左側的GT電網供電。這個AE系統實現了基本物品儲存功能：
- <ItemLink id="appliedenergistics2:tile.BlockController" showIcon="left"/>給整個網路提供[頻道](./ae2_mechanics/channels.md)。
- <ItemLink id="appliedenergistics2:item.ItemMultiPart:36" showIcon="left"/>連接網路中的所有元件。
- <ItemLink id="appliedenergistics2:tile.BlockDrive" showIcon="left"/>中存放了一塊<ItemLink id="appliedenergistics2:item.ItemBasicStorageCell.1k" showicon="left"/>，用來提供儲存空間。
- <ItemLink id="appliedenergistics2:item.ItemMultiPart:220" showIcon="left"/>緊貼一個箱子，將箱子的儲存空間併入ME網路。
- <ItemLink id="appliedenergistics2:item.ItemMultiPart:380" showIcon="left"/>提供人與ME網路內部空間互動的通道。

現在你可以右鍵終端開啟AE儲存網路，像正常使用箱子一樣向終端中放入或拿出物品了，被手動放入箱子裡的物品也會被顯示在AE終端中。至此你成功搭建了一個AE儲存網路，但這只是ME網路的冰山一角，更多的內容請繼續探索本指南。

[物品與方塊](items_blocks_index.md)

[AE2 機制](ae2_mechanics_index.md)

[技巧與實用實例](tricks_example_index.md)