---
navigation:
  title: 作物擴散
  parent: crops.md
  icon: cropsnh:cropSticks
categories:
    - crops
author: Skorched
date: 2026-05-21
---

# 作物擴種

> [!NOTE]
> 這頁預設你已經看過 [作物基礎](basics.md)，或者至少已經熟悉作物和它們屬性的基本概念

假設你已經拿到了想要的作物。一株顯然不夠，但如果每次都重新一點點養屬性，想鋪滿整片田就太折磨了。這時就可以利用 <Color id="GREEN">作物擴種</Color> 來幫忙。

好了同學們，老師不在，直接放教學片！

<GameScene width="420" height="280" zoom={2.5} interactive={true}>
  <ImportStructure src="../assets/crops/spreading.snbt" />
  <ImportPonder src="../assets/crops/spreading.json" />
</GameScene>

# 說明：

如果你不想看上面的演示，或者想要更細一點的解釋，這裡給出文字版。

## 擴種

想讓作物擴種，必須在它旁邊放一格交叉作物架（同一位置放兩次），並且其下方必須是目標作物可接受的土壤。如果該作物還有「土壤下方方塊」要求，那麼新作物目標格同樣也必須滿足。

這些要求都能在 NEI 的 「Crops」 頁面中檢視：

<RecipeFor id="minecraft:log" input="cropsnh:genericSeed" float="left" wrap="square"/>

如果這株作物可以在旁邊那組作物架上生長，它就會嘗試擴種，把自己複製到那組作物架上。

新作物的屬性範圍，在未施肥時會落在 `-2:+4`，施肥時則會變成 `+0:+4`。也就是說，如果你從單株作物開始，並把整片田管理成持續施肥的狀態，那麼只要時間夠長，你最終一定能養出滿屬性（31/31/31）的種子。

<br clear="all" />

## 雜草

只要土壤沒有施加除草劑 <ItemImage id="cropsnh:weedEX" />，雜草就總會嘗試長在 <Color id="RED">***任何***</Color> 作物架上，不管是不是雙作物架。

雜草非常煩，因為它們會繼續擴散，侵蝕你的整片農田，並引出其他問題，比如……

## 病害

和舊系統不同，雜草 **不會直接摧毀** 其他作物，而是會讓它們變成 <Color id="RED">生病</Color> 狀態。生病的作物無法產出，必須使用 <Color id="GREEN">植物治癒劑</Color> <ItemImage id="cropsnh:plantCure" /> 才能治好。