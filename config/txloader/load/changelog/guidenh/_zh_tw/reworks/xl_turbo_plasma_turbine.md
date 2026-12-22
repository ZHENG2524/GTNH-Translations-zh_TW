---
item_ids:
  - gregtech:gt.blockmachines:15523
navigation:
  title: 特大電漿渦輪
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15523
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 特大電漿渦輪

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15523"/>
</GameScene>
<Color id="GREEN">特大電漿渦輪（XLPT）</Color> 是一臺 ZPM 級多方塊，用於把電漿轉化為巨量電力。<Color id="GREEN">XLPT</Color> 是 [大型電漿渦輪](./large_plasma_turbine.md) 的直接升級版，因為它只需 12 枚渦輪，就能提供 16 倍吞吐量，同時支援多安動力倉和雷射源倉，而且在執行時拆掉動力倉也不會爆炸。不過，機器內 12 枚渦輪必須完全一致才能執行，超出最佳流量時的懲罰也更嚴苛，而且當你拿低能量密度電漿去喂高階渦輪時，還會額外吃到功率懲罰；另外它同樣需要至少連續運轉 50 秒才能完全熱機。為了節約燃料，強烈建議把 <Color id="GREEN">XLPT</Color> 接到一個與 <Color id="GREEN">蘭波頓超級電容庫</Color> <ItemImage id="gregtech:gt.blockmachines:13106"/> 相連的 RS 鎖存器上，實現自動啟停。
<br clear="all"/>

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)

> [!NOTE]
> 這臺多方塊這次只改了結構，機制本身保持不變

## 搭建
<Color id="GREEN">XLPT</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。加熱線圈必須固定為矽岩級，但本身也不會改變機器機制。倉室和匯流排可以替換結構上的任意一塊渦輪機械方塊。<Color id="GREEN">多安動力倉和雷射源倉</Color> 都受支援，而且可以同時放置多個。<Color id="RED">沒有消聲倉</Color>，所以不要額外安裝。渦輪可以透過輸入匯流排或控制器介面塞入。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並使用子通道 `glass` 指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15523"/><ItemImage id="gregtech:gt.blockmachines:15523"/>
- 330-351 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1:4"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.1:4"/>
- 100 個 <ItemLink id="gregtech:gt.blockcasings5:5"/><ItemImage id="gregtech:gt.blockcasings5:5"/>
- 72 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 36 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 32 個 <ItemLink id="gregtech:gt.blockframes:316"/><ItemImage id="gregtech:gt.blockframes:316"/>
- 16 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1"/><ItemImage id="miscutils:gtplusplus.blockspecialcasings.1"/>
- 7 個 <ItemLink id="gregtech:gt.blockcasings2:3"/><ItemImage id="gregtech:gt.blockcasings2:3"/>
- 1+ 個動力倉（任意渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1+ 個輸入匯流排（任意渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 1+ 個輸入倉（任意渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 1+ 個輸出倉（任意渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">XLPT</Color> 的每個側面都可以共牆，以節省機械方塊、加熱線圈和倉室。但 <u>__不要__</u> 共用輸入倉，因為燃料並不會在兩臺 <Color id="GREEN">XLPT</Color> 之間平均分配，而是會被其中一臺整口吞完，另一臺什麼都吃不到。

## 使用
<Color id="GREEN">XLPT</Color> 有 2 種工作模式，如下所示；若想看精確數值差異，請直接參考上方連結的規劃表。前者更適合前中期燃料產量不足時保效率，後者則更適合後期為了追求更高輸出而犧牲效率。使用螺絲刀右鍵控制器即可切換模式。

- 緊配模式：高效率，低最佳流量（低功率）。
- 松配模式：低效率，高最佳流量（高功率）。

<Color id="GREEN">XLPT</Color> 的轉速會在執行時線性爬升到 100%，停機後又線性回落到 0%。機器發電量與轉速直接正相關，而無論使用哪種尺寸或材料的渦輪，都需要整整 50 秒才能熱到滿速。只要機器被關閉、轉子被取出、結構損壞或燃料耗盡，轉速都會極快衰減。你可以用 <Color id="GREEN">行動式掃描器</Color> <ItemImage id="gregtech:gt.metaitem.01:32762"/> 掃描控制器，或直接檢視 WAILA 提示中的效率值，來確認當前轉速。

## 最佳流量
進入 <Color id="GREEN">XLPT</Color> 的電漿流量（L/s）極其重要。流量太低，只會打出機器潛在輸出的一小部分；流量太高，則會白白浪費大量燃料。理想情況下，電漿應當按渦輪的最佳流量進入，而這一數值會隨著尺寸、材料和當前工作模式大幅變化。雖然可以直接在 NEI 中檢視，但最佳流量（$$\dot{m}^*$$）的計算式如下，其中 $$k$$ 為材料倍率，$$\text{尺寸}$$ 為 1 到 4 的尺寸常數（小到巨型），$$\eta_0$$ 為渦輪的基礎效率。需要注意，這裡的最佳流量恰好是 [大型電漿渦輪](./large_plasma_turbine.md) 的 16 倍。

<Latex formula="\dot{m}^* (\text{緊配}) = k \times \text{尺寸} \times 16,000 \div EU/L">
  其中：
  - $$\dot{m}^*$$: 最佳流量
  - $$k$$: 材料倍率
  - $$\text{尺寸}$$: 基於渦輪尺寸的常數，範圍 1 到 4
</Latex>
<Latex formula="\dot{m}^* (\text{松配}) = k \times \text{尺寸} \times 32,000 \div EU/L \times 1.03^{20(\eta_0 - 0.8)}">
  其中：
  - $$\dot{m}^*$$: 最佳流量
  - $$k$$: 材料倍率
  - $$\text{尺寸}$$: 基於渦輪尺寸的常數，範圍 1 到 4
  - $$\eta_0$$: 基礎效率
</Latex>

有些電漿的能量密度略低，因此最佳流量也會更高，尤其在松配模式下更是如此。玩家可能需要升級流體校準器，或額外再加一個輸入倉，才能真正喂滿機器。再往後，通常就得切換到 AE2 的流體 P2P 隧道，因為它基本沒有傳遞上限，也不用管溫度或熱容問題。

> [!IMPORTANT]
> 使用低能量密度電漿會觸發功率懲罰，計算如下

<Latex formula="\epsilon = \frac{(\text{EU/L} \div 200,000)^2}{\text{緊配最佳 EU/t}}"/>

## 功率
<Color id="GREEN">XLPT</Color> 的發電量取決於當前流量（$$\dot{m}$$）、最佳流量（$$\dot{m}^*$$）、渦輪效率（$$\eta$$）以及密度懲罰（$$\epsilon$$）。當流量超過最佳值後，不僅效率會下降，總發電量本身也會減少。溢流等級不會影響這臺機器的執行。你可以透過檢視控制器的 WAILA 提示資訊，或使用工業資訊面板，來確認當前輸出功率。

機器會從結構上的任意雷射源倉或多安動力倉輸出電力。無論是超過動力倉單次 EU/t 上限，還是塞爆其內部快取，都是 <u>__安全__</u> 的；如果外接的電池快取或 <Color id="GREEN">蘭波頓超級電容庫</Color>（LSC）已經滿了，沒有地方再接收電力，多出來的 EU 只會被直接吞掉，不會導致機器爆炸。為了避免白燒燃料，強烈建議用紅石 RS 鎖存器自動啟停 <Color id="GREEN">XLPT</Color>。

<Latex formula="EU/t = \dot{m} \times \Biggl( 1 - \frac{| \dot{m} - \dot{m}^* |}{\dot{m}^*} \Biggr) \times EU/L \times \eta \times \epsilon \div 20">
  其中：
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 渦輪效率
  - $$\epsilon$$: 密度懲罰
</Latex>

<Latex formula="\dot{m}_{max} = \lfloor \dot{m}^* \rfloor \times 1.25">
  其中：
  - $$\dot{m}_{max}$$: 最大流量
  - $$\dot{m}^*$$: 最佳流量
</Latex>

# 渦輪
機器內 12 枚渦輪必須完全一致，否則無法執行。渦輪共有 4 種尺寸和許多種材料，每種都會影響效率加成與最佳流量。排列組合實在太多，不適合在這裡全部列出；上面連結的規劃表已經包含全部關鍵資料，甚至還能直接幫你計算任意燃料搭配任意轉子的輸出與壽命。

- 小型渦輪使用長馬格納鋁桿製作（LV 即可做）
- 普通渦輪使用長鈦桿製作（HV 末期上月球後可做） <ItemImage id="gtneioreplugin:blockDimensionDisplay_Mo"/>
- 大型渦輪使用長鎢鋼桿製作（IV 階段、完成鎢處理線後可做）
- 巨型渦輪使用長鋂桿製作（ZPM 階段、搭出核融合反應爐 Mk-II 後可做） <ItemImage id="gregtech:gt.blockmachines:32020"/>

## 耐久
渦輪會按發電量緩慢損失耐久。總耐久完全取決於材料，而一旦掉到 0% 就會立刻直接損毀。特大電漿渦輪可以透過輸入匯流排自動塞入新轉子，但仍然不能自動把舊轉子取出來。

下式用於根據 <Color id="GREEN">XLPT</Color> 當前輸出功率計算渦輪壽命（單位：小時）。需要注意的是，松配模式會額外給予 25% 的耐久補償，以抵銷更高功率帶來的壽命縮短；同時，特大電漿渦輪裡的轉子通常也會比大型蒸汽渦輪裡更耐用得多。正常情況下，渦輪往往都有數百小時甚至更長的壽命，所以並不需要頻繁更換。

<Latex formula="\text{壽命} (h) = \frac{50\times \text{耐久}}{36 \times \min(0.04 \times EU/t,(0.2 \times EU/t)^{0.6})}"/>

- 松配模式下，壽命結果額外乘以 1.25。