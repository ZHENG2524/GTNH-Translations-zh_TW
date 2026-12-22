---
item_ids:
  - gregtech:gt.blockmachines:12791
navigation:
  title: 高溫氣冷反應爐
  parent: multis.md
  icon: gregtech:gt.blockmachines:12791
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-31
---

# 高溫氣冷反應爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:12791" />
</GameScene>

<Color id="GREEN">高溫氣冷反應爐（HTGR）</Color> 是一臺 IV 級多方塊裂變增殖反應爐，用於讓 <Color id="GREEN">TRISO 燃料球</Color> <ItemImage id="kubatech:htgr_item_triso_fuel:1"/> 在反應爐中衰變，並回收其中極有價值的副產物。<Color id="GREEN">HTGR</Color> 啟動時至少需要預先填入 100 個 TRISO 燃料球和 51,200L 氦氣；但若內部燃料球數量低於上限 10,000 個，或氦氣低於上限 512,000L，機器效率就會下降，同時耗電顯著上升。你還可以額外提供 IC2 冷卻液和/或蒸餾水，大幅加快衰變過程，把單次執行的最長時間從 1,000 秒壓縮到僅 10 秒。每次執行開始時，<Color id="GREEN">HTGR</Color> 最多會消耗當前 TRISO 燃料球總量的 0.14% 和當前氦氣總量的 0.05%；之後則以最低僅 1,536 EU/t 的耗電，連續 10 秒輸出最多 5,000 L/t 的熱冷卻劑和 160,000 L/t 的蒸汽。產出的 <Color id="GREEN">枯竭 TRISO 燃料球</Color> 可以送入 <Color id="GREEN">工業離心機</Color> 回收，取回大部分原始原料，並額外得到諸如 <Color id="GREEN">陽光化合物</Color>、<Color id="GREEN">銦</Color>、<Color id="GREEN">鎦粉</Color> 和 <Color id="GREEN">鑭</Color> 等副產物。滿效率狀態下，燃料吞吐量最高可達每小時 5,094 個 TRISO 燃料球。

這些熱冷卻劑可以送入 <Color id="GREEN">熱交換器</Color> <ItemImage id="gregtech:gt.blockmachines:15557"/>、<Color id="GREEN">大型熱交換器</Color> <ItemImage id="gregtech:gt.blockmachines:1154"/> 或 <Color id="GREEN">特大熱交換機</Color> <ItemImage id="gregtech:gt.blockmachines:31079"/> 來產出過熱蒸汽，也可以送入 <Color id="GREEN">超級熱交換機</Color> 產出超臨界蒸汽；隨後再由大型蒸汽渦輪發電。滿效率時，這條鏈路的總發電能力可以輕鬆超過 111A 的 LuV 功率。

<Color id="GREEN">HTGR</Color> 與 <Color id="RED">釷高溫反應爐（THTR）</Color> 很相似，但兩者定位不同：<Color id="RED">THTR</Color> 執行時間更長，幾乎不產出副產物；換句話說，<Color id="GREEN">HTGR</Color> 更適合拿來刷資源，而 <Color id="RED">THTR</Color> 更偏向純發電。

<br clear="all"/>

## 搭建：

<Color id="GREEN">HTGR</Color> 由四個彼此獨立的結構組成，而且它們相對控制器的位置完全固定，四部分缺一不可。中間那顆巨大的紫色球體是 <Color id="GREEN">反應爐本體</Color>，頂部的輸入匯流排用於放入 TRISO 燃料球，底部的輸出匯流排用於匯出 <Color id="GREEN">枯竭 TRISO 燃料球</Color> <ItemImage id="kubatech:htgr_item_burned_triso_fuel:3"/>。中央那座較高的豎直結構是 <Color id="GREEN">主冷卻塔</Color>，側面輸入倉接收 IC2 冷卻液，頂部輸出倉排出熱冷卻劑。邊緣那座較矮的豎直結構是 <Color id="GREEN">副冷卻塔</Color>，頂部附近的輸入倉接收蒸餾水，底部附近的輸出倉排出蒸汽。氦氣輸入倉、能源倉和維護倉都只能放在結構中心泵上方的那三格頂層機械方塊裡。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，而且普通能源倉也只能安裝 <Color id="RED">一個</Color>。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:12791"/><ItemImage id="gregtech:gt.blockmachines:12791"/>
- 273 個 <ItemLink id="gregtech:gt.blockcasings13:3"/><ItemImage id="gregtech:gt.blockcasings13:3"/>
- 272 個 <ItemLink id="gregtech:gt.blockcasings10:3"/><ItemImage id="gregtech:gt.blockcasings10:3"/>
- 164 個 <ItemLink id="gregtech:gt.blockframes:81"/><ItemImage id="gregtech:gt.blockframes:81"/>
- 162 個 <ItemLink id="gregtech:gt.blockcasings13:1"/><ItemImage id="gregtech:gt.blockcasings13:1"/>
- 45 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 41 個 <ItemLink id="gregtech:gt.blockcasings13:2"/><ItemImage id="gregtech:gt.blockcasings13:2"/>
- 30 個 <ItemLink id="gregtech:gt.blockcasings2:14"/><ItemImage id="gregtech:gt.blockcasings2:14"/>
- 24 個 <ItemLink id="gregtech:gt.blockcasings13"/><ItemImage id="gregtech:gt.blockcasings13"/>
- 23 個 <ItemLink id="gregtech:gt.blockcasings:5"/><ItemImage id="gregtech:gt.blockcasings:5"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings13:4"/><ItemImage id="gregtech:gt.blockcasings13:4"/>
- 17 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 3 個 <ItemLink id="gregtech:gt.blockcasings2:10"/><ItemImage id="gregtech:gt.blockcasings2:10"/>
- 2 個 <ItemLink id="gregtech:gt.blockcasings2:11"/><ItemImage id="gregtech:gt.blockcasings2:11"/>
- 1 個 <ItemLink id="gregtech:gt.blockcasings2:6"/><ItemImage id="gregtech:gt.blockcasings2:6"/>
- 1 個能源倉（泵上方任意頂層機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（泵上方任意頂層機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個輸入匯流排（接收 TRISO 燃料球） <ItemImage id="gregtech:gt.blockmachines:70" />
- 3 個輸入倉（分別接收 IC2 冷卻液、蒸餾水和氦氣） <ItemImage id="gregtech:gt.blockmachines:50" />
- 1 個輸出匯流排（輸出枯竭 TRISO 燃料球） <ItemImage id="gregtech:gt.blockmachines:80" />
- 2 個輸出倉（分別輸出熱冷卻劑和蒸汽） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆：

由於匯流排/倉室位置限制極強，而且控制器既不能旋轉也不能鏡像，<Color id="GREEN">HTGR</Color> 基本無法共牆。哪怕只是反應爐球體本身，也因為結構並非完全對稱而無法直接共享。

## 使用：

<Color id="GREEN">HTGR</Color> 有兩種執行模式，可以在機器空閒時用螺絲刀右鍵控制器切換：

- 常規模式：把 TRISO 燃料球和氦氣存入機器內部，並在滿足最低條件後自動開始執行。
- 清空模式：把內部快取的所有 TRISO 燃料球全部退回輸出匯流排。

<Color id="GREEN">HTGR</Color> 依靠氦氣來穩定反應爐內 TRISO 燃料球的裂變衰變。IC2 冷卻液和蒸餾水都不是強制輸入，但非常推薦，因為它們能顯著加快衰變速度，幫助你更快消耗燃料並收割副產物。最終產物是 <Color id="GREEN">枯竭 TRISO 燃料球</Color>，可在工業離心機中回收，取回部分原材料以及若干額外副產物。若提供了 IC2 冷卻液，則會按比例轉換為熱冷卻劑；若提供了蒸餾水，則會按比例轉換為蒸汽。兩者的輸出規模都與當前內部 TRISO 燃料球和氦氣儲量相關。

## 燃料：

<Color id="GREEN">HTGR</Color> 使用的燃料是 <Color id="GREEN">TRISO 燃料球</Color>，<Color id="RED">不是</Color> TRISO 燃料丸。總共有 9 種不同的 TRISO 燃料球，而且它們在必要時可以同時混裝在同一臺機器裡。機器至少要有 100 個 TRISO 燃料球才能開始執行；但若數量低於上限 10,000 個，機器效率就會下降，具體可由下式和下圖看出。

不同 TRISO 燃料球會根據其材料不同，攜帶各自獨立的材料屬性。在 NEI 提示框中，它們會以 `Properties: [x], [y], [z]` 的形式顯示，其中 x、y、z 分別對應基礎值、倍率和指數。這三項屬性會直接影響發電規模和處理時長，後文會進一步說明。

機器一旦開始執行，中途不能繼續提升效率，而且效率上限始終不能超過 100%。每出現一個維護問題，最大效率還會額外下降 20%。

<Latex formula="\text{效率} = \Biggl( 0.1 + 0.9 \Bigl( 1 - \Bigl(1 - \frac{\text{TRISO 燃料球}}{10,000}\Bigr)^3 \Bigr) \Biggr) \times 100\%"/>

<FunctionGraph title="HTGR 內部 TRISO 燃料球數量對應的效率" xRange="0..10000" domain="0..100" xLabel="TRISO 燃料球" yLabel="效率 (%)">
<Plot expr="(0.1 + 0.9 * (1 - (1 - (x)/(10000))^3)) * 100" color="#ff55ff"/>
</FunctionGraph>

<Color id="GREEN">HTGR</Color> 的效率會直接影響每次執行的持續時間，同時也會與燃料球材料屬性共同作用，如下式所示：

<Latex formula="\text{執行時長（秒）} = (100 + (900 \times \text{效率})) \times \eta">
  其中：
  $$\eta$$：處理時間修正值
</Latex>
<Latex formula="\eta = \frac{1}{e^2}">
  其中：
  $$\eta$$：處理時間修正值
  $$e$$：所用 TRISO 燃料球的指數屬性
</Latex>

效率同樣會直接影響每次執行中被消耗的 TRISO 燃料球數量，如下式所示。單次執行最多會消耗 14.15 個 TRISO 燃料球；但在 <Color id="RED">不使用額外冷卻劑</Color> 時，燃料消耗速率固定為每小時 51 個，因為執行時長和單次消耗量會隨效率線性縮放。

<Latex formula="-\text{每次執行消耗燃料球} = \text{TRISO 燃料球} \times \frac{\pi - 3}{100} \times \text{效率}"/>

<Color id="GREEN">HTGR</Color> 會按完全相同的數量產出 <Color id="GREEN">枯竭 TRISO 燃料球</Color>。將這些燃料球送去離心後，可以獲得各種很有價值的副產物。大部分輸入材料都會返還，便於繼續製作新燃料，同時還會給出若干額外產物。比較重要的例子包括：螢光石類 TRISO 燃料球會產出陽光化合物，銀類 TRISO 燃料球會產出銦，釷類 TRISO 燃料球會產出鎦，而銫類 TRISO 燃料球則會產出鑭。

## 冷卻劑：

<Color id="GREEN">HTGR</Color> 唯一 <Color id="RED">強制需要</Color> 的冷卻介質是氦氣。機器至少需要 51,200L 氦氣才能啟動；若內部氦氣少於上限 512,000L，機器耗電就會升高，具體如下式所示。它的最大耗電為 61,440 EU/t，最低則為 1,536 EU/t。每次執行開始時，<Color id="GREEN">HTGR</Color> 都會精確消耗當前氦氣總量的 0.05%，因此反應爐必須長期緩慢補充氦氣。

<Latex formula="-\text{EU/t} = 1,536 \times \Biggl( 1 + 39 \times \Biggl( 1 - \frac{\text{氦氣} - 51,200}{460,800} \Biggr) \Biggr)"/>

除此之外，你還可以選配 IC2 冷卻液和/或蒸餾水，大幅加快 TRISO 燃料球的衰變。IC2 冷卻液每秒跳過總進度的 7%，蒸餾水每秒跳過 3%，兩者同時存在時則總計每秒跳過 10%。這意味著原本長達 1,000 秒的一次執行，最終可以在不到 10 秒內結束，而且消耗的 TRISO 燃料球總量並不會改變。雖然這種做法對純發電來說非常低效，但對刷燃料週轉和收割副產物來說極其好用。基礎狀態下每小時僅消耗 51 個 TRISO 燃料球，而在滿加速時則可以提高到每小時 5,094 個。

<Color id="GREEN">HTGR</Color> 對 IC2 冷卻液和蒸餾水的消耗量，取決於當前 TRISO 燃料球數量與氦氣儲量。IC2 冷卻液會以完美的 1:1 比例轉化成熱冷卻劑，而蒸餾水則會以 1:160 的比例轉化成蒸汽。

## 發電：

儘管維持成本不低，<Color id="GREEN">HTGR</Color> 仍然能在單次執行的最多 10 秒內，輸出高達 5,000 L/t 的熱冷卻劑和 160,000 L/t 的蒸汽。光是熱冷卻劑吞吐量，就已經略高於 <Color id="GREEN">釷高溫反應爐</Color> <ItemImage id="gregtech:gt.blockmachines:12733"/>，是流體反應爐輸出的 72 倍，也是 <Color id="GREEN">深地熱泵</Color> <ItemImage id="gregtech:gt.blockmachines:12729"/> 輸出的 26 倍。這一規模不僅足以在超級熱交換機中生產超臨界蒸汽，也足以在熱交換器、大型熱交換器和特大熱交換機中生產海量過熱蒸汽。真正的問題在於：這麼多熱冷卻劑意味著你需要同時建很多熱交換設施，並準備極其龐大的蒸餾水供應。通常更推薦 <Color id="GREEN">超級熱交換機（EHE）</Color>，因為超臨界蒸汽鏈路的總發電量更高，哪怕你需要為此多建幾臺機器。

換算關係如下：

- 1 L/t 熱冷卻劑 = 200 L/t 超臨界蒸汽（EHE）或 200 L/t 過熱蒸汽（熱交換器 / 大型熱交換器 / 特大熱交換機）
- 200 L/t 超臨界蒸汽 = 200 L/t 過熱蒸汽 = 200 L/t 蒸汽
- 160 L/t 蒸汽 = 1 L/t 蒸餾水

雖然機器的最高輸出能達到 5,000 L/t 熱冷卻劑與 160,000 L/t 蒸汽，但實際輸出速率同樣會受到 TRISO 燃料球材料屬性的直接影響，計算方式如下：

<Latex formula="\text{每 tick 輸出} = \text{基礎輸出} \times b \times (m^e)">
  其中：
  $$b$$：材料基礎值
  $$m$$：材料倍率值
  $$e$$：材料指數值
</Latex>