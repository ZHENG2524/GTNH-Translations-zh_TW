---
item_ids:
  - gregtech:gt.blockmachines:15546
navigation:
  title: 熱解爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15546
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 熱解爐
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15546"/>
</GameScene>
<Color id="GREEN">熱解爐（PO）</Color> 是一臺 MV 級多方塊，用於把原木燒成木炭，並可額外產出一種流體副產物（例如煤氣、木煤氣、木醋液、木焦油或木炭副產物）。<Color id="GREEN">熱解爐</Color> 是基礎 <Color id="GREEN">焦爐</Color> <ItemImage id="gregtech:gt.blockmachines:236"/> 的直接升級版，因為它以電力驅動，只要供電足夠就可以超頻。它還會按加熱線圈等級獲得線性增長的速度加成。這些流體副產物對乙烯、苯和甲苯等有機化工產線都很有價值。儘管初始階段速度較慢，但一般仍更推薦使用 <Color id="GREEN">熱解爐</Color>，而不是 <Color id="GREEN">高階焦爐</Color> <ItemImage id="Railcraft:machine.alpha:12"/>，因為它的成長性更好，而且這些副產流體對推進流程至關重要。到了 EV 階段，這兩者都會被 <Color id="GREEN">工業焦爐</Color> <ItemImage id="gregtech:gt.blockmachines:15543"/> 取代。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次唯一的改動只有結構本身

## 搭建
<Color id="GREEN">熱解爐</Color> 有一個分級結構部件。加熱線圈決定機器的熱容，且整臺結構中的線圈必須全部使用同一等級才能成型。能源倉、維護倉以及輸出匯流排/輸出倉可以替換結構 <u>__底層__</u> 的任意熱解爐機械方塊；消聲倉、輸入匯流排與輸入倉則可以替換結構 <u>__頂層__</u> 的任意熱解爐機械方塊。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻，這點和工業高爐以及絕大多數 GregTech 多方塊一致。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `coil` 子通道指定加熱線圈等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15546"/><ItemImage id="gregtech:gt.blockmachines:15546"/>
- 60-68 個 <ItemLink id="gregtech:gt.blockcasingsNH:2"/><ItemImage id="gregtech:gt.blockcasingsNH:2"/>
- 12 個加熱線圈（分級） <ItemImage id="gregtech:gt.blockcasings5:11"/>
- 8 個 <ItemLink id="gregtech:gt.blockcasings2:13"/><ItemImage id="gregtech:gt.blockcasings2:13"/>
- 4 個 <ItemLink id="gregtech:gt.blockcasings3:14"/><ItemImage id="gregtech:gt.blockcasings3:14"/>
- 2 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 1+ 個能源倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意頂層機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意頂層機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意頂層機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 0+ 個輸出倉（任意底層機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">熱解爐</Color> 的每個側面都可以共牆，以節省機械方塊、框架和匯流排/倉室。其中甚至包括最多一半的加熱線圈，就像上圖所示那樣。強烈推薦這樣擺放，因為加熱線圈是整臺結構中最貴的部分。

## 使用
<Color id="GREEN">熱解爐</Color> 的速度加成會隨加熱線圈等級線性提升。更具體地說，使用白銅線圈時加工速度從 50% 起步，此後每提升一級加熱線圈，速度都會再增加 50%，如下表所示。表中還給出了一個基礎時長為 16 秒、且未發生超頻的配方作為參考。這個速度加成 <u>__不會__</u> 增加 <Color id="GREEN">熱解爐</Color> 的瞬時耗電，因為 EU/t 保持不變；相反，它實際上會減少總耗電量，因為機器執行時間更短了。

| 加熱線圈 | 速度 | 範例時長 | 總 EU |
| --------------- | --------------- | --------------- | --------------- |
| 白銅 | 50% | 32.00 秒 | 200% |
| 坎塔爾合金 | 100% | 16.00 秒 | 100% |
| 鎳鉻合金 | 150% | 10.67 秒 | 66.7% |
| 鈦鉑釩合金 | 200% | 8.00 秒 | 50.0% |
| 高速鋼-G | 250% | 6.40 秒 | 40.0% |
| 高速鋼-S | 300% | 5.33 秒 | 33.3% |
| 矽岩 | 350% | 4.57 秒 | 28.6% |
| 矽岩合金 | 400% | 4.00 秒 | 25.0% |
| 三元金屬 | 450% | 3.56 秒 | 22.2% |
| 通流琥珀金 | 500% | 3.20 秒 | 20.0% |
| 覺醒龍 | 550% | 2.91 秒 | 18.2% |
| 無盡 | 600% | 2.67 秒 | 16.7% |
| 海珀珍 | 650% | 2.46 秒 | 15.4% |
| 永恆 | 700% | 2.29 秒 | 14.3% |

<Color id="GREEN">熱解爐</Color> 的主要用途是把原木燒成木炭，並額外產出 <u>__一種__</u> 流體副產物。具體產出哪一種，由放在輸入匯流排或控制器中的程式設計電路決定。最常見的選擇是 <Color id="GREEN">木炭副產物</Color>，因為它可以在 <Color id="GREEN">蒸餾塔</Color> <ItemImage id="gregtech:gt.blockmachines:1126"/> 中進一步拆分為二甲苯、木煤氣、木醋液和木焦油。另一個常見選擇是 <Color id="GREEN">木焦油</Color>，這樣能更直接、更高效地為硝基苯產線供料。

你還可以選擇額外供應氮氣來提高機器速度。每處理 16 個原木，若供應 1,000L 氮氣，就能讓機器的處理速度翻倍；這一行為同樣由放在輸入匯流排或控制器中的程式設計電路決定。