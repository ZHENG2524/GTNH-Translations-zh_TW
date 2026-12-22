---
navigation:
  title: 動力倉改動
  parent: qol.md
  icon: gregtech:gt.blockmachines:16030
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 動力倉改動

這次對動力倉主要做了兩項改動，下面分別說明。

## UV+ 的 256A 動力倉

是不是受夠了在有源變壓器上擺一堆 64A 動力倉？現在可以直接用這些了！

<Row gap="16" alignItems="center">
<ItemImage id="gregtech:gt.blockmachines:16030"/>
<ItemImage id="gregtech:gt.blockmachines:16031"/>
<ItemImage id="gregtech:gt.blockmachines:16032"/>
<ItemImage id="gregtech:gt.blockmachines:16033"/>
<ItemImage id="gregtech:gt.blockmachines:16034"/>
<ItemImage id="gregtech:gt.blockmachines:16035"/>
</Row>
<br clear="none">

現在從 <Color id="BLUE">UV</Color> 開始就能使用 256A 動力倉了！這能稍微減少後期重複堆動力倉的情況，也能讓導線裡的電流打包得更緊湊。

當然，這也順帶對多安倉整體做了一點小削弱，不過有得必有失。

<RecipeFor id="gregtech:gt.blockmachines:15100" />

## 緩衝動力倉移除

你是否用過 <ItemLink id="gregtech:gt.blockmachines:904" showIcon="true" />，然後納悶為什麼不能直接上 TecTech 的 4A 版本？現在可以了。

這些過去的老古董已經正式棄用，並從 IV 開始完全由 4A 動力倉取代。

如果你手裡還有已經做出來的緩衝版，也可以直接合成為 4A 動力倉。

<RecipeFor id="gregtech:gt.blockmachines:15200" input="gregtech:gt.blockmachines:904" />