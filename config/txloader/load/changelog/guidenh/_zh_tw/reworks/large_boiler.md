---
item_ids:
  - gregtech:gt.blockmachines:15529
  - gregtech:gt.blockmachines:15530
  - gregtech:gt.blockmachines:15531
  - gregtech:gt.blockmachines:15532
navigation:
  title: 大型鍋爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15529
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 大型鍋爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15529"/>
</GameScene>
<Color id="GREEN">大型鍋爐</Color> 是一臺 MV 級多方塊，透過燃燒可燃燃料把水蒸發為蒸汽或過熱蒸汽。大型鍋爐共有 4 個等級，會隨著更高階材料的解鎖而繼續提升效率與吞吐。能量密度更高的燃料不僅燃燒時間更長，還會按總燃燒時間獲得額外獎勵刻。鍋爐可以同時接受固體與流體燃料，從而獲得 25% 輸出加成。<Color id="GREEN">大型鍋爐</Color> 最終會取代 Railcraft 鍋爐 <ItemImage id="Railcraft:machine.beta:5"/>，不過青銅版本的最大吞吐仍會略低一些。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit)
<br clear="all"/>

> [!NOTE]
> 相比舊版鍋爐，除新結構外還有以下改動：
> - 基礎輸出提高 20%
> - 移除了柴油類燃料 25% 的燃燒時間削弱
> - 可同時消耗固體與流體燃料，以獲得 25% 加成
> - 將高能柴油類燃料加入可接受燃料列表
> - 獎勵公式改為 $$\log(\text{燃燒時間} \div 16,000) \times 0.025$$
> - 鍋爐關閉後每秒損失 0.2% 效率

## 搭建
<Color id="GREEN">大型鍋爐</Color> 共有 4 個等級，不過它們之間唯一的結構差異只有機械方塊類型與控制器本身。輸入倉和輸出倉只能放在結構中的任意管道方塊位置，其餘匯流排與倉室則只能放在任意普通機械方塊位置。由於機器本身不耗電，所以 <Color id="RED">沒有能源倉</Color>。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

如果預設板材使用卷板機製作、桿使用銼刀製作，那麼一臺 <Color id="GREEN">大型青銅鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15529"/> 需要 382 個青銅錠和 33 個磚塊；如果把最後兩個管道方塊替換成 ULV 輸入倉，則總成本可降到 342 個青銅錠。一臺 <Color id="GREEN">大型鋼鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15530"/> 在桿由壓模機製作、最後兩個管道方塊替換為 ULV 輸入倉時，需要 362 個鋼錠。

### 需要：
- 1 個大型鍋爐（分級控制器） <ItemImage id="gregtech:gt.blockmachines:15529"/>
- 24-36 個機械方塊（分級） <ItemImage id="gregtech:gt.blockcasings:10"/>
- 3-11 個燃燒室方塊（分級） <ItemImage id="gregtech:gt.blockcasings3:13"/>
- 0-2 個管道方塊（分級） <ItemImage id="gregtech:gt.blockcasings2:12"/>
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">大型鍋爐</Color> 的每個側面都可以共牆，以節省機械方塊和倉室。無論是固體/流體燃料與水的輸入，還是蒸汽輸出，都可以共用對應的輸入匯流排、輸入倉與輸出倉；前提只是這些倉室足夠大，能夠承受所有共牆機器的總吞吐。

## 使用
<Color id="GREEN">大型鍋爐</Color> 透過燃燒可燃燃料把水蒸發為蒸汽或過熱蒸汽。能量密度更高的燃料自然燃燒得更久，同時也會按總燃燒時間獲得額外獎勵刻。燃燒時間低於 400 的固體燃料不能用於 <Color id="GREEN">大型青銅鍋爐</Color>，燃燒時間低於 1000 的固體燃料不能用於 <Color id="GREEN">大型鋼鍋爐</Color>。而 <Color id="GREEN">大型鈦鍋爐</Color> 與 <Color id="GREEN">大型鎢鋼鍋爐</Color> 只允許使用 <Color id="GREEN">固體超級燃料</Color> 與 <Color id="GREEN">魔法固體超級燃料</Color>。

<Color id="GREEN">大型鍋爐</Color> 在停機時每秒會損失 0.2% 效率，因此儘可能保持長時間連續執行會更理想。長燃燒時間燃料獲得的額外加成由下式決定：

<Latex formula="\text{時間獎勵} = \log (\text{燃燒時間} \div 16,000) \times 0.025"/>

機器的耗水速率與產汽速率都嚴格固定，只取決於鍋爐等級。不過，<Color id="GREEN">大型青銅鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15529"/> 和 <Color id="GREEN">大型鋼鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15530"/> 產出普通蒸汽，而 <Color id="GREEN">大型鈦鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15531"/> 和 <Color id="GREEN">大型鎢鋼鍋爐</Color> <ItemImage id="gregtech:gt.blockmachines:15532"/> 產出過熱蒸汽。如果你要把 [大型蒸汽渦輪](large_steam_turbine.md)<ItemImage id="gregtech:gt.blockmachines:15524"/> 的產物迴流給鍋爐，則可以用蒸餾水替代普通水。每個維護問題都會讓蒸汽產量降低 10%。

你也可以在控制器中放入程式設計電路，讓總蒸汽輸出按電路編號每級降低 1,000 L/s。比如 3 號程式設計電路會讓蒸汽輸出減少 3,000 L/s。這個功能通常意義不大，因為對大型蒸汽渦輪來說，即便蒸汽流量超過最佳值，只要蒸汽更多，發電量通常還是會更高。

| 大型鍋爐 | 等級 | 耗水 | 產汽 |
| --------------- | --------------- | --------------- | --------------- |
| 青銅 | MV | 5.00 L/t | 800 L/t |
| 鋼 | HV | 12.50 L/t | 2,000 L/t |
| 鈦 | EV | 16.67 L/t | 2,666 L/t（過熱） |
| 鎢鋼 | IV | 66.67 L/t | 10,666 L/t（過熱） |