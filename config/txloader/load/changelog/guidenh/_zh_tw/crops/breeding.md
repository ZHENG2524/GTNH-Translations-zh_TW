---
navigation:
  title: 作物雜交
  parent: crops.md
  icon: cropsnh:genericSeed
categories:
    - crops
author: Skorched
date: 2026-05-20
---

# 作物雜交

單靠把原版植物種到作物架上，能得到的種子終究有限。剩下的大多數種子，主要透過三種方式獲得，這頁就按這三種來講。至於發生在「世界中」的雜交方式，只要佈置滿足條件，作物每次都會有 50/50 的機率要麼 [擴種](spreading.md)，要麼真的發生雜交。

## 確定型雜交

<FloatingImage src="../assets/crops/determine.png" displayWidth="128" wrap="square" align="left">
  <ImageAnnotation>
    確定型雜交範例
  </ImageAnnotation>
</FloatingImage>

確定型雜交指的是：目標種子擁有某種「配方」。

這時你只要按照配方要求，擺出兩株成熟親本，並在中央放一組雙作物架，同時保證目標作物所需的生長環境有效即可。如果當前存在可行的確定型雜交，那麼新植物一定只會是以下兩種結果之一：要麼是某一親本的擴種副本，要麼就是目標作物本身。此時不會觸發池型突變。

<br clear="all">

## 池型雜交

<FloatingImage src="../assets/crops/pools.png" displayWidth="128" wrap="square" align="left">
  <ImageAnnotation>
    作物突變池範例
  </ImageAnnotation>
</FloatingImage>

對於絕大多數作物，基礎種子的獲取方式其實都是 <Color id="GREEN">池型雜交</Color>。

只要查任意一個已掃描作物的用途，就能看到這裡這類頁面，它會顯示該種子所屬的全部「池」。如果你想透過這種方式生成某個目標作物，那麼兩側的親本都必須來自與目標作物相同的突變池，並且同樣要滿足和確定型雜交相同的基本擺法與生長條件。

這種方法通常沒那麼「精準」。如果你前期沒有規劃好，那麼有效的輸出池裡往往不只包含你想要的那個作物。

<br clear="all">

## 作物培育機

更高階的作物則必須使用 <Color id="BLUE">作物培育機</Color> <ItemImage id="gregtech:gt.blockmachines:28025" />。它的產出是完全確定的，但具體是否成功，會受機器電壓等級影響：LV 只有 40% 成功率，而 ZPM 及以上則是 100%。

作物培育機裡的所有配方，都需要一組固定輸入（通常只是兩顆種子，但也可能更多）以及一定量的 <Color id="GREEN">富集肥料</Color>。這裡的配方提示其實有點誤導，因為實際肥料消耗同時取決於目標種子的等級和屬性。

舉個例子：假設我們想做一顆 <Color id="RED">鋁土礦種子</Color>。NEI 裡顯示的配方是：鍍鋅種子 + 鎳背草種子 + 鋁土礦石 + <Color id="GREEN">7560L 富集肥料</Color>。

但實際消耗會隨著輸入種子的屬性大幅變化：

- 1/1/1 輸入：<Latex formula="\text{肥料} = 6 \times 144 + (1 + 1 + 1) \times 72 = 1080L" />
- 31/31/31 輸入：<Latex formula="\text{肥料} = 6 \times 144 + (31 + 31 + 31) \times 72 = 7560L" />

這點特別關鍵，因為像 MV 作物培育機舉例，它的輸入流體槽只能容納 6,400L。

所以為了這個用途，你有時反而需要先把高屬性種子「降屬性」後再拿去配。