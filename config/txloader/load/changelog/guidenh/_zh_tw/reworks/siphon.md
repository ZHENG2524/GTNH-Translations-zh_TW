---
item_ids:
  - gregtech:gt.blockmachines:15559
navigation:
  title: 行星氣體鑽機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15559
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 行星氣體鑽機
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15559"/>
</GameScene>
<Color id="GREEN">行星氣體鑽機（PGS）</Color> 是一臺 IV 級多方塊，用於從木星、土星、天王星和海王星這些氣態巨行星中無限抽取氣體。<Color id="GREEN">PGS</Color> 和流體鑽井機 <ItemImage id="gregtech:gt.blockmachines:149"/> 類似，只不過它必須建在這些行星上空的空間站裡。每顆氣態巨行星都有 4 種可抽取氣體，但同一時間只能抽其中一種。透過調整輸入匯流排中的程式設計電路數值，可以改變 <Color id="GREEN">PGS</Color> 的抽取深度，從而切換目標氣體。升級加熱線圈和能源倉，都可以提高機器的抽取速率（L/s）。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除了結構以外，還有以下改動：
> - 線圈分級：每升一級線圈，額外獲得 +10% 速度加成（加算）
> - 基礎速度翻倍：相較舊結構，基礎處理速度翻倍
> - WAILA 提示增強：懸停控制器時，現在會顯示當前速度加成與線圈等級

## 搭建
<Color id="GREEN">PGS</Color> 有一個分級結構部件。加熱線圈決定機器的速度加成。倉室和匯流排可以替換結構上的任意一塊 <Color id="GREEN">行星虹吸機械方塊</Color>，但每一種倉室都必須且只能放 1 個，能源倉也不例外。不支援多安能源倉和雷射靶倉。輸入匯流排中的採礦管道既不會被控制器消耗，也不會真正放入世界，所以 <Color id="GREEN">PGS</Color> 並不需要與下方的氣態巨行星保持直線視野。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並使用子通道 `coil` 指定加熱線圈等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15559"/><ItemImage id="gregtech:gt.blockmachines:15559"/>
- 184 個 <ItemLink id="gtnhintergalactic:gassiphoncasing"/><ItemImage id="gtnhintergalactic:gassiphoncasing"/>
- 93 個 <ItemLink id="gregtech:gt.blockframes:316"/><ItemImage id="gregtech:gt.blockframes:316"/>
- 12 個加熱線圈（分級） <ItemLink id="gregtech:gt.blockcasings5:13"/><ItemImage id="gregtech:gt.blockcasings5:13"/>
- 6 個 <ItemLink id="bartworks:bw.werkstoffblockscasingadvanced.01:88"/><ItemImage id="bartworks:bw.werkstoffblockscasingadvanced.01:88"/>
- 1 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">PGS</Color> 的每個側面都可以共牆，以節省機械方塊、加熱線圈和倉室。沒有任何配方會使用超過 1A 的電流，因此可以讓 <u>__一__</u> 個能源倉同時為 <u>__兩__</u> 甚至 <u>__四__</u> 臺機器供電。

## 空間站
<Color id="GREEN">PGS</Color> 必須建在環繞氣態巨行星執行的空間站上。<Color id="BLUE">空間站</Color> 的建造方法是：發射火箭進入太空，點選目標行星，然後在右側出現「這裡可以建立空間站！」字樣的位置按下 <Color id="BLUE">建立空間站</Color> 按鈕。按下按鈕時，玩家必須把所需材料放在自己的背包裡，不能放在背包模組容器或壓縮箱中。建立完成後，這座空間站會像衛星一樣顯示在銀河系地圖上。

- 木星：1 個 EV 機械外殼、4 個 EV 電路、6 個玻璃板、231 個裝飾鎳塊
- 土星：1 個 LuV 機械外殼、4 個 LuV 電路、6 個玻璃板、231 個裝飾秘銀塊
- 天王星：1 個 LuV 機械外殼、4 個 LuV 電路、6 個玻璃板、231 個裝飾鎢塊
- 海王星：1 個 ZPM 機械外殼、4 個 ZPM 電路、6 個玻璃板、231 個裝飾精金塊

雖然 NEI 和銀河系地圖都不會直接顯示，但每顆氣態巨行星其實都有自己的等級。如果火箭等級太低，玩家即便已經成功建立了空間站，也依然看不到、也無法飛往那顆行星對應的空間站。

<Color id="BLUE">空間站</Color> 初始面積很小，而且重力體驗非常彆扭。不過你可以把它擴建到任意大小，也可以自己搭牆和屋頂，免得一不小心飛出站外。空間站沒有氧氣，所以最好多帶幾個氧氣罐；若打算長期駐留，則建議帶上氧氣收集器和氧氣壓縮機。離開空間站的方式則是從發射臺再次發射火箭。滿燃料火箭的往返油量綽綽有餘，但保險起見，帶個燃料裝載機和一些額外火箭燃料也不是什麼壞事。

## 使用
<Color id="GREEN">PGS</Color> 可以從木星、土星、天王星和海王星中無限抽取氣體。不過它一次只能抽取 1 種氣體，而且不同氣體都有最低電壓等級要求；機器本身的超頻也只能透過升級能源倉實現。透過調整輸入匯流排中的程式設計電路數值，可以改變 <Color id="GREEN">PGS</Color> 的抽取深度，從而切換具體抽取哪一種氣體。

抽取深度同樣決定機器的輸入需求。輸入匯流排所需的採礦管道數量為 $$\text{深度} \times 64$$，基礎功耗為 $$\text{深度} \times 4^{T+2}$$，其中 $$T$$ 為氣態巨行星的等級。舉例來說，在木星抽取氦氣需要 128 根採礦管道，基礎功耗則為 2,048 EU/t，也就是 1A EV。無論如何超頻，機器所需的安培數都不會改變。

氣體的抽取速率（L/s）取決於目標行星、氣體種類以及可用供電，如下所示。<Color id="GREEN">PGS</Color> 的基礎執行速度為 200%，並且每升一級加熱線圈額外獲得 +10% 速度加成；不過下面列出的速率 <Color id="RED">未計入</Color> 線圈加成。

| 加熱線圈 | 速度 |
|--------------- | --------------- |
| 白銅 | 210% |
| 坎塔爾合金 | 220% |
| 鎳鉻合金 | 230% |
| TPV 合金 | 240% |
| HSS-G | 250% |
| HSS-S | 260% |
| 矽岩 | 270% |
| 矽岩合金 | 280% |
| 三元金屬 | 290% |
| 通流琥珀金 | 300% |
| 覺醒龍 | 310% |
| 無盡 | 320% |
| 海珀珍 | 330% |
| 永恆 | 340% |

| 行星 | 等級 | 深度 1 | 深度 2 | 深度 3 | 深度 4 |
| --------------- | --------------- | --------------- | --------------- | --------------- | --------------- |
| 木星 | T3 | 氫 15,000 L/s | 氦 500 L/s | 氮 300 L/s | 氧 200 L/s |
| 土星 | T5 | 氫 18,000 L/s | 氦 800 L/s | 氧 500 L/s | 液態氧 150 L/s |
| 天王星 | T5 | 氘 5,000 L/s | 氖 450 L/s | 氬 250 L/s | 氪 100 L/s |
| 海王星 | T6 | 氚 3,000 L/s | 氦-3 500 L/s | 氨 400 L/s | 氙 350 L/s |