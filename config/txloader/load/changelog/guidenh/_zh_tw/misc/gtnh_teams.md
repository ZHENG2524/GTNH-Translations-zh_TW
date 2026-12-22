---
navigation:
  title: GTNH 隊伍
  parent: misc.md
  icon: minecraft:skull:3
categories:
    - Miscellaneous Changes
author: Skorched
date: 2026-05-30
---

# GTNH 隊伍系統

2.9 新增了一套新的隊伍系統，不過先別急著抄起乾草叉！這套系統的目標，是逐步替換整包裡目前幾乎所有舊有的隊伍系統。

預設情況下，所有玩家都會自動處在一個隊伍裡（哪怕只有你自己一個人）。標準指令列在本頁末尾。當前這套系統已經和 [自動售貨機](../qol/vending_machine.md) 以及 [共享勘探](../qol/shared_prospecting.md) 打通了；開發組也正在慢慢把更多內容遷到這套系統上，以免整包裡同時並存一堆不同的隊伍機制。

## 指令：

| 指令   | 作用    |
|--------------- | --------------- |
| `/gtnhteam help`   | 顯示這份指令列表   |
| `/gtnhteam info`   | 輸出你當前隊伍的成員列表   |
| `/gtnhteam invite <player>`   | 管理員以上可用：邀請一名線上玩家加入你的隊伍   |
| `/gtnhteam accept [team]`   | 接受一個待處理的隊伍邀請  |
| `/gtnhteam deny [team]`   | 拒絕一個待處理的隊伍邀請 |
| `/gtnhteam leave`   | 離開當前隊伍，並新建一個只包含自己的隊伍 |
| `/gtnhteam rename <new name>`   | 隊長可用：修改你的隊伍名稱 |
| `/gtnhteam promote <player>`   | 隊長可用：將成員提升為管理員，或將管理員提升為隊長 |
| `/gtnhteam demote`   | 隊長可用：將隊長降為管理員，或將管理員降為普通成員 |
