---
navigation:
  title: 完整顏色系統
  parent: misc.md
  icon: gregtech:gt.metaitem.02:32415
categories:
    - Miscellaneous Changes
author: Skorched
date: 2026-05-20
---

# 完整顏色系統

人生怎麼能少一點 <Color id="GREEN">顏色！</Color> 現在 GTNH 內建了一整套完整顏色系統！它可以作用在任務、告示牌、鐵砧、聊天，幾乎一切會渲染文字的地方！

## 包含的功能

- 經典 16 色全部支援，只要輸入 `\&` 加顏色代碼
- RGB 十六進位顏色，1600 萬色隨便用
- 漸變文字，做平滑顏色過渡
- 彩虹文字，為什麼不呢？
- 波浪文字，會動的彈跳效果
- 粗體、斜體、下劃線等格式，還能和任意顏色自由組合

# 用法

只要在文字前輸入顏色代碼，後面的文字就會一直保持該顏色，直到你使用另一種顏色，或者用 `\&r` 重置。

## 原版顏色：

| 程式碼 | 顏色 |
| -------------- | --------------- |
| `\&0` | <Color id="BLACK">黑色</Color> |
| `\&1` | <Color color="#0000AA">深藍色</Color> |
| `\&2` | <Color color="#00AA00">深綠色</Color> |
| `\&3` | <Color color="#00AAAA">深青色</Color> |
| `\&4` | <Color color="#AA0000">深紅色</Color> |
| `\&5` | <Color color="#AA00AA">深紫色</Color> |
| `\&6` | <Color color="#FFAA00">金色</Color> |
| `\&7` | <Color color="#AAAAAA">灰色</Color> |
| `\&8` | <Color color="#555555">深灰色</Color> |
| `\&9` | <Color color="#5555FF">藍色</Color> |
| `\&a` | <Color color="#55FF55">綠色</Color> |
| `\&b` | <Color color="#55FFFF">青色</Color> |
| `\&c` | <Color color="#FF5555">紅色</Color> |
| `\&d` | <Color color="#FF55FF">淺紫色</Color> |
| `\&e` | <Color color="#FFFF55">黃色</Color> |
| `\&f` | <Color color="#FFFFFF">白色</Color> |

## 格式：

| 程式碼 | 效果 |
| -------------- | --------------- |
| `\&l` | __粗體文字__ |
| `\&o` | _斜體文字_  |
| `\&n` | <u>下劃線文字</u> |
| `\&m` | ~~刪除線文字~~（刪除線） |
| `\&k` | 混淆文字（為方便閱讀，此處不渲染） |
| `\&z` | 波浪文字 |
| `\&r` | 重置為普通文字 |

## RGB 十六進位顏色：

16 色不夠？那就自己造！你可以使用任何合法的十六進位顏色代碼（實在不會，也可以去找個線上取色器）

| 程式碼 | 顏色 |
| -------------- | --------------- |
| `\&#FF6B4A` | <Color color="#FF6B4A">珊瑚橙</Color> |
| `\&#4ECDC4` | <Color color="#4ECDC4">柔和青綠</Color> |
| `\&#7B68EE` | <Color color="#7B68EE">岩板藍</Color> |
| `\&#FF69B4` | <Color color="#FF69B4">亮粉色</Color> |

## 漸變：

輸入 `\&g` 再跟上兩個合法的十六進位顏色，就可以在兩者之間生成一段漸變！比如輸入 `\&g\&#FF0000\&#FFFF00<你的文字>`，就能做出火焰色文字。

有一種特殊漸變還帶有專屬程式碼：輸入 `\&q` 就能得到彩虹效果！
