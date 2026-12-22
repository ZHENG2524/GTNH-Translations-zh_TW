---
navigation:
  title: 植物魔法NEI處理器清理
  parent: magic_nei.md
  icon: Botania:lexicon
categories:
    - Magic NEI
author: koolkrafter5
date: 2026-06-10
---

# 植物魔法 NEI 整理

這次更新裡，Botania 的多個 NEI 處理器也做了整理和修復：

- 現在查詢物品配方時，不只會顯示用途，也會一併顯示對應的辭典條目。
- 浮空花處理器現在可以使用 NEI 的 Overlay 按鈕，直接把物品放進背包/工作台網格。
- 現在終於可以完整檢視魔力池、花瓣藥臺和符文祭壇的全部配方了。以前這些處理器的點選區域會被物品擋住，所以你往往只能看到那個物品本身對應的一條配方；現在渲染順序已經調整，不會再被擋。
- 像魔力池（以及它的催化器）和花瓣藥臺這樣的合成站，不會再被錯誤加入收藏/樣板配方的原料列表中。
- 植物釀造器處理器現在會在左側顯示所有可以作為催化物來施加釀造效果的物品。
- 花瓣藥臺和符文祭壇的配方現在也會分別正確顯示「任意種子」和活石這類原料。

<Recipe id="minecraft:redstone" handlerId="botania.manaPool"/>
<Recipe id="Botania:rune:1" handlerId="botania.runicAltar"/>