---
navigation:
  parent: /ae2_mechanics_index.md
  title: 網路互動
  icon: appliedenergistics2:item.ItemMultiPart:16
---

# 網路之間的互動

# 獨立的 ME 網路
在原版 AE2 中，一個 ME 網路是由[線纜](./channels.md)和其他可傳遞頻道的部件連接起來的一組裝置。理論上，哪怕只有一根線纜，也可以算是一個網路。

一個 ME 網路最關鍵的特徵，就是它所有的線纜和裝置都從同一組控制器獲取[頻道](./channels.md)。

由此可以推匯出：如果兩個網路之間沒有透過線纜或其他可傳遞頻道的裝置直接連接，它們就不會彼此傳遞頻道，可以視為彼此獨立的 ME 網路。

* 很自然地，兩個物理上相距很遠、且沒有透過[無線接入器](../items_blocks/wireless_connectors.md)或[量子環](./quantum_bridge.md)連接的網路，彼此獨立。
* 兩個只透過 <ItemLink id="appliedenergistics2:item.ItemMultiPart:140" showIcon="left"/> 或 <ItemLink id="appliedenergistics2:item.ItemMultiPart:120" showIcon="left"/> 連接的 ME 網路，也同樣視為獨立網路。石英纖維只傳遞能源不傳遞頻道，而線纜錨既不傳遞能源也不傳遞頻道，僅用於隔開相鄰線纜。不同顏色的線纜之間同樣不會連接，詳見[頻道](./channels.md)。

# 網路之間的互動
網路並不只是彼此獨立。它們也可以互相作用，而且這種互動形式通常很靈活；絕大多數 AE2 自動化系統，都是建立在這種互動上的。廣義地說，只要兩個獨立的 ME 網路彼此產生影響，就可以視為網路互動。例如，在 [P2P](./p2p_tunnels.md) 中用 ME P2P 通道來傳遞頻道，就是一種網路互動。

> 另見：[子網路](./subnetworks.md)

ME 網路之間的互動，主要依賴於 [ME介面](../items_blocks/interface.md) 和 [ME儲存匯流排](../items_blocks/storage_bus.md)。正是它們的工作方式，決定了不同網路在互動中的分工。

## 常見的「讀取」互動

兩個 ME 網路最常見的結構大致如下：

<GameScene zoom="4" width="400" rotateY={0} rotateX={0}>
  <ImportStructure src="../assets/structures/network_interaction_basic_interacton.snbt" />
</GameScene>

由於 ME介面 和 ME儲存匯流排 的工作機制，藍色網路通常是被存取的一方，白色網路通常是主動存取的一方。在這種結構裡，白色網路會把藍色網路當成一個大型「容器」，從而對它進行[讀取或寫入](./import_export_storage.md)。

## 巢狀互動

上面的結構還可以繼續一層套一層。不過這種設計真正有用的場景並不多，使用不當時很容易大量消耗硬體資源和遊戲效能。

<GameScene zoom="3" width="400" rotateY={0} rotateX={0}>
  <ImportStructure src="../assets/structures/network_interaction_nesting_interacton.snbt" />
</GameScene>

## 互相讀取

如果兩個網路都能透過 ME儲存匯流排 讀取對方的內容，那麼這兩個 ME 網路就處於「互讀」狀態。

在少數場合，這可以作為滿足特殊需求的技術性方案；但絕大多數情況下，它只會讓儲存邏輯變得混亂，並且嚴重拖累遊戲效能。

<GameScene zoom="3" width="400" rotateY={0} rotateX={0}>
  <ImportStructure src="../assets/structures/network_interaction_network_read.snbt" />
</GameScene>