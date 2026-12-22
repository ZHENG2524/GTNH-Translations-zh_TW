---
navigation:
  title: "並行"
  icon: gregtech:gt.blockmachines:31041
  parent: T_O_P_index.md
  position: -3
---

# 並行

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 並行](https://gtnh.huijiwiki.com/wiki/升压、超频与并行#并行)"。

**並行**(Parallels)是多方塊機器在同一時間間隔內同時處理數個相同配方的能力。單方塊機器不具備此能力。

機器以並行執行時：消耗功率變為 (實際並行數 × 配方實際功率)，所有物料消耗與產出乘以實際並行數，時間保持不變。

並行後，多方塊機器才會計算並嘗試 **[超頻](overclocking.md)**（如果 [額定功率](T_O_P_index.md#額定功率) 仍然足夠）。並行和批處理是兩個互不相干的功能。

# 最大並行數

多方塊機器擁有並行調節視窗，最大並行可手動調低。

- 未特別說明的機器預設並行為 1（如<ItemLink id="gregtech:gt.blockmachines:1000" showIcon="left" />）
- <ItemLink id="gregtech:gt.blockmachines:15517" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15518" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15516" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15515" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15569" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:31150" showIcon="left" />的最大並行數為固定值 256
- 大部分機器按電壓或結構方塊等級計算。Tooltip 中"每個電壓等級提供 $$x$$ 並行"按所有能源倉的電壓輸入之和計算，最高 15（MAX+）

僅<ItemLink id="gregtech:gt.blockmachines:1003" showIcon="left" />和<ItemLink id="gregtech:gt.blockmachines:1132" showIcon="left" />擁有跨配方並行，同次並行可包含多個來源的配方。

限制實際並行數的瓶頸通常是機器最大並行。

# 到達 1tick 後的超頻（1tOC）

當機器超頻後實際耗時小於 1 tick 時，執行配方耗時固定為 1 tick，而超頻轉為為機器提供額外的並行倍數。這稱為**1tOC**（到達 1 tick 後的超頻）。

$$\text{1tOC 補償倍率} = \left\lceil\frac{1 \text{ tick}}{\text{實際耗時（浮點數）}}\right\rceil$$

補償因子使多方塊機器的最大並行數提高相應倍率，取整方向向上，有利於玩家。

禁用 1tOC 的機器：
- 所有單方塊機器
- <ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15410" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:5001" showIcon="left" />

# 並行與無損超頻的等效性

**[並行](parallels.md)** 可以視為等效的無損超頻。具有 $$n$$ 最大並行的機器，等價於擁有 $$\log_4{n}$$ 次將有損超頻轉變為無損超頻的機會，使機器執行速度變為 $$\sqrt{n}$$ 倍。