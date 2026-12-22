---
navigation:
  title: 共享勘探
  parent: qol.md
  icon: gregtech:gt.detrav.metatool.01:100
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 共享勘探

這次針對 <Color id="GREEN">Visual Prospecting</Color> 在多人遊戲中的工作方式做了大幅體驗最佳化。新發現的勘探結果現在會立刻共享給同一隊伍裡的所有成員（準確說，是同一個 [GTNH 隊伍](../misc/gtnh_teams.md) 的成員）。

如果你以前用過 <Color id="RED">Shared Prospecting</Color>，可以把這套功能理解成相同思路的正式整合版，只是這次真正可用，而且也做過最佳化。

另外，為了讓地下流體勘探結果更容易區分，現在每種流體都會帶有彩色覆蓋層，顏色與高階探礦工具裡顯示的顏色保持一致。

作為這次重構的一部分，還加入了下面這些命令：

| 指令 | 權限等級 | 作用 |
| --------------- | --------------- | --------------- |
| `/vp_client_cache_reset` | - | 重置客戶端本地勘探快取 |
| `/vp team info [detailed]` | 0 | 顯示你所在隊伍的資訊 |
| `/vp_team_info <player> [detailed]` | 2 | 顯示目標玩家所在隊伍的資訊 |
| `/vp_admin team upload <player>` | 2 | 將一名玩家本地快取裡的勘探結果上傳到隊伍資料 |
| `/vp_admin team clear` | 2 | 清空隊伍勘探資料 |
| `/vp_admin servercache rebuild all` | 4 | 在服務端重建全部快取 |
| `/vp_admin servercache rebuild spawn` | 4 | 在服務端重建出生點區塊的快取 |
