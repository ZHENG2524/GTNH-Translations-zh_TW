---
item_ids:
  - gregtech:gt.blockmachines:15557
navigation:
  title: 地熱鍋爐
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15557
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 地熱鍋爐

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15557"/>
</GameScene>
<Color id="GREEN">地熱鍋爐</Color> 是一臺 IV 級多方塊，利用岩漿、熔岩岩漿、熱冷卻液或熱太陽能鹽的熱量，把水蒸發為蒸汽。它還能從岩漿或熔岩岩漿中回收少量副產物，但前提是控制器中裝有 <Color id="GREEN">岩漿濾網</Color>。<Color id="GREEN">地熱鍋爐</Color> 不消耗電力，也不消耗傳統燃料，但只要供水不足，依舊存在爆炸風險。4 種高溫流體配方的輸入輸出速率全部固定，沒有任何調節空間。高溫流體會 100% 回收成對應的低溫版本，而蒸汽在 [大型蒸汽渦輪](./large_steam_turbine.md) 滿效率執行時，也能 100% 回收為蒸餾水，從而形成可持續閉環。你也可以改用蓄水倉供水，再把多餘蒸餾水直接銷毀。到了 LuV，<Color id="GREEN">地熱鍋爐</Color> 在蒸汽吞吐方面會被 <Color id="GREEN">超級熱交換機</Color> <ItemImage id="gregtech:gt.blockmachines:32017"/> 和 <Color id="GREEN">特大熱交換機</Color> <ItemImage id="gregtech:gt.blockmachines:31079"/> 取代。

<Color id="GREEN">地熱鍋爐</Color> 與 <Color id="GREEN">大型熱交換機（LHE）</Color> <ItemImage id="gregtech:gt.blockmachines:1154"/> 十分相似。區別在於：LHE 吞吐更高、沒有副產物、只接受蒸餾水，而且不接受熔岩岩漿。換句話說，如果你是為了鉭、鎢酸鹽或金等資源，就用 <Color id="GREEN">地熱鍋爐</Color>；如果是純發電，則更偏向使用 <Color id="GREEN">大型熱交換機</Color>。

[GTNH Power Planner](https://docs.google.com/spreadsheets/d/1KDitUw4xMIhlRBaEzPe62n_0hlhH37H9E1voBPCXKN4/edit)
<br clear="all"/>

> [!NOTE]
> 這臺多方塊這次只改了結構，機制本身保持不變

## 搭建
<Color id="GREEN">地熱鍋爐</Color> 沒有分級結構部件。維護倉和消聲倉可以替換結構中的任意 <Color id="GREEN">熱抑制機械方塊</Color>。輸入倉和輸出倉則可以替換任意 <Color id="GREEN">熱處理機械方塊</Color> 或 <Color id="GREEN">強化鎢鋼機械方塊</Color>，不需要平均分佈，也不要求任何特定佈局。強烈建議使用 <Color id="GREEN">蓄水倉</Color> 來持續提供充足供水；如果不用，也可以讓高溫流體與水共用同一個輸入倉，同樣地，低溫流體與蒸汽也可以共用同一個輸出倉。由於機器本身不耗電，所以 <Color id="RED">沒有能源倉</Color>。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15557"/><ItemImage id="gregtech:gt.blockmachines:15557"/>
- 20-25 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:11"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:11"/>
- 10-17 個 <ItemLink id="gregtech:gt.blockcasings4"/><ItemImage id="gregtech:gt.blockcasings4"/>
- 10-17 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2"/><ItemImage id="miscutils:gtplusplus.blockcasings.2"/>
- 16 個 <ItemLink id="miscutils:blockFrameGtMaragingSteel350"/><ItemImage id="miscutils:blockFrameGtMaragingSteel350"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings2:15"/><ItemImage id="gregtech:gt.blockcasings2:15"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings2:12"/><ItemImage id="gregtech:gt.blockcasings2:12"/>
- 1 個維護倉（任意熱抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意熱抑制機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入倉（任意熱處理機械方塊或強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意熱處理機械方塊或強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />
- 1+ 個輸出倉（任意熱處理機械方塊或強化鎢鋼機械方塊） <ItemImage id="gregtech:gt.blockmachines:60" />

### 共牆
<Color id="GREEN">地熱鍋爐</Color> 的每個側面都可以共牆，以節省機械方塊、框架與倉室。由於所有輸入輸出速率都固定，因此共用輸入倉或輸出倉都沒有問題。只要確保所有 <Color id="GREEN">地熱鍋爐</Color> 都能持續吃到足夠的水，並且輸出倉足夠大，能承受合併後的總蒸汽吞吐即可（10,000 L/t 的過熱蒸汽至少需要 LV+ 輸出倉）。

## 使用
<Color id="GREEN">地熱鍋爐</Color> 利用岩漿、熔岩岩漿、熱冷卻液或熱太陽能鹽的熱量，把水蒸發為蒸汽。必要時也可以使用蒸餾水。<Color id="GREEN">地熱鍋爐</Color> 不消耗電力，但如果連續 10 秒以上缺水，就會爆炸。在它執行時補水，或直接拆掉控制器，都是安全的。<Color id="RED">沒有水就絕不會產蒸汽</Color>。

<Color id="GREEN">地熱鍋爐</Color> 擁有獨立的效率值，而該效率與蒸汽產率直接正相關，因此也會直接影響閉環系統中能迴流多少蒸餾水。當地熱鍋爐執行時，效率會線性上升；一旦閒置，則幾乎立刻歸零。到達滿效率大約需要 42 秒，因此保持穩定的高溫流體供應極其重要。每個維護問題都會讓最大效率降低 10%。

## 熱交換
<Color id="GREEN">地熱鍋爐</Color> 每秒會把高溫流體轉化為對應的低溫流體，同時把水轉化為蒸汽。產出的蒸汽種類只取決於輸入高溫流體的種類，並不會隨著輸入速率變化，因為這些速率全部固定。超出配方需求的多餘輸入 <Color id="RED">不會</Color> 被消耗。

## 副產物
<Color id="GREEN">地熱鍋爐</Color> 的主要用途之一，就是從岩漿或熔岩岩漿中提取副產物。除黑曜石以外，其餘副產物都要求控制器內放有 <Color id="GREEN">岩漿濾網</Color>，否則根本沒有產出機會。岩漿濾網初始有 100 點耐久，每次執行有 1/30 的機率損失 1 點耐久。也就是說，一個岩漿濾網的平均壽命約為 3000 次執行，也就是 50 分鐘。熱冷卻液和熱太陽能鹽不會產出任何副產物，因此也完全用不上岩漿濾網。無論是否裝有濾網，蒸汽本身照常產出。

岩漿來源包括 <Color id="GREEN">永燃甕</Color> <ItemImage id="ThaumicExploration:everburnUrn"/>、Ross128b 上的 <Color id="GREEN">流體鑽機</Color> <ItemImage id="gtneioreplugin:blockDimensionDisplay_Rb"/>，以及由 <Color id="GREEN">激化蜂窩</Color> <ItemImage id="Forestry:beeCombs:2"/> 提取的磷。三者之中，<Color id="GREEN">永燃甕</Color> 是最優方案，因為它不需要電力，也能直接和 <Color id="GREEN">地熱鍋爐</Color> 放在一起。

## 發電
儘管這不是它的主要用途，<Color id="GREEN">地熱鍋爐</Color> 產出的蒸汽仍可透過一串 [大型蒸汽渦輪](./large_steam_turbine.md) 來發電，順序如下。兩種蒸汽的轉換比例是固定的，因此前一級的輸出可以直接餵給後一級。滿效率時，100% 的蒸汽都能回收成蒸餾水，從而形成可持續閉環。後期也可以改用對應的特大渦輪變體。相同最佳流量下，過熱蒸汽的 EU 產出是普通蒸汽的 2 倍。

- 大型高壓蒸汽渦輪：處理過熱蒸汽，並以 1:1 比例將其轉回普通蒸汽。
- 大型蒸汽渦輪：處理普通蒸汽，並以 160:1 比例將其轉回蒸餾水。

如果蒸汽吞吐高到普通蒸汽閥或流體管道已經吃不下，那麼就改用流體 P2P 隧道。它沒有傳遞上限，而且會把全部流體均勻分配到所有輸出端。