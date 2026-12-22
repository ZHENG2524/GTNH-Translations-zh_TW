---
navigation:
  title: 現場工程師工具箱
  parent: qol.md
  icon: gregtech:gt.Item_Toolbox
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 現場工程師工具箱

作為統一化改動的一部分，現在新增了強化版的 <Color id="GREEN">現場工程師工具箱</Color> <ItemImage id="gregtech:gt.Item_Toolbox" />。

它可以看作是工業時代 2 工具箱的直接升級版，而且帶來了不少實用功能。

工具箱裡為各種工具準備了專用槽位，還有一個獨立電池槽，讓你在外也能隨時充電！只要裡面裝著電池，你也可以把整個工具箱直接丟進機器裡一起充。

另外還提供了 6 個額外槽位，想隨身帶什麼都行。<Color id="BLUE">電烙鐵</Color> 會自動從這些槽位裡取用焊接材料。

按下 _<KeyBind id="key.pickItem" />_（預設：滑鼠中鍵）會開啟一個環形選單，讓你選擇要使用的工具。這樣你就能 _不把工具拿出工具箱_ 直接使用它；工具箱會臨時表現成那把工具，而耐久損耗或耗電也都會直接結算到對應工具上。

如果你在看著一個需要特定工具的方塊時按下 _<KeyBind id="key.pickItem" />_（預設：滑鼠中鍵），並且工具箱裡正好存著對應工具，就會直接切出來，跳過環形選單。比如你在看 <Color id="GREEN">錫導線</Color> 時，它就會直接切出你存放的剪線鉗。

右鍵維護倉時，它也會像原版 IC2 工具箱那樣直接進行維修。

調整程式設計電路 <ItemImage id="gregtech:gt.integrated_circuit" /> 時，即使螺絲刀並沒有拿在手上，系統也會自動去你的工具箱裡找。

帶有「模式」的工具（比如扳手上的 <Color id="BLUE">線模式</Color>）只要當前已被選中，也可以直接在工具箱中切換。

<RecipeFor id="gregtech:gt.Item_Toolbox"/>

<FloatingImage src="../assets/qol/toolbox_ui.png" wrap="inline" align="left" displayWidth="256">
  <ImageAnnotation>
    新工具箱的內部介面
</ImageAnnotation>
</FloatingImage>

<FloatingImage src="../assets/qol/toolbox_radial.png" wrap="square" align="left" displayWidth="256">
  <ImageAnnotation>
    新工具箱的環形選單
  </ImageAnnotation>
</FloatingImage>