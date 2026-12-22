---
navigation:
  title: 提示與技巧
  position: 20
---

# 提示與技巧

一大堆小推薦。

* 移除 Optifine。
* 可以旋轉或縮放帶有縮放和顯隱註釋按鈕的指南範例圖。
* 保持網路的樹狀結構，避免構造環狀結構。
* 方塊形態[裝置](ae2_mechanics/devices.md)一區域最多 8 個，除非你對[頻道](ae2_mechanics/channels.md)在網路中的分佈瞭解很深。
* 在所有[樣板](items_blocks/patterns.md)中只採用一種木材。允許樣板使用替代材料偶爾確實有用，但在所有地方都用同種木材能大大減少麻煩。
* 加入[能源元件](items_blocks/energy_cells.md)以處理網路能量尖峰。
* 可向<ItemLink id="appliedenergistics2:tile.BlockCondenser" />輸入水。
* 保持網路通暢的最好方式是不放入劍、盔甲之類的生物隨機掉落物，每一種魔咒和耐久度的組合都分屬不同[類型](ae2_mechanics/bytes_and_types.md)。
* 傳輸回[處理樣板](items_blocks/patterns.md)的產物時必須發生一次「物品輸入系統」事件，例如透過<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />、<ItemLink id="appliedenergistics2:tile.BlockInterface" />或介面返回欄，不能只將產物輸入接有<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />的箱子。
* <ItemLink id="appliedenergistics2:tile.BlockInterface" />只會向相鄰容器傳出完整的配方材料批次，可避免機器只拿到一部分原材料。若需要把材料供給到多個位置，可以使用多個介面，或將<ItemLink id="appliedenergistics2:tile.BlockInterface" />用作[「管道」子網路](tricks_example/pipe_subnet.md)。