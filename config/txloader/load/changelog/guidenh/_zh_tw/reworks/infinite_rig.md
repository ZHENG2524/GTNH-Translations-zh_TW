---
item_ids:
  - gregtech:gt.blockmachines:15567
navigation:
  title: 無盡流體鑽機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15567
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 無盡流體鑽機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15567"/>
</GameScene>
<Color id="GREEN">無盡流體鑽機（IFDR）</Color> 是一臺 UHV 級多方塊，用於抽取基岩下方的大型地下流體儲層。每個儲層的範圍固定為 8x8 個普通區塊，而流體種類與總儲量會因維度或星球不同而有極大差異。你可以手持 <Color id="GREEN">探礦儀</Color> 對基岩右鍵，或直接使用 <Color id="GREEN">地震勘探者</Color>，來探明地下流體儲層並把結果記錄進 JourneyMap。<Color id="GREEN">IFDR</Color> 可以對整個儲層進行無限量抽取，而實際抽取速率則取決於高於最低能源倉等級的檔位數，以及當前仍位於有效開採區間內的剩餘儲量。抽出的流體可以透過長距離流體管道、ME 量子環或終界儲罐運回基地。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 更多並行：能源倉每高於 UHV 一級，就額外提供 +2 並行

## 搭建
<Color id="GREEN">IFDR</Color> 沒有分級結構部件。採礦管道可直接放入控制器，也可額外放入輸入匯流排。機器會在結構中央正下方的世界中真實生成採礦管道，並一路筆直向下鑽到基岩，沿途破壞碰到的一切方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，而且只允許安裝 <u>__一個__</u> 普通能源倉。<Color id="GREEN">IFDR</Color> 的不同執行檔位也各自有最低電壓要求。玻璃可以使用任意等級，且不會影響機器執行。別忘了給機器搭個頂蓋，避免它在雨裡直接炸掉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15567"/><ItemImage id="gregtech:gt.blockmachines:15567"/>
- 90-103 個 <ItemLink id="gregtech:gt.blockcasings8:2"/><ItemImage id="gregtech:gt.blockcasings8:2"/>
- 38 個 <ItemLink id="gregtech:gt.blockframes:129"/><ItemImage id="gregtech:gt.blockframes:129"/>
- 20 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings8:7"/><ItemImage id="gregtech:gt.blockcasings8:7"/>
- 12 個 <ItemLink id="tectech:gt.blockcasingsTT:3"/><ItemImage id="tectech:gt.blockcasingsTT:3"/>
- 9 個 <ItemLink id="gregtech:gt.blockcasings9"/><ItemImage id="gregtech:gt.blockcasings9"/>
- 8 個 <ItemLink id="gregtech:gt.sheetmetal:397"/><ItemImage id="gregtech:gt.sheetmetal:397"/>
- 1 個能源倉（任意中子採礦機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意中子採礦機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0-1 個輸入匯流排（任意中子採礦機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出倉（任意中子採礦機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">IFDR</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。由於機器只消耗 0.875A，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
啟用後，<Color id="GREEN">IFDR</Color> 會先把採礦管道一路向下部署到基岩。這一步根據機器當前所處的 Y 高度不同，可能要花幾秒鐘。若中途需要立即停下，可以在控制器介面中按下 `abort and retract mining pipes`（中止並回收採礦管道）按鈕。由於結構 <u>__不能__</u> 安裝輸出匯流排，回收的採礦管道會直接退回控制器內部槽位。無論是部署還是回收採礦管道，機器在這兩個階段都不會抽取流體。

你可以透過程式設計電路來主動跳過接近枯竭的地下流體儲層/區塊。當單次操作（循環）的產液量低於程式設計電路編號時，<Color id="GREEN">IFDR</Color> 會自動停止執行並收回採礦管道。

<Color id="GREEN">無盡流體鑽機</Color> 與其他鑽機最大的不同，是它會在 UHV 基礎上每高一個能源倉等級就額外多出 2 並行，如下表所示。電力面板有時可能仍只顯示 1 並行，但實際泵速會按真實並行正確提升。

|   | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |
| 並行 | 1 | 3 | 5 | 7 | 9 | 11 | 13 |