---
navigation:
  parent: /ae2_mechanics_index.md
  title: 空間IO
  icon: appliedenergistics2:tile.BlockSpatialPylon
---

# 空間IO

# 空間IO系統
應用能源2提供了一個移動方塊與實體的新系統————空間IO，它透過<ItemLink id="appliedenergistics2:tile.BlockSpatialPylon" showIcon="left"/>與<ItemLink id="appliedenergistics2:tile.BlockSpatialIOPort" showIcon="left"/>組成的多方塊結構，讓你能夠把一定範圍內的空間壓縮排空間儲存元件，隨身攜帶並且可以在任何地方重新釋放儲存的內容，你甚至可以利用它移動終界傳送門框架。

空間塔可以移動方塊與實體，這意味著如果你有能夠讓儲存元件跨緯度移動，讓空間IO系統自動執行的手段，你甚至可以使用空間塔跨緯度傳送生物實體，包括玩家。不過請注意空間塔的能耗開銷不小，在發電壓力較大的時期請提前計算工作消耗。

# 空間塔多方塊結構
空間IO的執行需要一個確定的範圍，並且此空間的體積必須小於等於所用空間儲存元件的體積。

作用範圍的選取由空間塔方塊定義，所有空間塔必須在同一個ME網路中，建議使用子網。使用1\*1\*n（n>1）個相鄰的空間塔方塊可以構造一個空間柱，多個空間柱將會構造一個厚度為1格的「方形殼」，其以內的空間即為空間IO系統的作用範圍，也就是說空間IO的作用範圍比整個空間塔多方塊結構的範圍「小一圈」。

空間IO系統多方塊構建遵守以下規則：
  * 每個空間柱至少由2個空間塔方塊構成，空間柱只能呈直線。
  * 所有空間柱必須在同一個ME網路中，每個空間柱佔用1個頻道。
  
<GameScene zoom="2" rotateY={200} width="200" height="100"  >
    <ImportStructure src="../assets/structures/spatial_io_spatial_pylons_rule.snbt" />
    <BoxAnnotation min="3 0 0" max="5 1 1" color="#EE3333" thickness="1">
      這個空間柱是暗紅色的，代表未通電，此場景可能難以區分二者，但遊戲中更加明顯。
    </BoxAnnotation>
</GameScene>

  * 作用範圍由整個空間柱系統中XYZ三軸座標最大和最小的空間塔方塊定義。
  * 定義的作用範圍最小為1\*1\*1。
  * 所有空間柱必須都位於「方形殼」中，在「殼」內的作用範圍中不能存在啟用的空間柱。
  * 可用的空間柱材質會連接。
    * 點狀紫色材質表示未構成合法的空間柱結構。
    * 暗紅色的空間柱表示未通電。
    * 亮紅色的空間柱表示空間柱結構合法但多方塊結構未構成合法的作用範圍。
    * 亮紫色的空間柱則表示多方塊結構完全成型。

<GameScene zoom="2"  width="300" height="200" rotateX={15} rotateY={-135} >
    <ImportStructure src="../assets/structures/spatial_io_spatial_pylons_rule2.snbt" />
    <Block id="appliedenergistics2:tile.BlockCableBus" nbt='{__guidenh_encoded_keys_v1:[0:{v:{id:"appliedenergistics2:item.ItemMultiPart",Count:1b,Damage:36s},k:"def:6"},1:{v:{},k:"extra:6"}],id:"BlockCableBus",hasRedstone:2}' x="2" z="2"/>
    <BoxAnnotation min="5 0 0" max="0 5 5" color="#EE3333" thickness="1" alwaysOnTop={true}>
      紅色框是空間塔結構的範圍，作用範圍位於「殼」內。
    </BoxAnnotation>
    <BoxAnnotation min="4 1 1" max="1 4 4" color="#00ff00" thickness="1">
      綠色框是空間IO作用範圍，在範圍內放置新的處於同一網路的空間柱會被判定為不合法的空間塔多方塊結構。
    </BoxAnnotation>
</GameScene>


# 空間IO埠
<ItemLink id="appliedenergistics2:tile.BlockSpatialIOPort" showIcon="left"/>是空間IO操作的控制終端。它會顯示多方塊結構的統計資訊。

在搭建完整個系統後，想要執行空間IO操作，請在輸入槽中放置一個空間儲存元件，並向空間IO埠傳送一個紅石脈衝，之後空間IO系統就會啟動。請注意，作用範圍中的任何方塊與實體、包括你自己，都會被存入元件，如果你沒有逃離的方法，就會被困在空間儲存元件維度————一個黑暗、毫無特點的空間裡。你可以用這個來捉弄你的朋友！

# 能耗
每次啟用空間IO埠都會一次性消耗所需能量，其數值會在空間IO埠中列出，請提前準備足夠的[能源元件](../items_blocks/energy_cells.md)。

空間IO一次的消耗隨著作用範圍體積呈冪函式形式增長，並且受到能量效率這一參數的影響。在發電能力較為拮据的時期，提高能量效率是一種明智的選擇。

用簡單的話來說，能量效率與構成空間塔多方塊結構的空間塔數量正相關，但能量效率對能耗的減免作用呈對數形式下降。這意味著想要最大的減免作用需要極高的能量效率，而又轉而需要更多的空間塔方塊。考慮到能耗以及能源元件與空間塔方塊本身的合成消耗，通常在效率50~60%時，兩者就會達到一定的平衡。

具體的能耗計算請參考[GTNH中文維基](https://gtnh.huijiwiki.com/p/98647)與[MC中文模組百科](https://www.mcmod.cn/item/33471.html)。


# 完整的可執行結構
如果你理解了多方塊結構的所有規則，就能看出下面這個結構是合法可執行的。

<GameScene zoom="2" width="300" height="200" rotateX={15} rotateY={-120} >
    <ImportStructure src="../assets/structures/spatial_io_mess.snbt" />
    <BoxAnnotation min="7 0 8" max="0 5 0" color="#EE3333" thickness="1">
    </BoxAnnotation>
    <BoxAnnotation min="6 1 7" max="1 4 1" color="#00ff00" thickness="1">
    </BoxAnnotation>
</GameScene>

但是它太雜亂、不夠簡潔。實踐時可以參考下面的結構設計：
<GameScene zoom="2" width="300" rotateX={10} rotateY={-160} >
    <ImportStructure src="../assets/structures/spatial_io_simple.snbt" />
    <BoxAnnotation min="9 0 0" max="5 4 4" color="#EE3333" thickness="1">
    </BoxAnnotation>
    <BoxAnnotation min="8 1 1" max="6 3 3" color="#00ff00" thickness="1">
    </BoxAnnotation>
    <BoxAnnotation min="4 0 0" max="0 4 4" color="#EE3333" thickness="1">
    </BoxAnnotation>
    <BoxAnnotation min="3 1 1" max="1 3 3" color="#00ff00" thickness="1">
    </BoxAnnotation>
</GameScene>

能量效率較大的結構：

<GameScene zoom="2" width="300" height="200" rotateX={12} rotateY={-135} >
    <ImportStructure src="../assets/structures/spatial_io_efficiency.snbt" />
    <BoxAnnotation min="6 0 6" max="0 5 0" color="#EE3333" thickness="1">
    </BoxAnnotation>
    <BoxAnnotation min="5 1 5" max="1 4 1" color="#00ff00" thickness="1">
    </BoxAnnotation>
</GameScene>

一切準備就緒，讓我們啟動空間IO吧！

<GameScene zoom="2" width="400" height="275" rotateY={30}>
    <ImportStructure src="../assets/structures/spatial_io_working.snbt" />
    <ImportPonder src="../assets/ponder/spatial_io_working.json" />
</GameScene>

# 空間儲存元件維度
空間塔的工作原理是將已選擇範圍內的整個空間與[空間儲存元件](../items_blocks/spatial_cells.md)中的同樣大小的空間進行交換。當第一次使用一個新的空間儲存元件時，元件會建立一個和其體積規格大小一致的維度。也就是說可以看作每個新的空間儲存元件中都是充滿空氣方塊的，第一次使用空間塔進行空間交換會將儲存元件中對應大小的空氣交換出來。

<Color id="RED">空間儲存元件一經使用，你就不能重置、格式化或調整空間儲存元件的尺寸。如果想使用不同的尺寸，請製作一個新的元件。</Color>

<GameScene zoom="2" width="400" height="200" rotateY={200} offsetX={-80} allowLayerSlider={false} gridButtonEnabled={false}>
    <ImportStructure src="../assets/structures/spatial_io_dimension.snbt" />
    <BoxAnnotation min="-3 2 -2" max="-6 5 1" color="#EE3333" thickness="1">
    空間儲存元件維度
    </BoxAnnotation>
    <ImportPonder src="../assets/ponder/spatial_io_dimension.json" />
</GameScene>