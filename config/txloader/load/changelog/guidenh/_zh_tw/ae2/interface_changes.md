---
navigation:
  title: 介面終端改動
  parent: ae2.md
  icon: appliedenergistics2:item.ItemMultiPart:480
categories:
    - Applied Energistics 2
author: Skorched
date: 2026-05-27
---

# 介面終端改動

當一個大型 ME 網路裡擺了幾十個介面時，管理它們一直都像是在猜謎。所有東西看起來都差不多，介面擁擠幾乎不可避免。為了解決這個問題，2.9 做了下面這些調整：

- **分組標題中的方塊圖示**：每一組介面現在都會顯示對應介面方塊的小圖示，你可以一眼區分普通 <ItemImage id="appliedenergistics2:tile.BlockInterface"/> ME 介面和雙重 <ItemImage id="ae2fc:fluid_interface"/> ME 二合一介面。
- **優先順序提示**：把滑鼠停在介面圖示上時，會顯示該方塊名稱、當前優先順序，以及這一組裡共有多少個介面。
- **錯誤類型樣板高亮**：如果你不小心把流體樣板放進普通 ME 介面，那麼這個槽位會在 ME 介面介面和介面終端裡都亮紅。
- **從終端隱藏介面**：對任意介面條目的高亮按鈕按 `Alt + 單擊`，就能切換它在介面終端中的可見性。和舊版隱藏方式一樣，它仍然連接在你的網路上，只是不再佔介面空間。
- **顯示隱藏介面開關**：新增了一個側邊欄按鈕，可以一次性顯示所有已隱藏介面，方便你集中管理，而不用一個個跑過去看。
- **幽靈電路與非消耗品顯示**：GT 機器以及合成輸入匯流排/緩衝會把自己的配方配置也寫進終端名稱中，例如 <Color id="GREEN">_機器名稱_ [24] {擠壓模具（桿）}</Color>。這一行為可以在 `config/GregTech/Machines` 中完整配置。