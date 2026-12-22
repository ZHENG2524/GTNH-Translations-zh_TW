---
item_ids:
  - gregtech:gt.blockmachines:15555
navigation:
  title: 工業鍛造錘
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15555
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 工業鍛造錘

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15555"/>
</GameScene>
<Color id="GREEN">工業鍛造錘</Color> 是一臺 IV 級多方塊，用於在鐵砧上鍛打金屬。<Color id="GREEN">工業鍛造錘</Color> 是單方塊 <Color id="GREEN">鍛造錘</Color> 以及 <Color id="GREEN">蒸汽衝壓機</Color> <ItemImage id="gregtech:gt.blockmachines:31083"/> 的直接升級版，因為它擁有 200% 速度，並可提供 $$\text{電壓等級} \times \text{螺線管等級} \times 6$$ 並行（最高 1080）。

<br clear="all"/>

## 搭建
<Color id="GREEN">工業鍛造錘</Color> 有一個分級結構部件。螺線管超導線圈決定機器的總並行數。匯流排和倉室可以替換結構中任意位置的鍛造機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `solenoid` 子通道指定螺線管超導線圈的等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15555"/><ItemImage id="gregtech:gt.blockmachines:15555"/>
- 10-29 個 <ItemLink id="miscutils:gtplusplus.blockcasings.5:6"/><ItemImage id="miscutils:gtplusplus.blockcasings.5:6"/>
- 20 個 <ItemLink id="bartworks:bw.werkstoffblockscasingadvanced.01:32100"/><ItemImage id="bartworks:bw.werkstoffblockscasingadvanced.01:32100"/>
- 3 個螺線管超導線圈（分級） <ItemImage id="gregtech:gt.blockcasings.cyclotron_coils:10"/>
- 2 個 <ItemLink id="gregtech:gt.blockcasings13:4"/><ItemImage id="gregtech:gt.blockcasings13:4"/>
- 1+ 個能源倉（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意鍛造機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">工業鍛造錘</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">工業鍛造錘</Color> 是單方塊 <Color id="GREEN">鍛造錘</Color> 與 <Color id="GREEN">蒸汽衝壓機</Color> 的直接升級版，因為它擁有 200% 速度，並可提供 $$\text{電壓等級} \times \text{螺線管等級} \times 6$$ 並行。

機器的並行完全取決於控制器所執行的電壓等級，以及你放入的 <Color id="GREEN">螺線管超導線圈</Color> 等級。若只是作為穩定高並行的鍛造錘使用，這臺多方塊本身沒有額外機制，核心價值就是以更高吞吐量批次完成錘鍊配方。