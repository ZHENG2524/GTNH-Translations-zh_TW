---
navigation:
  title: "Tier Skipping, Overclocking, and Parallels"
  icon: OpenComputers:item:27
  parent: /index.md
---

# 升壓、超頻與並行

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 升壓、超頻與並行](https://gtnh.huijiwiki.com/wiki/升压、超频与并行)"。

多方塊機器的執行行為由以下核心概念共同決定：**[升壓](tierskipping.md)**、**[超頻](overclocking.md)**、**[並行](parallels.md)**，以及本頁討論的**額定功率**與**電壓等級**。

**[升壓](tierskipping.md)** 是多方塊機器使用低電壓能源倉執行更高配方原始功率配方的特性，通常透過安裝兩個同等級能源倉實現。

**[超頻](overclocking.md)** 指增加額定功率，使機器以更短的時間執行配方。多數情況執行 4/2 有損超頻，少數機器支援 4/4 無損超頻。

**[並行](parallels.md)** 是多方塊機器在同一時間間隔內同時處理數個相同配方的能力。

# 配方與功率

任何配方都具有**配方原始功率**，即超頻前、任何折扣前在 NEI 中展示的功率。許多多方塊機器（如<ItemLink id="gregtech:gt.blockmachines:1000" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:687" showIcon="left" />等）能透過特殊機制為配方提供功率折扣。超頻前、折扣後的功率稱為**配方實際功率**。Tooltip 中描述的"配方等級"指配方原始功率，而非配方實際功率。

# 額定功率

**額定功率**指機器執行時可能的最大消耗功率，是 **[超頻](overclocking.md)** 和 **[並行](parallels.md)** 的主要依據。它既決定能否執行配方，也決定如何執行配方。額定功率與電壓等級是機器自身的屬性，與局部電力網路中的能量包傳遞無關。

## 機器開始執行配方的必要條件

機器開始執行配方的必要條件是：**額定功率 ≥ 配方實際功率**，且**電壓等級 ≥ 配方原始功率**。

- 額定功率不足 → 主機提示"配方需要更高的功率。"
- 電壓等級不足 → 主機提示"配方需要更高電壓才能啟動。"

## 單方塊機器

單方塊機器的額定功率通常為 1A × 標準電壓。例外：熱力離心機（2A）、電弧爐（3A）。

## 多方塊機器

多方塊機器使用單個能源倉和多個能源倉時計算方法不同。普通能源倉額定功率為 2A × 標準電壓，多安能源倉或雷射倉為 (電流安培數 × 標準電壓)。

- **僅安裝單個能源倉**：一般機器額定功率 = 1A × 標準電壓（能源倉額定功率的一半）；部分支援多安/雷射倉的機器直接取能源倉額定功率
- **安裝了多個能源倉**：額定功率為各能源倉額定功率之和

只放置一個能源倉時，電壓等級往往比額定功率高一級（四倍），但額定功率不足，無法執行高電壓等級的配方。為彌補額定功率，需放置更多同等級能源倉，即 **[升壓](tierskipping.md)**。安裝兩個同等級常規能源倉使額定功率與電壓等級相等，稱為**雙倉升壓**。

# 電壓等級

**電壓等級**指機器允許執行的最高配方原始功率，僅與額定功率一同影響配方是否可被執行。電壓等級與 **[超頻](overclocking.md)** 沒有關聯。

## 單方塊機器

電壓等級與額定功率相同。

## 多方塊機器

多方塊機器的電壓等級計算分為四種行為：

| 行為 | 說明 | 典型機器 |
|------|------|----------|
| **提升一級** | 4A × 能源倉平均電壓。絕大多數機器的預設行為。 | 工業高爐等 |
| **無法提升** | 1A × 能源倉電壓 | <ItemLink id="gregtech:gt.blockmachines:810" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:32018" showIcon="left" /> |
| **降低一級** | 1/4 A × 能源倉電壓 | <ItemLink id="gregtech:gt.blockmachines:12735" showIcon="left" />的電路組裝機模式 |
| **不受限制** | Tooltip 含"只要有足夠的能量，這臺機器能執行任何等級的配方" | <ItemLink id="gregtech:gt.blockmachines:15517" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:1004" showIcon="left" /> |

