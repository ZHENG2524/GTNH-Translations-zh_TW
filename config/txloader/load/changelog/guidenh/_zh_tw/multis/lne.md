---
item_ids:
  - gregtech:gt.blockmachines:31088
navigation:
  title: 大型中和引擎
  parent: multis.md
  icon: gregtech:gt.blockmachines:31088
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# 大型中和引擎

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:31088" />
</GameScene>

<Color id="GREEN">大型中和引擎（LNE）</Color> 是一臺 EV 級多方塊酸性發電機，面向更高電壓階段的發電需求。<Color id="GREEN">LNE</Color> 可以看作是單方塊酸性發電機的直接升級版，因為它最高可提供 <Color id="BLUE">500%</Color> 效率、輸出超過 1A 的電力，並且燃料消耗速率可配置。<Color color="#55ffff">鹼</Color> 可以用於提高機器效率。電力從結構背面的動力倉輸出，並且 <Color id="GREEN">支援多安能源倉和雷射靶倉</Color>。<Color id="GREEN">LNE</Color> 還自帶一套危險機制：<Color id="RED">毒性殘留物</Color>。如果其數量超過控制器容量，多方塊就會 <Color id="RED">爆炸！</Color> 想節省燃料的話，建議把 <Color id="GREEN">LNE</Color> 接到 <ItemLink id="gregtech:gt.blockmachines:13106"/> <ItemImage id="gregtech:gt.blockmachines:13106"/> 上，透過 RS 鎖存器自動啟停。

<br clear="all"/>

## 搭建：

<Color id="GREEN">LNE</Color> 只有一個分級部件。所使用的「控制器械方塊」決定了機器等級，而機器等級又決定其基礎衰減與容量。輸入倉、輸入匯流排、動力倉，以及毒性殘留物感應倉（後面會解釋）都可以替換任意一個「控制器械方塊」位置。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/> <ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視/搭建結構。

| 等級 | 機械方塊 |
| -------------- | --------------- |
| 1 | 強化無機機械方塊 <ItemImage id="gregtech:gt.blockcasings12:5"/> |
| 2 | 精密靜止機械方塊 <ItemImage id="gregtech:gt.blockcasings12:6"/> |
| 3 | 終極靜態機械方塊 <ItemImage id="gregtech:gt.blockcasings12:7"/> |

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:31088"/> <ItemImage id="gregtech:gt.blockmachines:31088"/>
- 34 個 <ItemLink id="gregtech:gt.blockframes:473"/><ItemImage id="gregtech:gt.blockframes:473"/>
- 30-46 個分級「控制器械方塊」 <ItemImage id="gregtech:gt.blockcasings12:5"/>
- 15 個 <ItemLink id="gregtech:gt.blockcasings8:1"/><ItemImage id="gregtech:gt.blockcasings8:1"/>
- 1+ 個動力倉（任意分級機械方塊） <ItemImage id="gregtech:gt.blockmachines:15230"/>
- 1+ 個輸入倉（任意分級機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:3019"/>（任意分級機械方塊）<ItemImage id="gregtech:gt.blockmachines:3019"/>
- 0+ 個輸入匯流排（任意分級機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>

### 共牆：

<Color id="GREEN">LNE</Color> 可以共享任意側面的牆體，以節省機械方塊、框架和匯流排/倉室。

## 使用：

<Color id="GREEN">LNE</Color> 以各種酸液作為燃料發電。可用酸種類很多，而且其中不少酸液的 EU 數值都做過調整，所以就算是你以前最熟悉的老配方，也很值得重新確認一下。除此之外，還新增了一些新的酸產線，其中就包括全新的 <ItemLink id="gregtech:gt.metaitem.01:2177"/><ItemImage id="gregtech:gt.metaitem.01:2177"/>。

### 鹼增益

<Color id="GREEN">LNE</Color> 可以在輸入匯流排中放入鹼，以按下表提升酸性燃料效率。這些鹼會按照輸入匯流排中的先後順序逐個消耗。

| 鹼 | 效率 | 消耗速率 |
| --------------- | --------------- | --------------- |
| 氫氧化鈉 | 150% | 60 / 分鐘 |
| 氫氧化鉀 | 190% | 24 / 分鐘 |
| 氫氧化銫 | 250% | 6 / 分鐘 |
| 氫氧化鍅 | 500% | 5 / 分鐘 |

### 衰減增益

<Color id="GREEN">LNE</Color> 可以在輸入匯流排中放入 <Color id="RED">機械臂</Color>，以提升衰減增益。若機械臂等級為 <Color id="GREEN">IV</Color> 或以下，則衰減增益按 $$1.2^{\text{機械臂等級}}$$ 計算；若為 <Color color="#ff55ff">LuV</Color> 或以上，則按 $$1.4^{\text{機械臂等級}}$$ 計算。你最多可以同時放入 16 個機械臂，其總衰減增益還會再乘以 $$\sqrt{\text{機械臂數量}}$$。每分鐘，<Color id="GREEN">LNE</Color> 都有一定機率損毀 __一個__ 機械臂，計算公式如下：

<Latex formula="\text{損毀機率} = \frac{\text{機械臂數量}}{45 \times (1+\text{機械臂等級})}"/>

### 毒性殘留物

<Color id="GREEN">LNE</Color> 在燃燒酸液時會產生 <Color id="RED">毒性殘留物</Color>。如果殘留物數量超過機器容量，機器就會爆炸。每 tick，毒性殘留物都會按照下列公式 __增加__ 和 __減少__：

<Latex formula="\text{+殘留物}=\text{殘留物生成係數} \times \text{燃料消耗量(L)} \times \text{隨機}(0.5:15)">
  - <Latex formula="\text{殘留物生成係數} = 0.05 \times \text{基礎燃料值 (EU/L)}^{0.8}"/>
</Latex>
<Latex formula="\text{-殘留物}=\text{基礎衰減} \times \text{衰減增益} \times (\text{毒性殘留物})^{0.08}"/>

當 <Color id="GREEN">LNE</Color> 被禁用時，殘留物衰減速度會降低為原來的 1/10，因此這些公式並不適合在所有時刻機械套用。

## 毒性殘留物感應倉 <ItemImage id="gregtech:gt.blockmachines:3019"/>

<Color id="GREEN">毒性殘留物感應倉</Color> 可以替換任意分級機械方塊，並讓發電機圍繞危險系統做自動化時更加方便。它會讀取發電機當前的 <Color id="RED">毒性殘留物</Color> 數值，並提供一個介面，讓你按不同閾值配置對應的紅石輸出行為。