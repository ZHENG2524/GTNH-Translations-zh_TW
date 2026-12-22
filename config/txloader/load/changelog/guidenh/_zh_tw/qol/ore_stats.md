---
navigation:
  title: 礦石改動
  parent: qol.md
  icon: gregtech:gt.blockores2
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 礦石改動

礦石生成方式，以及玩家與礦石互動的體驗，這次都做了一些不錯的改動。下面分項說明。

# 礦脈統計頁
<FloatingImage src="../assets/qol/vein_stats.png" align="left" displayWidth="128" wrap="square">
  <ImageAnnotation>
    新版「礦脈統計」頁面
  </ImageAnnotation>
</FloatingImage>

NEI 裡的 <Color id="GREEN">礦脈統計</Color> 頁面這次做了很明顯的翻修，現在同時涵蓋了「礦脈統計」、「小礦統計」和「地下流體統計」頁面。

除了介面更清爽以外，現在把滑鼠停在某個會生成該礦脈的世界上時，還會顯示這種礦脈在那個世界中每個礦石區塊的生成機率。

新版頁面保留了舊設計中的原有資訊，但如果你的介面縮放允許，它現在還能在一頁裡同時顯示多種礦脈類型。

像 __BartWorks__ 這類模組中的礦石也已經被重構到同一套系統中，不會再出現你搜不同礦石時行為不一致的怪問題。

# 礦石生成改動

- <Color id="GREEN">BartWorks</Color> 和 <Color id="RED">GT++</Color> 生成的礦石，現在都已經被重做成更接近 GregTech 礦脈的生成方式。
- 小行星現在更常見了，但為了平衡，體積也相應變小。
- 小行星帶中新增了 <Color color="#DBF1FD">冰小行星</Color>。
- 礦脈現在更不容易被空氣擦除。
- 一些原本缺失的礦脈現在也已經被加入 NEI，查詢更方便，內容也更統一。