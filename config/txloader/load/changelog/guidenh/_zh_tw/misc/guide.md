---
navigation:
  title: GuideNH
  parent: misc.md
  icon: minecraft:book
categories:
    - Miscellaneous Changes
author: Skorched
date: 2026-05-27
---

# GuideNH

GuideNH 是 2.9 中加入的全新模組，目標是把過去埋在任務書裡，或者散落在 Wiki 等站外頁面上的資訊，更直接地搬進遊戲內。

> [!IMPORTANT]
> 它的目標並不是 __替代__ Wiki，而是提供那些真正關鍵、足夠你順利起步的遊戲內資訊

## 用法

把滑鼠移到左側邊緣，會彈出「導航」欄。這裡會顯示各份指南定義的「頂級」分類。大多數指南通常會按模組分區（例如 AE2 指南放在 AppliedEnergistics2 分類下），當然也有例外，比如你現在正在讀的更新日誌。

從這裡點開分類後，就能看到該分類下的所有頁面。分類索引頁本身也可以點選，它會給出該分類的基礎概覽，並列出所有下屬頁面的連結。

你還可以在導航欄右側給頁面加書籤；而主頁（從頂部欄進入）則會顯示推薦指南，以及你的閱讀歷史。

搜尋功能同樣是內建的，所以你不用自己再去外部找關鍵詞。

指南作者還可以給頁面設定一個物品或方塊作為 `item_id`，這樣你無論在背包裡還是在 NEI 裡，都可以透過 「按住 [G] 開啟指南」 直接跳到對應頁面。

## 功能

這個模組支援的功能其實多到沒法在這裡認真列完，所以這裡只能零散擺幾段展示內容，讓你大概感受一下它能渲染出哪些花樣：

<Color id="GREEN">這 _就_ 是一個 __範例__，用來展示 ~~同樣~~ <u>不同</u> ___格式___</Color>

<GameScene width="420" height="280" zoom={3} interactive={true}>
  <ImportStructure src="../assets/reworks/coke_oven.snbt" />
  <ImportPonder src="../assets/reworks/coke_oven.json"/>
</GameScene>

<br clear="all"/>

<Latex tooltip="看吧媽媽！有提示文字！" color="FF55FF" formula="\text{EU/t} (\leq \dot{m}^*) = \dot{m} \times \Biggl( 1 - \frac{|\dot{m} - \dot{m}^*|}{\dot{m}^*} \Biggr) \times 1.0 \times \eta">
  - $$\dot{m}$$: 當前 <Color id="GREEN">流量</Color>
  - $$\dot{m}^*$$: 最佳流量
  - $$\eta$$: 效率
</Latex>

<br clear="all"/>

<FunctionGraph title="基於助燃劑比例的燃料效率" xRange="0..2" domain="0..2" xLabel="助燃劑與燃料比例（$$R$$）" yLabel="效率（%）"> <Plot expr="1.5*e^((-0.04)/x)*100" color="#ff55ff" label="氣體/柴油燃料（C=0.04）"/>
<Plot expr="1.5*e^((-0.005)/x)*100" color="#ffff55" label="火箭燃料（C=0.005）"/>
</FunctionGraph>

<br clear="all"/>

<RecipeFor id="gregtech:gt.blockmachines:15529" input="gregtech:gt.blockmachines:1246"/>

<br clear="all"/>

<GameScene>
  <ImportStructureLib controller="gregtech:gt.blockmachines:9500" />
</GameScene>

## 技術細節

GuideNH 使用 <Color id="GREEN">Markdown</Color> 頁面驅動，搭配 `YAML frontmatter`（頁頭後設資料）和 `MDX` 風格的執行時標籤。頁面會透過放入某個語言資料夾（例如 `_en_us`）來宣告所屬語言。

如果你想看完整的標籤列表，以及導航等細節具體如何處理，可以直接去看 [Wiki](https://github.com/ABKQPO/GuideNH)。