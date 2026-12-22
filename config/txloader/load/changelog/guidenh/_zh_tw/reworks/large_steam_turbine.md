---
item_ids:
  - gregtech:gt.blockmachines:15524
navigation:
  title: 大型蒸汽渦輪
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15524
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大型蒸汽渦輪

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15524"/>
</GameScene>
<Color id="GREEN">大型蒸汽渦輪（LST）</Color> 是一臺 HV 級多方塊，用於把蒸汽轉化為電力。<Color id="GREEN">LST</Color> 是單方塊蒸汽渦輪的直接升級版，因為它最多可輸出 4A 電流，且效率高得多。不過，機器必須先在控制器內部裝入一枚渦輪轉子才能執行，蒸汽輸入速率也需要精確控制，而且至少要連續運轉 50 秒才能完全熱機。渦輪共有 4 種尺寸、許多不同材料，每種都會決定各自的效率加成與最佳流量（L/t）。機器會從結構背面的 4A 動力倉輸出電力，同時在輸出倉中把蒸汽冷凝成蒸餾水。若在機器執行時拆掉動力倉，整臺機器會直接爆炸。為了節約燃料，強烈建議把 <Color id="GREEN">LST</Color> 接到一個與 <Color id="GREEN">蘭波頓超級電容庫</Color> <ItemImage id="gregtech:gt.blockmachines:13106"/> 相連的 RS 鎖存器上，實現自動啟停。

<Color id="RED">大型高壓蒸汽渦輪（LST-HP）</Color> <ItemImage id="gregtech:gt.blockmachines:15525"/> 與 <Color id="BLUE">大型超臨界蒸汽渦輪（LST-SC）</Color> <ItemImage id="gregtech:gt.blockmachines:15526"/> 與普通 <Color id="GREEN">LST</Color> 基本相同，只是它們分別只能處理 <Color id="RED">過熱蒸汽</Color> 與 <Color id="BLUE">超臨界蒸汽</Color>。在相同最佳流量下，超臨界蒸汽的發電量是普通蒸汽的 2 倍，且會轉化為過熱蒸汽；過熱蒸汽的發電量同樣是普通蒸汽的 2 倍，且會轉化為普通蒸汽。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)

<Color id="GREEN">LST</Color> 後續會被 [特大蒸汽渦輪](./xl_turbo_steam.md) 取代。後者只需 12 枚渦輪，就能處理 16 臺 <Color id="GREEN">LST</Color> 的蒸汽並輸出同等規模的電力，而且還支援多安動力倉和雷射源倉，適合嚴肅的大規模發電；同時也有高壓與超臨界變體。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除了結構以外，其餘機制與舊版保持一致

## 搭建
<Color id="GREEN">LST</Color> 沒有分級結構部件。維護倉、輸入倉與輸出倉都可以替換結構後半部分的任意一塊渦輪機械方塊。動力倉只能放在結構最背面正中央那一格，而且不能超過 4A。<Color id="RED">沒有消聲倉</Color>，所以不要額外安裝。控制器正前方連續 9 格必須全部留空。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

大型渦輪獨有的額外部件是 <Color id="GREEN">渦輪倉</Color> <ItemImage id="gregtech:gt.blockmachines:31025"/>。它本質上相當於一個 ULV 輸入匯流排，可以額外存放一枚備用渦輪轉子；當控制器裡的轉子損壞時，它會自動補位。這個部件完全可選，而且要到 UV 才解鎖，但能顯著延長連續無人值守執行的時間。

### 需要：
- 1 個大型蒸汽渦輪控制器（對應具體類型） <ItemImage id="gregtech:gt.blockmachines:15524"/>
- 14 個框架方塊（隨渦輪類型變化） <ItemImage id="gregtech:gt.blockframes:32"/>
- 8-14 個渦輪機械方塊（隨渦輪類型變化） <ItemImage id="gregtech:gt.blockframes:32"/>
- 12 個管道方塊（隨渦輪類型變化） <ItemImage id="gregtech:gt.blockcasings2:13"/>
- 1 個動力倉（背面中央渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:31025"/><ItemImage id="gregtech:gt.blockmachines:31025"/>
- 0+ 個輸入倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">LST</Color> 的每個側面都可以共牆，以節省機械方塊、框架和倉室。但 <u>__不要__</u> 共用輸入倉，因為燃料並不會在兩臺 <Color id="GREEN">LST</Color> 之間平均分配，而是會被其中一臺整口吞完，另一臺什麼都吃不到。好在倉室位置限制本來就讓這種佈局不太容易實現。

----------

## 使用
<Color id="GREEN">LST</Color> 有 2 種工作模式，如下所示；若想看精確數值差異，請直接參考上方連結的規劃表。前者更適合前中期蒸汽產量不足時保效率，後者則更適合後期為了追求更高輸出而犧牲效率。使用螺絲刀右鍵控制器即可切換模式。

- 緊配模式：高效率，低最佳流量（低功率）。
- 松配模式：低效率，高最佳流量（高功率）。

<Color id="GREEN">LST</Color> 的轉速會在執行時線性爬升到 100%，停機後又線性回落到 0%。機器發電量與轉速直接正相關，而無論使用哪種尺寸或材料的渦輪，都需要整整 50 秒才能熱到滿速。只要機器被關閉、轉子被取出、結構損壞或燃料耗盡，轉速都會極快衰減。你可以用 <Color id="GREEN">行動式掃描器</Color> <ItemImage id="gregtech:gt.metaitem.01:32762"/> 掃描控制器，或直接檢視 WAILA 提示中的效率值，來確認當前轉速。

## 最佳流量
進入 <Color id="GREEN">LST</Color> 的蒸汽流量（L/t）極其重要。流量太低，只會打出機器潛在輸出的一小部分；流量太高，則會白白浪費大量燃料。理想情況下，蒸汽應當按渦輪的最佳流量進入，而這一數值會隨著尺寸、材料和當前工作模式大幅變化。雖然可以直接在 NEI 中檢視，但最佳流量（$$\dot{m}^*$$）的計算式如下，其中 $$k$$ 為材料倍率，$$\text{尺寸}$$ 為 1 到 4 的尺寸常數（小到巨型），$$\eta_0$$ 為渦輪的<u>基礎</u>效率。

<Latex formula="\dot{m}^* (\text{緊配}) = k \times \text{尺寸} \times 50">
  - $$\dot{m}^*$$: 最佳流量
  - $$k$$: 材料倍率
  - $$\text{尺寸}$$: 基於渦輪尺寸的常數，範圍 1 到 4
</Latex>

<Latex formula="\dot{m}^* (\text{松配}) = k \times \text{尺寸} \times 150 \times 1.1^{20(\eta_0 - 0.8)}">
  - $$\dot{m}^*$$: 最佳流量
  - $$k$$: 材料倍率
  - $$\text{尺寸}$$: 基於渦輪尺寸的常數，範圍 1 到 4
  - $$\eta_0$$: 基礎效率
</Latex>

有些渦輪的最佳流量會高得離譜，因為蒸汽的燃料能量密度只有 0.5 EU/L，尤其在松配模式下更是如此。玩家可能需要升級流體校準器，或額外再加一個輸入倉，才能真正喂滿機器。再往後，通常就得切換到 AE2 的流體 P2P 隧道 <ItemImage id="appliedenergistics2:item.ItemMultiPart:463"/>，因為它基本沒有傳遞上限，也不用管溫度或熱容問題。

## 功率與溢流
<Color id="GREEN">LST</Color> 的發電量取決於當前流量（$$\dot{m}$$）、最佳流量（$$\dot{m}^*$$）和渦輪效率（$$\eta$$）。當流量超過最佳值後，雖然還能繼續提高發電量，但收益會依據渦輪的溢流等級（$$T$$）遞減。總共只有 3 種溢流等級，並且完全由渦輪材料決定。更高的溢流等級也會提高最大允許流量（$$\dot{m}_{max}$$）。你可以透過 NEI 檢視某枚渦輪的溢流等級，也可以透過 WAILA 提示直接檢視機器當前發電量。

機器會從結構背面的 4A 動力倉輸出電力。若在執行時拆掉動力倉，<Color id="GREEN">LST</Color> 會直接爆炸。但無論是超過動力倉單次 EU/t 上限，還是塞爆其內部快取，都是 <u>__安全__</u> 的；如果外接的電池快取或 <Color id="GREEN">蘭波頓超級電容庫</Color>（LSC）已經滿了，沒有地方再接收電力，多出來的 EU 只會被直接吞掉，不會導致機器爆炸。為了避免白燒燃料，強烈建議用紅石 RS 鎖存器自動啟停 <Color id="GREEN">LST</Color>。

### 大型蒸汽渦輪：
<Latex formula="\text{EU/t} (\leq \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^*} \Biggr) \times 0.5 \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
</Latex>
<Latex formula="\text{EU/t} (> \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^* \times (T+1)} \Biggr) \times 0.5 \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
  - $$T$$: 溢流等級
</Latex>

<Latex formula="\dot{m}_{max} = \lfloor \dot{m}^* \rfloor \times (0.5T + 1)">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}_{max}$$: 最大流量
  - $$T$$ 溢流等級
</Latex>

### 大型高壓蒸汽渦輪：
<Latex formula="\text{EU/t} (\leq \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^*} \Biggr) \times 1.0 \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
</Latex>
<Latex formula="\text{EU/t} (> \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^* \times (T+2)} \Biggr) \times 1.0 \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
  - $$T$$: 溢流等級
</Latex>

<Latex formula="\dot{m}_{max} = \lfloor \dot{m}^* \rfloor \times (0.5T + 1.5)">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}_{max}$$: 最大流量
  - $$T$$ 溢流等級
</Latex>

### 大型超臨界蒸汽渦輪：
<Latex formula="\text{EU/t} = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^*} \Biggr) \times 1.0 \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
</Latex>

<Latex formula="\dot{m}_{max} = \lfloor \dot{m}^* \rfloor \times (0.5T + 1.5)">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}_{max}$$: 最大流量
  - $$T$$ 溢流等級
</Latex>

## 渦輪
機器必須在控制器介面內裝入一枚渦輪轉子才能執行。渦輪共有 4 種尺寸和許多種材料，每種都會影響效率加成與最佳流量。排列組合實在太多，不適合在這裡全部列出；上面連結的規劃表已經包含全部關鍵資料，甚至還能直接幫你計算任意燃料搭配任意轉子的輸出與壽命。

- 小型渦輪使用長馬格納鋁桿製作（LV 即可做）
- 普通渦輪使用長鈦桿製作（HV 末期上月球後可做） <ItemImage id="gtneioreplugin:blockDimensionDisplay_Mo"/>
- 大型渦輪使用長鎢鋼桿製作（IV 階段、完成鎢處理線後可做）
- 巨型渦輪使用長鋂桿製作（ZPM 階段、搭出核融合反應爐 Mk-II 後可做） <ItemImage id="gregtech:gt.blockmachines:32020"/>

## 耐久
渦輪會按發電量緩慢損失耐久。總耐久完全取決於材料，而一旦掉到 0% 就會立刻直接損毀。渦輪不能直接自動插入或取出控制器，但渦輪倉每 60 秒會檢查一次控制器是否為空，並在有需要時塞入新的轉子。你可以對渦輪倉使用螺絲刀來縮短檢查間隔，並透過機器控制器蓋板重新啟用 <Color id="GREEN">LST</Color>。

下式用於根據 <Color id="GREEN">LST</Color> 當前輸出功率計算渦輪壽命（單位：小時）。需要注意的是，松配模式會額外給予 25% 的耐久補償，以抵銷更高功率帶來的壽命縮短。正常情況下，渦輪往往都有數百小時甚至更長的壽命，所以並不需要頻繁更換。

<Latex formula="\text{壽命} (h) = \frac{\text{耐久}}{36 \times \min(0.2 \times \text{EU/t}, (\text{EU/t})^{0.6})}"/>

- 松配模式下，壽命結果額外乘以 1.25。