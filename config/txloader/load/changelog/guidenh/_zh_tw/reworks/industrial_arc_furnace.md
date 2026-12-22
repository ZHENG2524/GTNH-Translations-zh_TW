---
item_ids:
  - gregtech:gt.blockmachines:15548
navigation:
  title: 工業電弧爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15548
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-31
---

# 工業電弧爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15548"/>
</GameScene>
<Color id="GREEN">工業電弧爐（IAF）</Color> 是一臺 IV 級多方塊，用於藉助電弧對材料進行極高溫加熱、熔鍊與拆解。<Color id="GREEN">IAF</Color> 是單方塊 <Color id="GREEN">電弧爐</Color> 的直接升級版，因為它可以切換多種模式以應對不同用途，並且最高可提供 <Color id="RED">10 倍</Color> 速度、雙倍完美（8/4）超頻，以及 <Color id="BLUE">1024</Color> 並行。<Color id="GREEN">支援多安能源倉和雷射靶倉</Color>，適合激進超頻。對絕大多數配方來說，<Color id="GREEN">IAF</Color> 還可以改用電漿，而這一點在單方塊電弧爐上已經做不到了。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 不同模式："常規"、工業高爐模式（以 16 倍耗能處理工業高爐配方）、礦石模式（直接處理可熔爐冶煉的礦石/粗礦並產出熔融金屬）
> - 全新電極機制：<Color id="GREEN">IAF</Color> 現在必須使用電極物品，其屬性會直接決定機器的速度、並行、超頻與能耗；具體見後文

## 搭建
<Color id="GREEN">IAF</Color> 沒有分級結構部件。<Color id="GREEN">支援多安能源倉</Color>，可用於激進超頻。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15548"/><ItemImage id="gregtech:gt.blockmachines:15548"/>
- 175 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 10-173 個 <ItemLink id="gregtech:gt.blockcasings2"/><ItemImage id="gregtech:gt.blockcasings2"/>
- 101 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 72 個 <ItemLink id="bartworks:bw.werkstoffblockscasing.01:32090"/><ItemImage id="bartworks:bw.werkstoffblockscasing.01:32090"/>
- 30 個加熱線圈（任意等級） <ItemImage id="gregtech:gt.blockcasings5:13"/>
- 17 個 <ItemLink id="miscutils:miscutils.blockcasings:14"/><ItemImage id="miscutils:miscutils.blockcasings:14"/>
- 15 個 <ItemLink id="gregtech:gt.blockcasings13:4"/><ItemImage id="gregtech:gt.blockcasings13:4"/>
- 12 個 <ItemLink id="gregtech:gt.blockcasings13:2"/><ItemImage id="gregtech:gt.blockcasings13:2"/>
- 12 個 <ItemLink id="miscutils:miscutils.blockcasings:3"/><ItemImage id="miscutils:miscutils.blockcasings:3"/>
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1 個電極倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:14203" />
- 0+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />
- 0+ 個電極檢測倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:14204" />

### 共牆
<Color id="GREEN">IAF</Color> 的每個側面都可以共牆，以節省機械方塊和匯流排/倉室。不過在共用能源倉時必須格外小心，因為不同電極的安培需求並不相同。

## 使用
<Color id="GREEN">IAF</Color> 一共有 3 種工作模式，如下所示。無論選擇哪種模式，機器都會先經歷一個 <Color id="BLUE">啟動階段</Color>（常規/高爐模式為 6 秒，礦石模式為 10 秒），等電弧作業結束後還會再進入停機階段。機器的速度、並行、超頻與耗電，都由必須插入 <Color id="GREEN">電極倉</Color> 的電極決定。部分電極還帶有特殊加成，所以選型前最好先檢視 NEI 裡的提示資訊。

每次啟動時，機器都必須先完成起弧才能開始處理；而當配方全部完成後，還會額外經歷 6 秒的滅弧停機階段。

### 常規模式：
<Color id="GREEN">IAF</Color> 會在此模式下處理普通的電弧爐配方，包括回收配方。大多數常規配方還可以額外選擇使用電漿，而這一點在單方塊電弧爐上已經不再支援。

### 工業高爐模式：
<Color id="GREEN">IAF</Color> 現在可以處理全部工業高爐配方，但代價是耗能提高到原本的 16 倍。如果你的供電足夠充裕，這可以明顯減輕工業高爐陣列的壓力。

### 礦石模式：
<Color id="GREEN">IAF</Color> 可以在此模式下直接把礦石與粗礦處理成熔融金屬，但前提是這些輸入本身必須能被普通熔爐直接冶煉，不能是必須走完整處理線或工業高爐的那類礦石。

在該模式下，啟動時間為 10 秒。機器會吞入所有輸入匯流排中的礦石與粗礦；如果排隊中的礦石數量超過容量，啟動階段會立刻結束；如果連續 5 tick 都沒有新的礦石進入，啟動階段也會立刻結束。

## 電極維護
每當發生一次處理，<Color id="GREEN">電極倉</Color> 裡的電極都會受損。電極只能插入電極倉，而一旦你取出或更換電極，機器就會直接掉電失敗。即便是 0 tick 的瞬間替換也不例外，因此更換電極前必須先將機器停機。

- 當耐久低於 30% 時，有 5% 機率觸發一次隨機電弧浪湧（重新起弧）。
- 當耐久低於 10% 時，有 2% 機率把電弧中的物品直接損毀。

因此，最好根據耐久自動更換電極。<Color id="GREEN">電極檢測倉</Color> 可以讀取電極耐久，並在介面裡設定閾值，到線後輸出紅石訊號來協助自動化。

<Color id="GREEN">IAF</Color> <u>__不能__</u> 跨級處理配方。每次啟動時，機器都會瞬間抽取 $$\text{最大並行} \times \text{每並行安培} \times (1+\text{浪湧懲罰})$$ 安培；具體值會隨著電極不同而大幅波動，實際瞬時功耗可能非常高。