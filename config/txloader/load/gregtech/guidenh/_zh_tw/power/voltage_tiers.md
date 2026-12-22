---
navigation:
  title: "電壓等級"
  icon: gregtech:gt.metaitem.01:32598
  parent: power_index.md
  position: -1
---

# 電壓階段

GTNH 按照電壓值劃分了若干電壓階段，電壓的提升定義遊戲發展程序。

每個電壓階段對應的電壓範圍如下表所示。**標準電壓**是每個電壓階段的電壓上限。每提升一個等級，標準電壓通常變為 4 倍。每個電壓等級的標準電壓通常為 $$2 \times 4^n \text{ V}$$，其中 $$n$$ 為**等級序數**——ULV 為 0，LV 為 1，以此類推。

| 等級序數 | 縮寫 | 英文全稱 | 中文全稱 | 電壓範圍 (V) | 標準電壓 (V) |
|----------|------|----------|----------|-------------|------------|
| 0 | ULV | Ultra Low Voltage | 超低壓 | 1-8 | 8 |
| 1 | LV | Low Voltage | 低壓 | 9-32 | 32 |
| 2 | MV | Medium Voltage | 中壓 | 33-128 | 128 |
| 3 | HV | High Voltage | 高壓 | 129-512 | 512 |
| 4 | EV | Extreme Voltage | 超高壓 | 513-2,048 | 2,048 |
| 5 | IV | Insane Voltage | 強導壓 | 2,049-8,192 | 8,192 |
| 6 | LuV | Ludicrous Voltage | 劇差壓 | 8,193-32,768 | 32,768 |
| 7 | ZPM | Zero Point Module Voltage | 零點壓 | 32,769-131,072 | 131,072 |
| 8 | UV | Ultimate Voltage | 極限壓 | 131,073-524,288 | 524,288 |
| 9 | UHV | Highly Ultimate Voltage | 極高壓 | 524,289-2,097,152 | 2,097,152 |
| 10 | UEV | Extremely Ultimate Voltage | 超極限壓 | 2,097,153-8,388,608 | 8,388,608 |
| 11 | UIV | Insanely Ultimate Voltage | 極強導壓 | 8,388,609-33,554,432 | 33,554,432 |
| 12 | UMV | Mega Ultimate Voltage | 極劇差壓 | 33,554,433-134,217,728 | 134,217,728 |
| 13 | UXV | Extended Mega Ultimate Voltage | 極上拓壓 | 134,217,729-536,870,912 | 536,870,912 |
| 14 | MAX | Maximum Voltage | 終壓 | 536,870,912-2,147,483,640 | — |

等級序數常用於多方塊機器計算爐溫、並行數等用途。