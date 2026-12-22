---
item_ids:
  - appliedenergistics2:tile.BlockSpatialPylon
navigation:
  title: 空間IO改動
  parent: ae2.md
  icon: appliedenergistics2:tile.BlockSpatialPylon
categories:
    - Applied Energistics 2
author: Skorched
date: 2026-05-27
---

# 空間 IO 改動

空間 IO 系統也得到了一些改進，具體如下：

- **空間連結倉**：允許你把空間儲存元件 <ItemImage id="appliedenergistics2:item.ItemSpatialStorageCell.16Cubed"/> 再次巢狀起來，並讓你的 ME 網路連接到它們的口袋維度。
- **空間網路中繼器**：放置在空間儲存元件維度中時，會連接到裝有該特定元件的空間連結倉。
- **新配方**：為空間元件新增了新的裝配機配方，現在成本更低，也不再需要遞迴合成。
- **矩陣方塊**：構成口袋維度邊界的矩陣方塊現在可以直接接觸，並且只要對應元件位於空間連結倉中，你就能透過右鍵它們離開口袋維度。

> [!NOTE]
> 空間連結倉自身會佔用 1 個頻道，並允許你把另外 31 個頻道送入口袋維度內部。

> [!WARNING]
> 這**並不能**修復跨維度轉移機器的問題。如果你試圖用空間系統跨維度移動機器或其他方塊實體（Tile Entity），它們**仍然會損壞**。
