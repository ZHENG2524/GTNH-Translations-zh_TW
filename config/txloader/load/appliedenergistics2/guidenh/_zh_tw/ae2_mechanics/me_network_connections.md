---
navigation:
  parent: /ae2_mechanics_index.md
  title: 網路連接
  icon: appliedenergistics2:item.ItemMultiPart:16
quest_ids:
  - AAAAAAAAAAAAAAAAAAAFMQ==
  - tM8pT_W3RCqZNDAovERxFg==
---

# 網路連接

在同一個ME網路中，位於不同區域的裝置可以透過有線或無線等多種方式相互連接。

## 有線連接
* 同一ME網路內的裝置可以透過線纜相互連接來傳輸頻道，也可以經由裝置自身向相鄰的線纜和裝置傳輸頻道。每臺裝置最多可以傳輸8個頻道，相當於一條標準線纜。

* 有線連接可以使用**ME P2P通道**來傳輸頻道。更多細節請參閱[P2P](./p2p_tunnels.md)。

* 在GTNH中，ME倉/ME匯流排（<ItemLink id="gregtech:gt.blockmachines:2718" showIcon="left"/>、<ItemLink id="gregtech:gt.blockmachines:2717" showIcon="left"/>、<ItemLink id="gregtech:gt.blockmachines:2710" showIcon="left"/>或<ItemLink id="gregtech:gt.blockmachines:2713" showIcon="left"/>等）可以用<ItemLink id="gregtech:gt.metatool.01:26" showIcon="left"/>右鍵點選它們，切換為相鄰連接模式。這樣它們就能像AE裝置一樣，向相鄰的ME倉/ME匯流排、AE裝置或線纜傳輸頻道。這種連接方式同樣最多可以傳輸8個頻道。

## 無線連接
* GTNH中包含了AE2 Stuff附屬模組，它提供了<ItemLink id="appliedenergistics2:tile.BlockWirelessConnector" showIcon="left"/>和<ItemLink id="appliedenergistics2:tile.BlockWirelessHub" showIcon="left"/>。一對裝置之間最多可以無線傳輸32個頻道，但<Color id="RED">無法跨維度連接</Color>。可以使用<ItemLink id="appliedenergistics2:item.ToolWirelessKit" showIcon="left"/>對它們進行配對。前者用於一對一連接，後者則可以像[P2P通道](./p2p_tunnels.md)那樣進行一對多連接。在初次搭建ME網路的階段，無線接入器可能會給你的電力網路帶來沉重負擔，因此請提前計算耗電量。具體資訊請參閱任務書頁面「<QuestLink id="AAAAAAAAAAAAAAAAAAAFMQ==" />」。

* 原版AE2提供了一種無線連接網路的方式：量子環。每一對量子環之間最多可以無線傳輸32個頻道，並且<Color id="GREEN">可以跨維度連接</Color>。詳情請見[量子環](./quantum_bridge.md)。

* <ItemLink id="RIO:tile.remote_interface" showIcon="left"/>是RemoteIO模組中的一種方塊。遠端介面的作用類似於<ItemLink id="ThaumicTinkerer:interface" showIcon="left" />：它可以遠端代理一個方塊，並在代理期間獲得目標方塊的全部功能。此外，它還<Color id="GREEN">可以跨維度連接</Color>。在各種跨維度聯網方案中，它的合成成本對科技等級的要求最高，需要能夠合成<ItemLink id="dreamcraft:CircuitIV" showIcon="left"/>和<ItemLink id="gregtech:gt.metaitem.01:32654" showIcon="left"/>。
  * 手持<ItemLink id="RIO:item.chip.location" showIcon="left"/>（合成該晶片時，電路板必須衝壓為「任意電路板」），Shift+右鍵點選ME控制器。
  * 將遠端介面放置在目的地，手持定位晶片並右鍵點選該介面方塊以載入目標。
  * 手持<ItemLink id="RIO:item.chip.transfer:20" showIcon="left"/>右鍵點選遠端介面。完成以上操作後，遠端介面即可傳輸頻道。