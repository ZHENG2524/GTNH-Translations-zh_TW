---
navigation:
  title: 自動售貨機
  parent: qol.md
  icon: gregtech:gt.blockmachines:2741
categories:
    - Quality Of Life
    - New Multiblocks
author: Skorched
date: 2026-05-16
---

# 自動售貨機

<GameScene wrap="square" align="right">
  <ImportStructure src="../assets/qol/vending.snbt"/>
</GameScene>

是不是已經受夠了箱子套箱子，裡面全是暫時既不想用也用不上的各種硬幣？

那就看這裡。<Color id="GREEN">自動售貨機</Color> <ItemImage id="gregtech:gt.blockmachines:2741"/> 來了！

自動售貨機會在蒸汽時代做出第一批 GT 工具後解鎖。它是一臺新的小型多方塊，專門用來處理所有基於硬幣的儲存和交易。它完整支援單人和隊伍遊玩，對前期倉儲壓力的緩解非常明顯。這也意味著任務書裡的硬幣交易頁面現在已經移除了。

自動售貨機對硬幣來說幾乎擁有無限儲存容量，並且會在內部自動處理不同「面額」的硬幣換算。你可以透過左側欄中的分類來找交易，也可以直接按產出物搜尋。機器內部還帶有一個小型快取，用於存放某些交易會用到、但不會被消耗的必要物品。

## 團隊相容

前面提到過，自動售貨機對隊伍也完全可用。

對單人玩家來說，冷卻機制本質上和舊任務書交易頁差不多：每個交易都有各自的冷卻時間，同時某些新交易還會受任務進度「門檻」限制，只有推進到對應階段後才會解鎖。

而對團隊玩家來說，錢包本身是聯動的，你可以切換使用「團隊錢包」或「個人錢包」。如果使用團隊錢包消費，冷卻次數會按隊伍人數擴充。比如你們是 3 人隊，而某件產物有 10 分鐘冷卻，那麼這 10 分鐘內就總共可以進行最多 3 次交易。

這些交易也不再要求必須由每名隊員各自單獨完成；現在你可以「代表」另一名隊員完成交易。

## AE2 整合

交易與硬幣儲存現在也已經完整接入新的 <Color id="GREEN">ME 自動售貨機上行鏈路倉</Color> <ItemImage id="gregtech:gt.blockmachines:2742"/>