---
item_ids:
  - gregtech:gt.blockmachines:15547
navigation:
  title: 進階聚爆壓縮機
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15547
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 進階聚爆壓縮機

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15547"/>
</GameScene>
<Color id="GREEN">進階聚爆壓縮機（Density^2）</Color> 是一臺 IV 級多方塊，用於藉助炸藥壓縮板材與粉末。<Color id="GREEN">Density^2</Color> 是 <Color id="GREEN">聚爆壓縮機</Color> <ItemImage id="gregtech:gt.blockmachines:1001"/> 的直接升級版，因為它擁有 <Color id="RED">200%</Color> 速度、汙染減半，並且每兩個電壓等級會額外提供 1 並行。到了 UHV 階段，它會被 [電動聚爆壓縮機](./eic.md) <ItemImage id="gregtech:gt.blockmachines:15563"/> 取代。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制保持不變

## 搭建
<Color id="GREEN">Density^2</Color> 沒有分級結構部件。匯流排和倉室可以替換結構中任意位置的強化鎢鋼機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15547"/><ItemImage id="gregtech:gt.blockmachines:15547"/>
- 80 個 <ItemLink id="gregtech:gt.blockcasings13:4"/><ItemImage id="gregtech:gt.blockcasings13:4"/>
- 50-60 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 24 個 <ItemLink id="gregtech:gt.blockframes:316"/><ItemImage id="gregtech:gt.blockframes:316"/>
- 4 個 <ItemLink id="gregtech:gt.sheetmetal:86"/><ItemImage id="gregtech:gt.sheetmetal:86"/>
- 4 個 <ItemLink id="gregtech:gt.blockframes:86"/><ItemImage id="gregtech:gt.blockframes:86"/>
- 1+ 個能源倉（任意強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">Density^2</Color> 的每個側面都可以共牆，以節省機械方塊、框架、精煉石墨塊和匯流排/倉室。但要注意，這 <u>__不包括__</u> 整個中央石墨球體。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">Density^2</Color> 是 <Color id="GREEN">聚爆壓縮機</Color> <ItemImage id="gregtech:gt.blockmachines:1001"/> 的直接升級版，因為它汙染減半、速度翻倍，並且每兩個電壓等級會額外提供 1 並行，如下表所示。

| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 8 | 8 |


聚爆壓縮機的全部配方都屬於 LV 等級，並且要求使用下列任意一種炸藥。不同炸藥、不同配方所需的數量並不相同。火藥桶雖然需求量通常更大，但火藥本身可以透過碳、硫和硝石輕鬆合成；TNT 與工業 TNT 的核心成本則基本都是甲苯，而甲苯主要透過蒸餾木焦油和/或重燃油獲得；炸藥棒的大頭則是甘油，而甘油可以透過種子油/魚油走可再生路線持續供應。整體來看，最佳也最可再生的方案，仍然是直接用 <Color id="GREEN">爆炸蜂</Color> 被動產出大量工業 TNT，完全不需要自己手搓整套化工鏈。

- 火藥桶
- TNT
- 炸藥棒
- 工業 TNT