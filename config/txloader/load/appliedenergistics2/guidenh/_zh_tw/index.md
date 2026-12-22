---
navigation:
  title: 應用能源2
  icon: appliedenergistics2:tile.BlockController
  position: 0
  recommend: 1
item_id: appliedenergistics2:tile.BlockController
---

# 什麼是應用能源2（Applied Energistics 2）？

# 應用能源2（Applied Energistics 2）
應用能源2（Applied Energistics 2，簡稱AE/AE2）增加了許多元件和機制以提供物流和儲存解決方案。最簡單的應用————你可以用一個緊湊的ME網路取代你那個裝滿箱子的大房間。
AE旨在與模組包中的其他模組協同工作，讓這些模組實現自動化。你可以建造一個自動合成系統，只需簡單設定就可以合成複雜合成鏈中所有的前置材料（以及最終產物），或保持一定數量的物品庫存，根據需要合成更多物品，或只是在你的基地內轉移物品。

- [快速開始](getting_started.md)
- [物品與方塊](items_blocks_index.md)
- [AE2 機制](ae2_mechanics_index.md)
- [技巧與實用實例](tricks_example_index.md)
- [提示與技巧](tips_and_tricks.md)

# 怎麼使用本指南

- 將滑鼠移至最左側從導航欄中尋找更多內容。
- 許多頁面有像下面一樣的可互動場景，你可以：
  - 用滑鼠左鍵旋轉，右鍵平移場景，使用滑鼠滾輪或側面的按鈕放大縮小或重置場景。
  - 使用側面的按鈕開關網格。
  - 使用側面的按鈕開關方塊統計，點選統計中的物品會高亮場景中的相同物品。
  - 將滑鼠放置在場景的方塊上可以檢視方塊tooltip。
  - 將滑鼠放置在場景的各種高亮註解（菱形註解、線註解、方塊註解等）上可以檢視註解的內容。

<GameScene width="400" height="200" zoom="3" interactive={true}>
  <ImportStructure src="../assets/structures/autocraft_setup_greebles.snbt" />
  <IsometricCamera yaw="195" pitch="15" />
  <Block id="minecraft:furnace" x="9" y="1" z="0" facing="north" />
  <BlockAnnotation pos="2 0 2" color="#ff0000" alwaysOnTop={true}>
  這是一個紅色高亮方塊註解。
  </BlockAnnotation>
  <BoxAnnotation min="5 4 2" max="6 3 4" color="#00ff2f" thickness="0.8">
  這是一個綠色盒子註解。
  </BoxAnnotation>
  <LineAnnotation from="7 1 2" to="7 4 2" color="#FFD24C" thickness="0.8">
  這是一根黃色線註解。
  </LineAnnotation>
  <DiamondAnnotation pos="3.5 2.5 2.5" color="#0400ff">
  這是一個藍色菱形註解。
  </DiamondAnnotation>
  <TextAnnotation pos="0.5 2 2.5" color="#00ffcc">
  這是一個青色文字氣泡
  </TextAnnotation>
</GameScene>