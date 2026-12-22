---
item_ids:
  - gregtech:gt.blockmachines:15556
navigation:
  title: 工業碎石機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15556
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---
# 工業碎石機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15556"/>
</GameScene>
<Color id="GREEN">Boldarnator</Color> 是一臺 IV 級多方塊，用於生成並收穫基礎岩石方塊。它可以視為單方塊 <Color id="GREEN">碎石機</Color> 的直接升級版，因為它擁有 300% 速度、只消耗原本 <Color id="BLUE">75%</Color> 的 EU/t，並且每個電壓等級可提供 <Color id="RED">8</Color> 並行。可生成的岩石包括圓石、石頭、黑曜石、玄武岩、深板岩、地獄岩和終界石。機器唯一的要求，是在輸入匯流排中放入對應催化劑和/或程式設計電路。岩漿、水和催化劑在加工過程中 <u>__都不會__</u> 被消耗，因此真正有成本的只有黑曜石配方每次消耗 1 個紅石粉，以及地獄岩配方每次消耗 1 個螢光石粉；其餘內容全部免費。

<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 結構自帶岩漿與水：不再需要額外供應，它們會在結構成型時直接生成

## 搭建
<Color id="GREEN">Boldarnator</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。結構成型後，內部所需的岩漿與水會自動免費生成，因此 <u>__無需手動擺放__</u>。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15556"/><ItemImage id="gregtech:gt.blockmachines:15556"/>
- 50-53 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2"/><ItemImage id="miscutils:gtplusplus.blockcasings.2"/>
- 36 個 <ItemLink id="gregtech:gt.blockframes:81"/><ItemImage id="gregtech:gt.blockframes:81"/>
- 12 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 1+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">Boldarnator</Color> 的每個側面都可以共牆，以節省機械方塊、玻璃、框架和匯流排/倉室，其中也包括兩側的流體槽位。不過若想切換兩側流體的朝向，就必須先把其中一個控制器水平翻轉過來（潛行狀態下用扳手右鍵）。由於沒有任何配方會超過 0.5A 耗電，因此理論上可以讓 <u>__四__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">Boldarnator</Color> 是單方塊 <Color id="GREEN">碎石機</Color> 的直接升級版，因為它擁有 300% 速度、只消耗原本 75% 的 EU/t，並且每個電壓等級可提供 8 並行。

<Color id="GREEN">Boldarnator</Color> 一共有 7 種可用配方，下面按程式設計電路編號列出。其中 5 種完全免費，只需要在輸入匯流排中放入特定的不可消耗催化劑；另外 2 種則分別會為黑曜石和地獄岩消耗紅石粉或螢光石粉。雖然 NEI 裡會把岩漿和水顯示為配方需求，但機器會直接從兩側的內部流體槽中取用，因此不需要在輸入倉裡額外放入。

1. 圓石：免費。
2. 石頭：免費。
3. 黑曜石：每次操作消耗 1 個紅石粉。
4. 玄武岩：免費。輸入匯流排內需要放入靈魂沙和藍冰。
5. 深板岩：免費。輸入匯流排內需要放入靈魂沙和岩漿塊。
6. 地獄岩：每次操作消耗 1 個螢光石粉。
7. 終界石：免費。

<Color id="GREEN">Boldarnator</Color> 對圓石轉矽的產線尤其有用。先把圓石粉碎成沙礫，再進一步粉碎成沙子；隨後電解沙子得到二氧化矽粉，再讓其與鎂粉反應，即可獲得無限供應的矽。副產的氧化鎂粉還可以在閉環系統中電解回鎂粉，幾乎沒有任何損耗，同時順便額外產出一些氧氣。

<Color id="GREEN">Boldarnator</Color> 也很適合為神秘時代樹苗自動化產線供應圓石，因為這些樹苗會自動把圓石轉化為靈魂沙（地獄樹苗）或終界石（終界樹苗）。把靈魂沙離心，可以獲得無限的硝石、煤粉、沙子和石油；把終界石粉離心，則可以獲得無限的鎢酸鹽、鉑金屬粉、沙子和氦氣。關於這一套佈局的影片教程可以看 [這裡](https://www.youtube.com/watch?v=-Xvlm86FScA)。

Boldarnator 的其他用途還包括在 LuV 階段批次生產足夠的黑曜石來製造 <Color id="GREEN">終界採石場</Color>，以及在 UV 階段生產海量圓石來做基岩錠（每錠需要 26,244 個圓石）。