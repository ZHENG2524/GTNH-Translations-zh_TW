---
item_ids:
  - gregtech:gt.blockmachines:15535
navigation:
  title: 通用化學燃料引擎
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15535
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 通用化學燃料引擎
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15535"/>
</GameScene>
<Color id="GREEN">通用化學燃料引擎（UCFE）</Color> 是一臺 IV 級多方塊，幾乎可以把所有可燃液體都拿來發電。<Color id="GREEN">UCFE</Color> 基本上把 <Color id="GREEN">大型燃氣渦輪</Color> <ItemImage id="gregtech:gt.blockmachines:15527"/>、<Color id="GREEN">火箭引擎 F-1A</Color> <ItemImage id="gregtech:gt.blockmachines:996"/> 和 <Color id="GREEN">大型內燃引擎</Color> <ItemImage id="gregtech:gt.blockmachines:15533"/> 的燃料範圍揉進了一臺效率極高、而且 <Color id="RED">沒有 EU/t 上限</Color> 的機器裡。唯一的例外是半流質燃料，它們依然只能交給 <Color id="GREEN">大型半流質發電機</Color> <ItemImage id="gregtech:gt.blockmachines:31026"/>。除了燃料本身，機器還需要額外輸入 <Color id="GREEN">助燃劑</Color>，它會把燃料效率提升到最多 150%。火箭燃料所需的助燃劑遠少於燃氣/柴油類燃料。

[GTNH Power Planner ](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit?gid=589078529#gid=589078529)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，核心機制與舊版保持一致

## 搭建
<Color id="GREEN">UCFE</Color> 沒有分級結構部件。動力倉固定在結構背面中央。其餘倉室可以替換結構上的任意一塊 <Color id="GREEN">加強鈦機械方塊</Color>。<Color id="BLUE">支援多安能源倉和雷射靶倉</Color>，適合高功率發電。若你願意，燃料與助燃劑也可以共用同一個輸入倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15535"/><ItemImage id="gregtech:gt.blockmachines:15535"/>
- 100-115 個 <ItemLink id="gregtech:gt.blockcasings4:2"/><ItemImage id="gregtech:gt.blockcasings4:2"/>
- 72 個 <ItemLink id="gregtech:gt.blockframes:473"/><ItemImage id="gregtech:gt.blockframes:473"/>
- 39 個 <ItemLink id="gregtech:gt.blockcasings8"/><ItemImage id="gregtech:gt.blockcasings8"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings4:13"/><ItemImage id="gregtech:gt.blockcasings4:13"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings2:14"/><ItemImage id="gregtech:gt.blockcasings2:14"/>
- 10 個 <ItemLink id="gregtech:gt.blockcasings4:3"/><ItemImage id="gregtech:gt.blockcasings4:3"/>
- 1 個動力倉（背面中央機械方塊） <ItemImage id="gregtech:gt.blockmachines:30"/>
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />

### 共牆
<Color id="GREEN">UCFE</Color> 的每個側面都可以共牆，以節省機械方塊、框架和倉室。但輸入倉不在此列，因為它的位置受限。若想把材料節省到最大，推薦做垂直共牆，不過這樣需要把控制器翻轉過來。

## 使用
<Color id="GREEN">UCFE</Color> 每秒都會把輸入倉中的全部燃料和助燃劑一次性吃掉，然後在接下來 1 秒內把生成的能量送入動力倉。如果動力倉快取被灌滿，機器會立刻停機。若理論發電量超過動力倉的吞吐上限，超出的那部分電力會被直接清空。

儘管提示裡寫得像是有預熱過程，但 <Color id="GREEN">UCFE</Color> 實際上 <Color id="RED">沒有</Color> 任何預熱時間，啟動後會立刻以當前可達的最大功率輸出。因此它並不像大型內燃引擎那樣需要用 RS 鎖存器配合蘭波頓超級電容來省燃料。更簡單的做法是裝上能量探測覆蓋板和機器控制覆蓋板，讓 <Color id="GREEN">UCFE</Color> 在電量低於 95% 時自動開啟即可。

## 燃料
<Color id="GREEN">UCFE</Color> 可以使用燃氣、柴油類燃料和火箭燃料發電。最常見的選擇是硝基苯、高十六烷值柴油、高辛烷值汽油、濃縮肼燃料混合物以及綠色火箭燃料。需要注意的是，重燃油、原油、邪惡油這類半流質燃料 <Color id="RED">不包含</Color> 在內，因為它們只能交給 <Color id="GREEN">大型半流質發電機</Color> <ItemImage id="gregtech:gt.blockmachines:31026"/> 處理。

## 助燃劑
除了燃料本身，<Color id="GREEN">UCFE</Color> 唯一的額外輸入就是 <Color id="GREEN">助燃劑</Color>。這種流體會為燃燒反應提供必要條件，同時也會按照下式提升燃料效率。其中 $$C$$ 是與燃料類型相關的常數，$$R$$ 是助燃劑與燃料的流量比。最高效率為 150%，並且 <Color id="RED">不存在</Color> 軟上限，也沒有總 EU/t 封頂。

<Latex formula="EU/t = L/s \times EU/L \times 1.5e^{-C/R} \div 20">
  其中：
  - $$C$$：與燃料種類相關的常數
  - $$R$$：助燃劑與燃料的流量比
</Latex>

下圖展示了兩種不同 $$C$$ 值下，效率與助燃劑/燃料比值 $$R$$ 的關係。可以看到，火箭燃料大約在比值 0.5 左右就接近封頂，這意味著助燃劑輸入速率沒必要超過燃料輸入速率的 50%。而燃氣/柴油類燃料則要到 2.0 左右才基本吃滿，因此助燃劑輸入速率沒必要超過燃料的 200%。這個結論和燃料的能量密度無關，因為這裡的比值只看 L/s。

<FunctionGraph title="燃料效率與助燃劑比例關係" xRange="0..2" domain="0..2" xLabel="助燃劑/燃料比（$$R$$）" yLabel="效率（%）"> <Plot expr="1.5*e^((-0.04)/x)*100" color="#ff55ff" label="燃氣/柴油類燃料（C=0.04）"/>
<Plot expr="1.5*e^((-0.005)/x)*100" color="#ffff55" label="火箭燃料（C=0.005）"/>
</FunctionGraph>
