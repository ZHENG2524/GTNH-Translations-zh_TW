---
navigation:
  parent: /ae2_mechanics_index.md
  title: 子網路系統
  icon: appliedenergistics2:item.ItemMultiPart:140
---

# 子網路

<GameScene width="600" height="400" zoom={4} rotateX={25} rotateY={-45}>
  <ImportStructure src="../assets/structures/subnet_demonstration.snbt" />

  <DiamondAnnotation pos="1.5 2.5 9.5" color="#00ff00">
  將組裝機的產物傳遞到儲物箱中。
  </DiamondAnnotation>

  <DiamondAnnotation pos="1.5 2.5 8.5" color="#00ff00">
  將上方超級儲罐中的流體傳遞到下方的儲罐中。
  </DiamondAnnotation>

  <DiamondAnnotation pos="1.5 2.5 7.5" color="#00ff00">
  紅石 P2P 子網路，將紅石塊的 \
  訊號傳遞到紅石燈中。
  </DiamondAnnotation>

  <DiamondAnnotation pos="1.5 2.5 6.5" color="#00ff00">
  將儲物箱中的物品傳遞到虛空物品單元中。
  </DiamondAnnotation>

  <DiamondAnnotation pos="1.5 2.5 5.5" color="#00ff00">
  利用介面與儲存匯流排的互動機制構建的子網路，\
  作為主網路可以存取的本地子儲存。
  </DiamondAnnotation>

  <DiamondAnnotation pos="2.5 0.5 3.5" color="#00ff00">
  高爐自動合成子網路，將樣板中的材料 \
  傳遞到高爐的輸入端，然後透過樣板傳入的 \
  同一個介面將產物輸出回主網路。
  </DiamondAnnotation>
</GameScene>

"子網路"是一個相當籠統的說法，但可以理解為任何[網路](./me_network_connections.md)只要用於支援主網路或執行某些小型任務，就可以稱為子網路。在早期階段，子網路通常足夠小，不需要控制器，但隨著多方塊結構引入到你的 AE2 系統中，情況會很快發生變化。

子網路主要有三大用途：

* 限制[裝置](./devices.md)對儲存的存取權限（例如，你不希望你的礦石處理子網路把產物傾倒到主網路中，但仍然希望從主網路中檢視它們）。
* 節省主網路的頻道，例如使用一個介面輸出樣板到另一個連接了多個儲存匯流排到多臺機器的介面，只佔用 1 個頻道（來自主網路），而不是在多臺機器上各放一個介面，佔用多個頻道。
* 節省緻密線纜和空間，將最多 32 個主網路頻道打包到 [P2P](./p2p_tunnels.md) 載體子網路的單個頻道中，實現長距離頻道傳遞。

構建子網路時，跟蹤[網路連接](./me_network_connections.md)非常重要。人們常常隨意地將一些介面、匯流排和其他裝置拼湊在一起，希望它們構成一個子網路，但實際上所有裝置仍然透過各種完整方塊裝置連接到主網路。

> [!NOTE]
> 不同顏色的線纜與構建子網路無關，它們只是不會互相連接而已。

子網路的一些用例包括：

* <Color id="BLUE">抽象化</Color>。從子網路管理複雜合成操作的所有細節，這樣從主網路的視角來看，整個工廠"看起來"像一臺機器。
* <Color id="GREEN">並行化</Color>。用 10 臺同樣的慢速機器替換一臺慢速機器。從主網路的視角來看，什麼都沒變，而且你甚至沒有使用更多的頻道。
* <Color id="YELLOW">多方塊樣板處理</Color>。透過子網路輕鬆地將所有材料傳送到相同的輸入匯流排/倉室。

一些範例包括：

* 一個輸入匯流排和一個儲存匯流排，用於像物品或流體管道一樣將物品或流體從一個容器傳遞到另一個容器。
* 一個破壞面板和一個儲存匯流排，這樣破壞面板只能將破壞的物品存入儲存匯流排，從而可以對面板進行過濾。
* 一個介面和一個成型面板，這樣插入介面的任何物品都會被推送到成型面板並放置/丟棄到世界中。
* 一個專用儲存系統，透過儲存匯流排與介面的特殊互動從主網路存取，用於儲存農場的產出而不會無限制地溢位你的主儲存。
* 等等

構建子網路非常有用的工具是 <ItemLink id="appliedenergistics2:item.ItemMultiPart:140" showIcon="left" />。它可以在不連接網路的情況下傳遞能源，使你無需到處放置能源接收器和電力線纜就能為子網路供電。