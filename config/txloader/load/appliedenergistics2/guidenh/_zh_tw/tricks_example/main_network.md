---
navigation:
  parent: ../tricks_example_index.md
  title: 主網路範例佈局
  icon: appliedenergistics2:tile.BlockController
---

# 「主網路」範例

許多其他設施都會提及「主網路」。你可能也在疑惑如何將所有[裝置](../ae2_mechanics/devices.md)組成可執行的系統。範例見下：

<GameScene zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/structures/small_base_network.snbt" />

  <BoxAnnotation color="#33dd33" min="3 1 5" max="7 7 9">
  一大堆ME介面和裝配室，提供大量合成樣板空間。
  棋盤格式的排布方式能讓介面並行使用多個裝配室，同時保持設計緊湊。
  8個一組的設計避免了頻道尋路出現錯誤。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="3 10 13" max="5 11 14">
  你其實不需要那麼大的控制器；你在其他人基地裡看到的那些龐大的環狀和立方體狀的設計，主要還是為了好看。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="3 12 13" max="4 13 14">
  能源元件是好網路的標配，它能提升每遊戲刻的能量輸入，還能減少能量波動的影響。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="4 1 2" max="7 4 4">
  推薦使用其他模組的能量源，反應爐、太陽能板、發電機，這些都行。諧振倉也夠用，但AE2是為整合包設計的，最好使用基地的主能源。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="3 1 15" max="8 3 16">
  偽裝板能把事物藏在牆後。
  </BoxAnnotation>
  <BoxAnnotation color="#33dd33" min="3 3 15" max="5 10 16">
  偽裝板能把事物藏在牆後。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="8 9 13" max="10 10 14">
  其實不需要為通用儲存準備這麼多驅動器槽和儲存單元，能裝滿2到4個驅動器的4k或16k儲存單元就已足夠。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="6 9 13" max="7 11 14">
  過濾為特定物品的大型儲存單元最適合大批次儲存，需放置在單獨的高優先順序驅動器組中。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="3 9 10" max="4 13 11.7">
  基於介面的自動維持物品量設施。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="2 10 6" max="5 12 9">
  充能器自動化設施的邏輯擴充，包含多個充能器。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="2 9 2" max="5 10 5">
  處理器自動化設施，透過管道子網路連接壓印器。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="6 9 3" max="7 11 4">
  處理器自動化設施，透過管道子網路連接壓印器。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="8.2 9.2 7.2" max="8.8 10 7.8">
  無線存取點位於中央，是由其球狀範圍所致。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="10 1 14" max="15 5 16">
  通常來說，1到2個大容量合成CPU用於大型任務，再來些稍小的CPU在大容量CPU工作時處理次要任務。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="10 3 5" max="11 4 6">
  有些時候子網路需要超過8臺裝置（比如分發至超過8個位置），此時它們需要獨立的控制器。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="11 1 7" max="14 4 9">
  圓石農場。
  </BoxAnnotation>

  <BoxAnnotation color="#33dd33" min="12 1 10.3" max="14.7 3.7 12.7">
  投水自動化。
  </BoxAnnotation>

  <IsometricCamera yaw="220" pitch="15" />
</GameScene>