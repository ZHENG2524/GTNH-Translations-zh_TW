---
navigation:
  title: "Singleblock Machines"
  icon: gregtech:gt.blockmachines:106
  parent: /index.md
  position: 10
---

# 單方塊機器

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 單方塊機器](https://gtnh.huijiwiki.com/wiki/单方块机器)"。

單方塊機器僅由一個方塊構成。它們的用途單一，總是比同類型的 [多方塊機器](../multiblocks/multiblocks_index.md)（如果存在）速度慢或效率低。它們不能升級（高壓蒸汽機器除外），更換時必須製作新機器替換。然而，它們是遊戲初期推進的必需品，有些甚至在整個遊戲過程中都有用。在 EV~IV 階段，當大多數 [多方塊機器](../multiblocks/multiblocks_index.md) 可供使用時，玩家將逐漸轉向多方塊機器。

# 機器朝向

單方塊機器，不論蒸汽還是電力，都擁有兩個特殊面和四個平凡面。使用<ItemLink id="gregtech:gt.metatool.01:16" showIcon="left" />可調整朝向，遵循 GT 九宮格規則。

- **正面**：外觀最獨特的面，只能水平朝向。完全無法輸入或輸出任何物品、流體、蒸汽或電力。
  - 手持扳手，<kbd>Shift</kbd> + <kbd>右鍵</kbd>某一側面調整正面方向。
- **輸出面**：帶有黑底白框小口的面。
  - 蒸汽機器：排氣口，排出用盡壓力的蒸汽。
  - 電力機器：物料輸出口，用於推出產物。
  - 手持扳手，<kbd>右鍵</kbd>某一側面調整輸出面方向。
- **其餘面**：四個面地位相當，允許輸入或輸出物品、流體、蒸汽或電力。

# 蒸汽機器

單方塊蒸汽機器以蒸汽為能源進行工作，在蒸汽時代需要大量使用。蒸汽由鍋爐產生。每個普通版本都有一個對應的高壓版本，需要鋼製作。

蒸汽機器不會爆炸，能抵擋雨雪，可露天放置。

## 類別

只有六種單方塊蒸汽機器，各有普通和高壓版本：

| 功能 | 普通 | 高壓 |
|------|------|------|
| 熔爐 | <ItemLink id="gregtech:gt.blockmachines:103" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:104" showIcon="left" /> |
| 合金爐 | <ItemLink id="gregtech:gt.blockmachines:118" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:119" showIcon="left" /> |
| 壓縮機 | <ItemLink id="gregtech:gt.blockmachines:115" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:116" showIcon="left" /> |
| 研磨機 | <ItemLink id="gregtech:gt.blockmachines:106" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:107" showIcon="left" /> |
| 提取機 | <ItemLink id="gregtech:gt.blockmachines:109" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:110" showIcon="left" /> |
| 鍛造錘 | <ItemLink id="gregtech:gt.blockmachines:112" showIcon="left" /> | <ItemLink id="gregtech:gt.blockmachines:113" showIcon="left" /> |

## 圖形使用者介面

- **蒸汽量表**：左上角，展示內部蒸汽快取量。所有蒸汽機器具有 16,000 L 內部快取。
- **儲存槽**：底部兩個槽位，無特別作用。
- **靜音按鈕**：右上角。手持<ItemLink id="gregtech:gt.metatool.01:12" showIcon="left" /><kbd>右鍵</kbd>機器也可切換。

蒸汽機器沒有自動輸出功能。

## 能源

機器接受來自非正面、非排氣口的其餘四面的蒸汽，以填滿內部快取。以 4 L 蒸汽 = 1 EU 的比例（50% 效率）執行 LV 等級配方。青銅機器的基礎耗時為 LV 配方的兩倍。

| 機器類型 | 蒸汽需求（L/t） | 耗時 |
|----------|-----------|------|
| 蒸汽機器 | 2 倍       | 2 倍 |
| 高壓蒸汽機器 | 4 倍       | 1 倍 |

高壓版本以二倍速消耗蒸汽，配方執行時間減半，相當於執行了一次 2/2 無損 [超頻](../tierskipping_overcloking_parallels/overclocking.md)。

可使用<ItemLink id="gregtech:gt.metatool.01:14" showIcon="left" /><kbd>右鍵</kbd>機器暫停/恢復執行。

## 物流與排氣口

蒸汽機器除正面和排氣口外的其餘四面均允許輸入或輸出。蒸汽機器無法推出物品，需用漏斗等物流系統提取。

排氣口是蒸汽機器的輸出面。每工作完一次後，需要透過排氣口排放廢氣。如果排氣口被堵塞，機器將無法完成配方。玩家靠近排氣口會在配方完成時受到 3.5 心傷害。

## 故障

- 排氣口被堵塞 → 出現故障圖示，廢氣排出前不繼續執行。
- 蒸汽快取用盡 → 出現故障圖示。片刻後若蒸汽快取被填充，將重試執行。若蒸汽本就供應不足，機器可能反覆發生故障，清空加工進度並浪費蒸汽。

# 電力機器

> [!WARNING]
> 單方塊電力機器可能爆炸。務必留意[爆炸](#爆炸)章節。

單方塊電力機器是在 LV 階段開始時必須製作的機器。用途具體，電壓等級固定，需要更換時必須完全替換。

## 圖形使用者介面

電力機器的介面較蒸汽機器複雜：

- **物品輸入/輸出槽**：進度條左右的淺色槽位。
- **流體輸入/輸出槽**：深色槽位，在物品槽下方。可直接手持容器互動：<kbd>左鍵</kbd>流體槽填充/傾倒全部流體，<kbd>右鍵</kbd>只處理一個容器。
- **電力槽**：可放置同電壓工具或電池。快取充足時充電，不足時從電池取電。也可當作普通儲存槽。
- **資料槽**：僅出現在掃描器、印表機、複製機等特殊機器中。
- **虛擬電路板槽**：右下角。滾動<kbd>滾輪</kbd>或點選增減電路編號；<kbd>Shift</kbd> + <kbd>左鍵</kbd>開啟選擇 GUI；<kbd>Shift</kbd> + <kbd>右鍵</kbd>清除。
- **自動輸出開關**：左下角兩個按鈕，按下後可推出物品或流體。蒸汽機器不具備此功能。
- **靜音按鈕**：右上角。手持<ItemLink id="gregtech:gt.metatool.01:12" showIcon="left" /><kbd>右鍵</kbd>機器也可切換。

## 能源

電力機器使用電力（EU）工作。內部具有微量電力快取，大小為 64 × 機器電壓 EU（1A 在對應標準電壓下工作 3.2 秒的耗能）。例如 LV 機器快取 2,048 EU，HV 機器快取 32,768 EU。

機器會持續向局部電力網路請求能量包以填滿快取。最大輸入電流：

$$最大輸入電流 = \left\lfloor\frac{\text{配方額定功率} \times 2}{\text{機器工作電壓}}\right\rfloor + 1 \text{ A}$$

- 大多數單方塊機器：最大 2A。
- 熱力離心機：最大 4A。
- 電弧爐：最大 6A。

可使用<ItemLink id="gregtech:gt.metatool.01:14" showIcon="left" /><kbd>右鍵</kbd>機器暫停/恢復執行。

## 超頻

單方塊電力機器執行 4/2 有損超頻：每次超頻功率翻四倍，加工時間減半，總能耗翻兩倍。單方塊質量發生器是唯一的例外，執行 2/2 無損超頻。

參見 **[超頻](../tierskipping_overcloking_parallels/overclocking.md)** 瞭解完整超頻機制。

## 物流

除正面外的其餘五面均允許輸出。除正面和輸出面外的其餘四面均允許輸入。

- **自動輸出**：GUI 中按下自動輸出開關，輸出面可推出物品或流體。
- **允許輸出面輸入**：手持<ItemLink id="gregtech:gt.metatool.01:22" showIcon="left" /><kbd>右鍵</kbd>正面或輸出面切換。
- **輸入過濾**：手持螺絲刀 <kbd>Shift</kbd> + <kbd>右鍵</kbd>正面或輸出面開啟。開啟後根據配方池過濾輸入物品。
- **輸入堆疊**：手持<ItemLink id="Forestry:solderingIron" showIcon="left" /> <kbd>Shift</kbd> + <kbd>右鍵</kbd>正面開啟，允許多種物品佔用同一槽位。

## 故障

電力快取用盡時出現故障，配方進度清空但原料資訊保留。片刻後若快取被填充，將重試執行。若電力本就供應不足，機器可能反覆故障，清空進度並浪費電力。

## 爆炸

單方塊電力機器在以下情況會爆炸：

- **超壓供電**：接收高於自身電壓的能量包後立刻爆炸。例如將 MV 電壓的能量包供給 LV 機器。
- **著火**：儲有 EU（>20% 容量）時每 tick 1/1000 機率檢查，若某面著火則爆炸。
- **雨雪**：儲有 EU 時每 tick 1/1000 機率觸發。下雨時有 1/10 機率直接爆炸、9/10 機率起火；雷暴時有 1/3 機率直接爆炸。
- 爆炸會以 IV 電壓向所有連結的線纜或相鄰機器釋放全部儲存的 EU，可能導致連鎖爆炸或電線過載著火。
- [多方塊機器](../multiblocks/multiblocks_index.md) 的可帶電倉室同樣會因上述原因起火或爆炸。