---
navigation:
  parent: /items_blocks_index.md
  title: 樣板
  icon: appliedenergistics2:item.ItemMultiMaterial:52
  position: 410
categories:
- tools
item_ids:
- appliedenergistics2:item.ItemMultiMaterial:52
---

# 樣板

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:52" scale="4" />

樣板可在<ItemLink id="appliedenergistics2:item.ItemMultiPart:340" />中以空白樣板製作而得，可裝入<ItemLink id="appliedenergistics2:tile.BlockInterface" />和<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />。

有若干種不同的樣板，分別為不同處理方式設計：

*   <ItemLink id="appliedenergistics2:item.ItemEncodedPattern" />能編碼工作台的配方。可將此類樣板直接放入<ItemLink id="appliedenergistics2:tile.BlockMolecularAssembler" />以令其在收到材料時自動合成，但它們的主要用途是放在與分子裝配室相鄰的<ItemLink id="appliedenergistics2:tile.BlockInterface" />中。ME介面在此情況下有特殊行為，會將相關樣板和材料輸入相鄰裝配室。因為裝配室會將產物自動彈出到相鄰容器，相鄰放置的裝配室和ME介面就是自動化合成樣板所需的一切了。

***

*   <ItemLink id="appliedenergistics2:item.ItemEncodedUltimatePattern" />則是自動合成的靈活性所在。它們是最通用的樣板類型，簡單來說，「如果ME介面將這些材料輸出到相鄰容器，則ME系統會在未來某時間點收到這些物品」。它們是配合幾乎所有其他模組機器（或者說熔爐類的機器）自動合成的方式。原因在於它們非常通用，且完全不關心輸出材料和輸入產物間發生了什麼。你大可做些古怪透頂的事，比如將材料輸入一整條複雜工廠產線進行分揀，再從無限生產的農場中運出其他材料，列印出一整篇《蜜蜂總動員》的劇本；只要ME系統能拿到樣板指明的產物，它就完全不會關心這些。實際上，它甚至不會關心材料和產物之間有沒有聯絡。你可以告訴系統「1x 櫻花木板 = 1x 地獄之星」，然後讓凋零農場每接收到一個櫻花木板時殺一隻凋零即可，完全不會出任何問題。

多個擁有相同樣板的<ItemLink id="appliedenergistics2:tile.BlockInterface" />會並行工作，並且，還可以設定諸如「8x 圓石 = 8x 石頭」的配方，而非「1x 圓石 = 1x 石頭」：ME介面每次執行都會向燒煉設施輸入8個圓石而非每次1個。

本分支還新增了<ItemLink id="appliedenergistics2:item.ItemMultiPart:473" />。將兩個樣板重複器安裝在不同 ME 網路上並讓它們彼此相對，然後用石英扳手右擊其中一個，在**供應者**與**存取者**模式之間切換。供應者會從正對面的網路同步合成樣板和可合成物品，使另一側網路也能用於自動合成。兩個重複器都必須連接到已供電的 ME 網路。

## 配方

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:52" />