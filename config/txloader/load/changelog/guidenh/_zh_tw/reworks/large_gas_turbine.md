---
item_ids:
  - gregtech:gt.blockmachines:15527
navigation:
  title: 大型燃氣渦輪
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15527
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大型燃氣渦輪

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15527"/>
</GameScene>
<Color id="GREEN">大型燃氣渦輪（LGT）</Color> 是一臺 EV 級多方塊，用於把氣體燃料轉化為電力。<Color id="GREEN">大型燃氣渦輪</Color> 是單方塊 <Color id="GREEN">燃氣渦輪</Color> 的直接升級版，因為它能以高得多的效率輸出最高 4A 電流。不過，機器必須先在控制器內部裝入一枚渦輪轉子才能執行，燃料輸入速率也需要精確控制，而且至少要連續運轉 50 秒才能完全熱機。渦輪共有 4 種尺寸、許多不同材料，每種都會決定各自的效率加成與最佳流量（L/t）。機器會在結構背面的 4A 動力倉輸出電力，同時把氣體轉化為汙染。若在機器執行時拆掉動力倉，整臺機器會直接爆炸。為了節約燃料，強烈建議把 <Color id="GREEN">LGT</Color> 接到一個與 <Color id="GREEN">蘭波頓超級電容庫</Color> <ItemImage id="gregtech:gt.blockmachines:13106"/> 相連的 RS 鎖存器上，實現自動啟停。

<Color id="GREEN">LGT</Color> 後續會被 <Color id="GREEN">特大燃氣渦輪</Color> 取代。後者只需 12 枚渦輪，就能吃下 16 臺 <Color id="GREEN">LGT</Color> 的燃料並輸出相同規模的電力，而且還支援多安動力倉和雷射源倉，適合更激進的發電方案。除此之外，還有 <Color id="GREEN">固體氧化物燃料電池</Color> 這一路線，它可以不依賴渦輪、也不產生汙染地把氣體氧化發電；但其執行時需要 100 L/s 氧氣，通常只能鎖在 100% 效率，不支援溢流，也沒有 XL 變體。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制本身保持不變

## 搭建
<Color id="GREEN">LGT</Color> 沒有分級結構部件。維護倉、消聲倉、輸入倉與輸出倉都可以替換結構後半部分的任意一塊渦輪機械方塊。動力倉只能放在結構最背面正中央那一格，而且不能超過 4A。控制器正前方的 3x3 空間必須全部留空。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

大型渦輪獨有的額外部件是 <Color id="GREEN">渦輪倉</Color>，本質上相當於一個 ULV 輸入匯流排，可以額外存放一枚備用渦輪轉子；當控制器裡的轉子損壞時，它會自動補位。這個部件完全可選，而且要到 UV 才解鎖，但能顯著延長連續無人值守執行的時間。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15527"/><ItemImage id="gregtech:gt.blockmachines:15527"/>
- 14 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 8-13 個 <ItemLink id="gregtech:gt.blockcasings4:10"/><ItemImage id="gregtech:gt.blockcasings4:10"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings11"/><ItemImage id="gregtech:gt.blockcasings11"/>
- 1 個動力倉（背面中央渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:31025"/><ItemImage id="gregtech:gt.blockmachines:31025"/>
- 0+ 個輸入倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意背部渦輪機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">LGT</Color> 的每個側面都可以共牆，以節省機械方塊、框架和倉室。但 <u>__不要__</u> 共用輸入倉，因為燃料並不會在兩臺 <Color id="GREEN">LGT</Color> 之間平均分配，而是會被其中一臺整口吞完，另一臺什麼都吃不到。好在倉室位置限制本來就讓這種佈局不太容易實現。

## 使用
<Color id="GREEN">LGT</Color> 有 2 種工作模式，如下所示；若想看精確數值差異，請直接參考上方連結的規劃表。前者更適合前中期燃氣產量不足時保效率，後者則更適合後期為了追求更高輸出而犧牲效率。使用螺絲刀右鍵控制器即可切換模式。

- 緊配模式：高效率，低最佳流量（低功率）。
- 松配模式：低效率，高最佳流量（高功率）。

<Color id="GREEN">LGT</Color> 的轉速會在執行時線性爬升到 100%，停機後又線性回落到 0%。機器發電量與轉速直接正相關，而無論使用哪種尺寸或材料的渦輪，都需要整整 50 秒才能熱到滿速。只要機器被關閉、轉子被取出、結構損壞或燃料耗盡，轉速都會極快衰減。你可以用 <Color id="GREEN">行動式掃描器</Color> <ItemImage id="gregtech:gt.metaitem.01:32762"/> 掃描控制器，或直接檢視 WAILA 提示中的效率值，來確認當前轉速。

## 最佳流量
進入 <Color id="GREEN">LGT</Color> 的氣體流量（L/t）極其重要。流量太低，只會打出機器潛在輸出的一小部分；流量太高，則會白白浪費大量燃料。理想情況下，氣體應當按渦輪的最佳流量進入，而這一數值會隨著尺寸、材料和當前工作模式大幅變化。雖然可以直接在 NEI 中檢視，但最佳流量（$$\dot{m}^*$$）的計算式如下，其中 $$k$$ 為材料倍率，$$\text{尺寸}$$ 為 1 到 4 的尺寸常數（小到巨型），`EU/L` 為該氣體的能量密度，$$\eta_0$$ 為渦輪的基礎效率。

<Latex formula="\dot{m}^* (\text{緊配}) = k \times \text{尺寸} \times 50 \div EU/L">
  其中：
  - $$\dot{m}^* =$$ 最佳流量
  - $$k =$$ 材料倍率
  - $$\text{尺寸} =$$ 渦輪尺寸（1=小型，4=巨型）
</Latex>
<Latex formula="\dot{m}^* (\text{松配}) = k \times \text{尺寸} \times 100 \div EU/L \times 1.05^{20(\eta_0 - 0.8)}">
  其中：
  - $$\dot{m}^* =$$ 最佳流量
  - $$k =$$ 材料倍率
  - $$\text{尺寸} =$$ 渦輪尺寸（1=小型，4=巨型）
  - $$\eta_0 =$$ 基礎效率
</Latex>

如果只是要快速算出緊配模式下的最佳流量，更簡單的方法是：先把 NEI 裡顯示的最佳氣體 EU/t 除以氣體本身的 EU/L，再把結果再除以 2。有些氣體的能量密度很低，因此最佳流量會高得離譜，尤其在松配模式下更是如此。玩家可能需要升級流體校準器，或額外再加一個輸入倉，才能真正喂滿機器。再往後，通常就得切換到 AE2 的流體 P2P 隧道，因為它基本沒有傳遞上限，也不用管溫度或熱容問題。

## 功率與溢流
<Color id="GREEN">LGT</Color> 的發電量取決於當前流量（$$\dot{m}$$）、最佳流量（$$\dot{m}^*$$）和渦輪效率（$$\eta$$）。當流量超過最佳值後，雖然還能繼續提高發電量，但收益會依據渦輪的溢流等級（$$T$$）快速遞減。總共只有 3 種溢流等級，並且完全由渦輪材料決定。更高的溢流等級也會提高最大允許流量（$$\dot{m}_{max}$$）。你可以透過 NEI 檢視某枚渦輪的溢流等級，也可以透過 WAILA 提示直接檢視機器當前發電量。

機器會從結構背面的 4A 動力倉輸出電力。若在執行時拆掉動力倉，<Color id="GREEN">LGT</Color> 會直接爆炸。但無論是超過動力倉單次 EU/t 上限，還是塞爆其內部快取，都是 <u>__安全__</u> 的；如果外接的電池快取或 <Color id="GREEN">蘭波頓超級電容庫</Color>（LSC）已經滿了，沒有地方再接收電力，多出來的 EU 只會被直接吞掉，不會導致機器爆炸。為了避免白燒燃料，強烈建議用紅石 RS 鎖存器自動啟停 <Color id="GREEN">LGT</Color>。

<Latex formula="\text{EU/t} (\leq \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^*} \Biggr) \times EU/L \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
</Latex>
<Latex formula="\text{EU/t} (> \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^* \times (3T-1)} \Biggr) \times EU/L \times \eta">
  - $$\dot{m}$$: 當前流量
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
  - $$T$$: 溢流等級
</Latex>

<Latex formula="\dot{m}_{max} = \lfloor \dot{m}^* \rfloor \times (1.5T)">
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
渦輪會按發電量緩慢損失耐久。總耐久完全取決於材料，而一旦掉到 0% 就會立刻直接損毀。大型渦輪不能自動從控制器裡取出轉子，所以通常要配合備用倉、手動維護或外部停機邏輯一併考慮。

下式用於根據 <Color id="GREEN">LGT</Color> 當前輸出功率計算渦輪壽命（單位：小時）。需要注意的是，松配模式會額外給予 25% 的耐久補償，以抵銷更高功率帶來的壽命縮短。正常情況下，渦輪往往都有數百小時甚至更長的壽命，所以並不需要頻繁更換。

<Latex formula="\text{壽命} (h) = \frac{\text{耐久}}{36 \times \min(0.2 \times \text{EU/t}, (\text{EU/t})^{0.6})}"/>

- 松配模式下，壽命結果額外乘以 1.25。