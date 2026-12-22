---
navigation:
  title: 養分點數
  parent: crops.md
  icon: cropsnh:fertilizer
categories:
    - crops
author: Skorched
date: 2026-05-20
---

# 營養點數

在底層機制裡，所有作物都有一個 <Color id="GREEN">營養評分</Color>。這個數值決定了作物的生長速度。

你的作物可以透過多種方式獲得營養點數；而為了避免它們生病，最好始終讓它們至少吃到下面幾項加成中的一部分：

- <Color id="BLUE">水分</Color> - 最多 __+10 點__
- <Color id="GREEN">肥料</Color> - 最多 __+10 點__
- <Color id="RED">天空可見</Color> - 只要作物能看到天空，最多可獲得 __+2 點__
- <Color color="#FF55FF">偏好生物群系</Color> - 如果匹配偏好標籤（炎熱、沙地等），最多可獲得 __+28 點__。如果沒有命中偏好標籤，那麼高濕度環境最多可提供 __+14 點__。濕度低於 50% 沒有任何加成，達到 80% 及以上時濕度加成封頂為 14 點。如果你的基地濕度太差，可以去看看 <QuestLink id="AAAAAAAAAAAAAAAAAAAJbw==" /> 裡列出的一些解決辦法。

所有作物的基礎 <Color id="GREEN">營養評分</Color> 都是 5。你可以用 <ItemLink id="gregtech:gt.metaitem.01:32762" /> <ItemImage id="gregtech:gt.metaitem.01:32762" /> 來檢視當前評分。