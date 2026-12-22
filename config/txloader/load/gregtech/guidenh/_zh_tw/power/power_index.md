---
navigation:
  title: "電力"
  icon: gregtech:gt.metaitem.01:32518
  parent: /index.md
  position: 8
---

# 電力

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 電力](https://gtnh.huijiwiki.com/wiki/电力)"。

GT 電力系統的能量單位是 EU（Energy Unit）。GT 電力系統以 [局部電力網路](enet.md) (GT-Enet) 為核心，圍繞電能的產生、運輸、儲存、消耗和轉換展開。

- 關於發電手段，參見發電線路簡介。
- 關於電力網路的架構與搭建建議，參見電力的儲存與運輸。
- 關於機器的升壓、超頻與並行，參見 **[升壓、超頻與並行](../tierskipping_overcloking_parallels/T_O_P_index.md)**。

# 電壓與電流

EU 能量以能量包為載體傳輸。能量包的個數總是整數。

## 電壓

電壓描述每個能量包攜帶的 EU 量，單位伏特 (V)。$$1\text{ V} = 1\text{ EU}/\text{個能量包}$$。

電壓是描述單個能量包大小、決定發電機和機器階段的量（見 [電壓階段](voltage_tiers.md)）。

## 電流

電流描述單位時間內傳遞能量包的數量，單位安培 (A)。$$1\text{ A} = 1\text{ 個能量包}/\text{tick}$$。

某一遊戲刻內傳遞的能量包個數是整數，因此瞬時電流的值也一定是整數。平均電流值由瞬時電流平均得來，常為小數。

## 功率

功率是電壓與電流之積，即 $$P = UI$$。它描述了單位時間內產生、傳輸或消耗的能量，單位 EU/t。$$1\text{ EU/t} = 1\text{ V} \times 1\text{ A}$$。

電能為功率與時間（tick）之積，單位 EU。

GT 電力系統與現實的電學基本相當——在將 [線損](cable_loss.md) 和 [輸電內阻](output_loss.md) 納入考量後，能量守恆定律成立。