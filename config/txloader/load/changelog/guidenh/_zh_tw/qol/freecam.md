---
navigation:
  title: 自由視角
  parent: qol.md
  icon: Botania:cosmetic:25
categories:
    - Quality Of Life
author: Skorched
date: 2026-05-16
---

# 自由視角

2.9 現在加入了 Freecam 模組。想給自己最新的瘋狂建築找一個完美角度來截圖炫耀的人，這功能正合適。

## 功能：

- 提供 Creative 和 Static（無漂移）兩種移動模式
- 鏡頭碰撞箱低於半格，因此連半磚下面都能鑽進去
- <Color id="GREEN">三腳架系統</Color>：按住 _切換_ 鍵再按數字鍵，可以儲存鏡頭位置
- 四種碰撞模式：
- - 完整碰撞
- - 忽略透明方塊（非不透明方塊）
- - 忽略可開啟方塊（門、活板門等）
- - 無（穿牆）
- 可配置是否開啟全亮度、去除霧效、顯示手部，以及初始視角

## 預設按鍵：

- F4 - 切換 Freecam（當前綁定：<KeyBind id="key.freecam.toggle"/>）
- F4 + 1-9 - 開啟或切換到 <Color id="GREEN">三腳架</Color> 槽位（當前綁定：<KeyBind id="key.freecam.toggle" /> + 1-9）
- F4 + C - 切換玩家/鏡頭控制（當前綁定：<KeyBind id="key.freecam.playerControl" />）
- F4 + R - 重置所有 <Color id="GREEN">三腳架</Color>（當前綁定：<KeyBind id="key.freecam.resetTripods" />）
- 滑鼠滾輪 - 調整飛行速度

> [!NOTE]
> 伺服器服主可以強制指定碰撞模式，或直接對玩家禁用這個模組