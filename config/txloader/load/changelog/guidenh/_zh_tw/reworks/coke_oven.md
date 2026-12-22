---
item_ids:
  - gregtech:gt.blockmachines:236
  - gregtech:gt.blockmachines:237
  - gregtech:gt.blockcasings12:0
navigation:
  title: 焦爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:236
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 焦爐
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:236"/>
</GameScene>
<Color id="GREEN">焦爐</Color> 是一臺石器時代級多方塊，用於把原木燒成木炭，以及把煤精煉成焦炭。每個原木或煤的處理時間都是 90 秒，並會額外產出 <Color id="GREEN">雜酚油</Color>。雜酚油可以作為原版熔爐、Railcraft 鍋爐、大型鍋爐等裝置的燃料，也能高效製作火把，還能在蒸餾室、釀造室或蒸餾塔中加工成潤滑油。到了 MV 階段，<Color id="GREEN">焦爐</Color> 會被 <Color id="GREEN">熱解爐</Color> <ItemImage id="gregtech:gt.blockmachines:15543"/> 和 <Color id="GREEN">高階焦爐</Color> <ItemImage id="Railcraft:machine.alpha:12"/> 取代。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> 新自動化：焦爐現在使用專用的 <Color id="RED">焦爐倉</Color> 實現自動化
> 共牆：由於它現在屬於 GT 多方塊，因此可以共牆擺放

## 搭建
<Color id="GREEN">焦爐</Color> 是一箇中空立方體，外殼由 <Color id="GREEN">焦爐磚塊</Color> 構成，並在其中一側放置控制器。你可以直接透過控制器介面手動操作 <Color id="GREEN">焦爐</Color>，也可以使用 <Color id="RED">焦爐倉</Color> <ItemImage id="gregtech:gt.blockmachines:237"/> 來自動輸入原料和匯出產物。<Color id="RED">焦爐倉</Color> 可以替換結構中任意位置的任意一塊焦爐磚塊，並有三種模式可切換：輸入、物品輸出和流體輸出。用螺絲刀右鍵倉室可切換模式，用扳手右鍵可旋轉朝向。焦爐倉本身沒有內部庫存，因此破壞它時不會掉物，也不會虛空流體，只有控制器會這樣。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

若一臺 <Color id="GREEN">焦爐</Color> 安裝 3 個倉室，則總共需要 114 個焦爐磚塊（按錠計）、54 個鐵和 18 個青銅。製作這些磚塊本身還需要 190 個沙子、114 個黏土，以及木製模具 38 次耐久。儘管如此，仍強烈建議你在前期多備一些材料，方便額外再搭幾臺焦爐。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:236"/><ItemImage id="gregtech:gt.blockmachines:236"/>
- 0-25 個 <ItemLink id="gregtech:gt.blockmachines:237"/><ItemImage id="gregtech:gt.blockmachines:237"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockcasings12"/><ItemImage id="gregtech:gt.blockcasings12"/>

### 共牆
<FloatingImage src="../assets/reworks/coke_oven_wallshare.png" displayWidth="128" align="right">
  <ImageAnnotation>
    四臺共牆焦爐的範例
  </ImageAnnotation>
</FloatingImage>
<Color id="GREEN">焦爐</Color> 的每一個側面都可以共牆，從而節省焦爐磚塊與焦爐倉數量。非常推薦這樣擺，因為它能顯著節約資源，也能減少所需倉室數。舉例來說，右圖中的四臺焦爐就共用了結構中央的同一個焦爐倉。

## 使用
<Color id="GREEN">焦爐</Color> 最常見的用途是把原木燒成木炭，不過它也有一些比較偏門的用法，詳見下表。前期獲取大量原木的好辦法之一是種 <Color id="GREEN">盆景樹</Color>：對作物桿右鍵任意原版樹苗即可生成，其中雲杉和叢林木通常更好，因為單次收穫產量更高。另一種辦法則是製作一把匠魂伐木斧，反覆砍伐神聖橡木等大型樹木，這類樹一次就可能掉出上千原木。神聖橡木會自然生成在 Sacred Springs 生物群系中，其樹苗也可透過任務書獎勵獲取。

<Color id="GREEN">焦爐</Color> 還可以把煤精煉成焦炭。焦炭的燃燒時間是煤的兩倍，並且在 <Color id="GREEN">磚高爐</Color> <ItemImage id="gregtech:gt.blockmachines:140"/> 中鍊鋼時速度會快 33%。仙人掌焦炭和甘蔗焦炭則是類似的可再生替代品，不過它們的能量密度明顯低得多。下面這張表總結了所有可用配方，這些配方在 NEI 裡也都能直接檢視。

| 時長 | 輸入（燃燒時間） | 輸出（燃燒時間） | 副產物（燃燒時間） |
| --------------- | --------------- | --------------- | --------------- |
| 90 秒 | 1 個原木（300） | 1 個木炭（1,600） | 250L 雜酚油（1,600） |
| 90 秒 | 1 個煤（1,600） | 1 個焦炭（3,200） | 500L 雜酚油（3,200） |
| 810 秒 | 1 個煤炭塊（16,000） | 1 個焦炭塊（32,000） | 4,500L 雜酚油（28,800） |
| 25 秒 | 1 個仙人掌（50） | 1 個仙人掌炭（400） | 30L 雜酚油（192） |
| 25 秒 | 1 個仙人掌炭（400） | 1 個仙人掌焦炭（800） | 30L 雜酚油（192） |
| 25 秒 | 1 個甘蔗（50） | 1 個甘蔗炭（400） | 30L 雜酚油（192） |
| 25 秒 | 1 個甘蔗炭（400） | 1 個甘蔗焦炭（800） | 30L 雜酚油（192） |


## 雜酚油
<Color id="GREEN">雜酚油</Color> 是幾乎所有焦爐配方都會產出的副產物。你可以用桶、流體單元、匠魂焦黑容器、超級儲罐等方式手動取出雜酚油，也可以透過連接在焦爐倉上的流體管道實現自動抽取。儲存方面，則可以使用 Railcraft 蓄水器、超級儲罐或任何其他流體儲罐。雜酚油既能在原版熔爐、Railcraft 鍋爐、大型鍋爐等多種裝置中作為燃料，也能高效製作火把，或進一步蒸餾成潤滑油。

當內部沒有足夠空間繼續容納雜酚油或木炭/焦炭時，焦爐會自動停機。因此你必須定期清空它，機器才能持續執行。這既可以手動完成，也可以自動化，後文會給出自動化範例。若只是想立刻把雜酚油清掉，也可以直接拆掉再重新放置控制器。

# 自動化
藉助焦爐倉，<Color id="GREEN">焦爐</Color> 可以做到完全自動化，如下方範例所示。焦爐倉不會從相鄰容器中主動拉取物品，但會主動向外推出，因此真正需要的通常只是一個漏斗，或一個輸送帶模組。如果你用的是後者，請把輸送帶模組設為 <Color id="GREEN">IMPORT</Color>，因為它大機率接在物品管道上，而不是直接連在庫存方塊上。

<GameScene width="420" height="280" zoom={3} interactive={true}>
  <ImportStructure src="../assets/reworks/coke_oven.snbt" />
  <ImportPonder src="../assets/reworks/coke_oven.json"/>
</GameScene>