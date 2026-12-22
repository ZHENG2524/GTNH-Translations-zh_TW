---
navigation:
  title: 頻道
  parent: /ae2_mechanics_index.md
  icon: appliedenergistics2:item.ItemMultiPart:56
---

# 頻道

# 頻道是什麼？

頻道是ME網路中的裝置佔用的一種資源，AE2的[ME網路](me_network_connections.md) 需要透過頻道來支援使用網路化儲存或其他網路服務的裝置。由[線纜](../items_blocks/cables.md)連接的ME網路中的頻道是有限的，每根線纜只能承載有限的頻道，當你把一臺需要使用頻道的裝置透過線纜接入網路時，這臺裝置就會從線纜中佔據一個頻道，當線纜的頻道數量耗盡時，新加入的裝置就無法接入ME網路了。

<GameScene zoom="4" width="350" rotateX={20} rotateY={-75}>
  <ImportStructure src="../assets/structures/channels_channel_count.snbt" />
  <LineAnnotation
  points="0.35 0.65 5; 0.35 0.65 4.5;0.35 1.5 4.5"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.35 0.5 5; 0.35 0.5 3.5;0.35 1.5 3.5"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.35 0.35 5; 0.35 0.35 2.5;0.35 1.5 2.5"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.65 0.35 5; 0.65 0.35 4.65;2.5 0.35 4.65"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.65 0.65 5; 0.65 0.65 4.65;1.5 0.65 4.65"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.65 0.35 5; 0.65 0.35 4.35;2.5 0.35 4.35"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.65 0.65 5; 0.65 0.65 4.35;1.5 0.65 4.35"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.5 5; 0.5 0.5 4.5;2.5 0.5 4.5"
  color="#00ff00"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.55 5;0.5 0.55 4.6"
  color="#ff0000"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.55 4.4;0.5 0.55 4"
  color="#ff0000"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.55 3.6;0.5 0.55 3.2"
  color="#ff0000"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.55 2.8;0.5 0.55 2.4"
  color="#ff0000"
  thickness="1"
  alwaysOnTop={true}>
  </LineAnnotation>
  <LineAnnotation
  points="0.5 0.55 2;0.5 0.55 1"
  color="#ff0000"
  thickness="1"
  alwaysOnTop={true}>
  由於線纜的8個頻道已被佔滿，所以驅動器因沒有頻道而離線
  </LineAnnotation>
  <DiamondAnnotation pos="0.5 0.55 2" color="#ff0000">
  由於線纜的8個頻道已被佔滿，所以驅動器因沒有頻道而離線
  </DiamondAnnotation>
</GameScene>

普通線纜可以承載8個頻道，緻密線纜可以承載32個頻道。一個觀察頻道的簡單方法是使用[智慧線纜](../items_blocks/cables.md#智慧線纜)，它們會透過自身的紋路與光效顯示頻道使用情況。

# 頻道路由

在有<ItemLink id="appliedenergistics2:tile.BlockController" showIcon="Left"/>的ME網路中，頻道的傳輸需要經過三個步驟:

1.頻道會透過最短的路徑，從相鄰的裝置傳輸到最近的普通線纜上（無論是玻璃線纜、包層線纜或者智慧線纜）。  
2.頻道會繼續沿著這條普通線纜，傳輸到最近的緻密線纜上。  
3.頻道再透過這條緻密線纜，傳輸到ME控制器。如果最短路徑已被佔用，那麼某些裝置可能無法接收到所需的頻道。

可以利用線纜染色、<ItemLink id="appliedenergistics2:item.ItemMultiPart:140" showIcon="Left"/>或<ItemImage id="appliedenergistics2:item.ItemMultiPart:120" yOffset="2" /><ItemLink id="appliedenergistics2:item.ItemMultiPart:120"/>等手段來確保頻道能按照預期的路徑傳輸。需要注意的是，顏色並不會影響頻道的優先順序判定，它只會讓不同顏色的線纜互相不連接以起到控制頻道傳輸的作用，不染色的Fluix預設色線纜可以與任何顏色的線纜連接。

例如下面場景中的線纜形成了迴環，頻道尋路機制讓部分驅動器缺失頻道離線。

<GameScene zoom="3" width="350" height="300" rotateX={90} rotateY={-90}>
    <ImportStructure src="../assets/structures/channels_channel_loop1.snbt" />
</GameScene>

透過善用線纜染色、石英纖維與線纜錨嚴格地限制頻道的走向來解決上述問題。網路結構應呈樹狀，儘量減少循環和模糊的網狀頻道路徑。

<GameScene zoom="3"  width="350" height="300" rotateX={90} rotateY={-90}>
    <ImportStructure src="../assets/structures/channels_channel_loop2.snbt" />
</GameScene>


# 網路設計

如上文所述，設計ME網路時應該儘量讓網路拓撲呈分叉樹狀：透過緻密線纜作為主幹道匯出ME控制器的頻道，再用普通線纜從緻密線纜中分離頻道來供給裝置。每組普通線纜應該只負責至多8臺裝置，更多的裝置應另起一組普通線纜從緻密線纜中分出頻道。

以下是一個<Color id="RED">結構較差</Color>的網路設計示意，網路中充滿了環形結構————線纜是環形結構、裝置與裝置直接傳輸頻道也構成環形結構，最終整個網路幾乎沒有可讀性，難以分析頻道走向，同時也會導致部分元件因無頻道而離線。

<GameScene zoom="4" width="450" rotateX={30} rotateY={100}>
    <ImportStructure src="../assets/structures/channels_bad_design.snbt" />
</GameScene>

以下是一個<Color id="GREEN">結構良好</Color>的網路設計範例：
<GameScene zoom="2" width="430" rotateY={-115} rotateX={30}>
    <ImportStructure src="../assets/structures/channels_good_design.snbt" />
    <BoxAnnotation min="11 0 8" max="13 1 5" color="#00ff1a" thickness="1">
      使用不同顏色的線纜來分區，便於識別並且放置串聯。
    </BoxAnnotation>
    <BoxAnnotation min="5 0 4" max="3 4 6" color="#00ff1a" thickness="1">
      注意到此處一根普通線纜剛好承載8個介面的頻道，沒有造成頻道缺少或浪費（分子裝配室不佔用頻道）。
    </BoxAnnotation>
</GameScene>

# 自組織網路

沒有ME控制器的網路屬於臨時的自組織網路，最多可以支援8個裝置的連接。一旦連接的裝置數量超過8個，不像正常網路那樣只有超出數量部分的裝置離線，而是整個網路都會失效。此時，要麼移除部分裝置，要麼新增一個 ME 控制器。

與正常網路不同，自組織網路中的任意位置的智慧線纜都會顯示整個網路中正在使用的總通道數量，而不是像普通網路那樣只顯示透過某根特定線纜的通道數量。實際上，在自組織網路中，每個裝置都會佔用整個網路每一根線纜的的一個頻道。這與ME控制器根據最短路徑來分配頻道的方式截然不同。也就是說在自組織網路中，整個網路均勻的分佈了所有裝置使用的頻道，並沒有頻道傳輸路徑這種形式。


![普通網路](../assets/images/channels_normal_network.png)
![自組織網路](../assets/images/channels_ad_hoc_network.png)