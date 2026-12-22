---
navigation:
  title: 太空電梯改動
  parent: qol.md
  icon: gregtech:gt.blockmachines:14003
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 太空電梯改動

<Color id="GREEN">太空電梯</Color> <ItemImage id="gregtech:gt.blockmachines:14003"/> 這次也拿到了一些很不錯的體驗最佳化。

# 共享太空電梯輸入

你有沒有想過多擺幾臺 <Color id="BLUE">太空電梯</Color> 來提高產量，卻又嫌不同模組之間重新分配算力太麻煩？

現在所有太空電梯的 __全部__ 採礦模組都可以共享算力與電漿了！

如果你還是想對某個模組精細控制算力和/或電漿分配，也仍然可以像以前一樣，單獨在那個模組上放對應倉室；這樣它就只會消耗你明確給它的那部分資源。

> [!NOTE]
> 這個功能只適用於採礦模組，太空組裝模組和泵模組都不能使用。
> 舊的搭法仍然會像以前一樣正常工作。

# 太空採礦介面改進

<FloatingImage src="../assets/qol/space_gui.png" align="left" wrap="square" displayWidth="128">
  <ImageAnnotation>
    新的 <Color id="RED">太空採礦實用面板</Color>
  </ImageAnnotation>
</FloatingImage>

<Color id="GREEN">太空採礦模組</Color> 的介面這次也進行了大規模更新，大幅減少了你去翻表格等遊戲外資料的需要。

介面裡新增了 3 個面板：

- <Color id="BLUE">太空採礦計算器</Color>：可以根據採礦機等級與距離設定，直接檢視某套配置可能產出什麼
- <Color id="RED">太空採礦實用面板</Color>：可以檢視所有不同的小行星，並快速判斷它們在當前距離、採礦機等級或無人機等級下是否可命中
- <Color color="#00ffff">小行星資訊面板</Color>：顯示某顆小行星的全部關鍵資訊，並可自動設定採礦距離，讓採礦機儘可能頻繁地命中它

當前所有可採掘目標現在也都會在篩選器中高亮顯示，讓你一眼就知道自己現在能挖什麼。