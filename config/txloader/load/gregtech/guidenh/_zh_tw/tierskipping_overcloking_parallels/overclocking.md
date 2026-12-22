---
navigation:
  title: "超頻"
  icon: gregtech:gt.blockmachines:15410
  parent: T_O_P_index.md
  position: -2
---

# 超頻

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 超頻](https://gtnh.huijiwiki.com/wiki/升压、超频与并行#超频)"。

**超頻**(Overclocking)指增加 [額定功率](T_O_P_index.md#額定功率)，使機器以更短的時間執行配方。機器的額定功率每超過 (實際並行數 × 配方實際功率) 一定倍率（通常是四倍），機器就發生一次超頻，使配方時間縮短。與 **[升壓](tierskipping.md)** 不同，超頻可以多次發生。

超頻與 [電壓等級](T_O_P_index.md#電壓等級) 沒有關聯。使用更高電壓等級的能源倉可提升單能源倉額定功率，發生更多次超頻；堆疊多個能源倉也可達到類似效果——安裝兩個同等級能源倉的常見做法稱為**雙倉超頻**。

超頻前，多方塊機器會先計算並嘗試 **[並行](parallels.md)**。超頻和批處理是兩個互不相干的功能。

# 超頻的種類

## 有損超頻（4/2）

預設行為。超頻一次，功率提升四倍，時間縮減為一半。總能耗翻倍，稱為**有損超頻**(Imperfect Overclocking)。絕大多數機器使用此模式。

## 無損超頻（4/4）

額定功率提升四倍，時間縮減為四分之一，總能耗不變，稱為**無損超頻**(Perfect Overclocking)。如<ItemLink id="gregtech:gt.blockmachines:1169" showIcon="left" />。

## 無損超頻 (2/2)

額定功率提升四倍時，使用的功率僅提升兩倍，時間縮減為一半。如單方塊質量發生器。

## 特殊超頻
仍然有許多機器不能簡單地歸類到上述三類中。如：
- <ItemLink id="gregtech:gt.blockmachines:13532" showIcon="left" />：先有損超頻至能源倉等級，再按電流執行雷射超頻，第 $$n$$ 次提升 $$(4+0.3n)$$ 倍功率
- <ItemLink id="gregtech:gt.blockmachines:15410" showIcon="left" />：一次超頻使輸入能量提升四倍，時間縮短為一半，折算近似 8/2 超頻

## 無法超頻

<ItemLink id="gregtech:gt.blockmachines:15331" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:9402" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:1006" showIcon="left" />等擁有特殊用途的機器不允許超頻。

# 低功率配方的超頻

任何配方實際功率低於 32 EU/t 的配方，在超頻計算時強制按 32 EU/t 處理。這意味著 ULV（1~8 EU/t）配方被視為 LV 功率。ULV 級功率不被視為一個標準電壓級，不參與超頻和平行計算。

# 配方加工時間的計算

配方耗時以遊戲刻（Tick，0.05 秒）為單位。超頻計算以浮點數進行，最終耗時向下取整至整數 tick。若向下取整後耗時為零，強制設為 1 tick，此時部分多方塊機器會觸發**1tOC**（[到達 1 tick 後的超頻](parallels.md#到達-1tick-後的超頻1toc)）。

取整方向總是有利於玩家，某些情況下超頻可使能量利用效率超過 100%。

例——有損超頻：$$10 \text{ tick} \to 5\text{ tick} \to 2\text{ tick} \to 1 \text{ tick} \to 1\text{ tick}$$

例——無損超頻：$$40 \text{ tick} \to 10\text{ tick} \to 2\text{ tick} \to 1\text{ tick} \to 1\text{ tick}$$