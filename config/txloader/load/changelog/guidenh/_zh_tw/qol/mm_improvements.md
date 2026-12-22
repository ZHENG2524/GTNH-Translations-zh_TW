---
navigation:
  title: 物質操縱者改進
  parent: qol.md
  icon: matter-manipulator:itemMatterManipulator3
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 物質操縱者改進

<Color id="GREEN">物質操縱者</Color> <ItemImage id="matter-manipulator:itemMatterManipulator3" /> 這次也迎來了一些很不錯的改進，下面分開說明。

# 高階複製（Smart Copy）

複製/貼上的環形選單現在新增了一個 <Color id="BLUE">__高階選項__</Color> 子選單，裡面有 3 個新開關：

- __連結到外部集線器（MKII+）__：複製那些連到複製區域__外部__集線器的無線聯結器時，貼上後的聯結器仍會保持與該集線器的連結。
- __自動 P2P 介面（MKII+）__：把 ME 介面自動替換成 P2P ME 介面通道。原始結構會獲得「輸入端」通道，貼上出來的結構會得到「輸出端」通道，而且頻率會自動匹配。樣板會保留在原位置，因此你可以快速複製一整套都回連到同一組樣板的處理佈局。（這也支援流體 P2P 通道。）
- __自動代理 CRIB（MKIII）__：把複製結構中的 <Color id="RED">樣板輸入匯流排</Color> 自動替換成 <Color id="BLUE">樣板輸入鏡像</Color>，並回連到原來的匯流排。這個連結同樣是自動完成的。

<FloatingImage src="../assets/qol/mm_smart.png" wrap="square" align="left" displayWidth="256">
  <ImageAnnotation>
    新的高階複製選單
  </ImageAnnotation>
</FloatingImage>
<br clear="all"/>

# 裝飾方塊支援

如果你特別沉迷 Carpenter's Blocks、Project Red 或 Forge Microblocks，現在 <Color id="GREEN">物質操縱者</Color> 也已經完整支援它們了。

過去複製貼上這些方塊幾乎不可能正確還原；現在不僅朝向能保留，裝飾覆蓋也會一併儲存下來。

## OpenComputers 線纜支援

線纜模式現在也支援 OpenComputers 線纜。先右鍵選取一根線纜，然後像鋪設 GregTech 或 Applied Energistics 線纜那樣直接拉線即可。