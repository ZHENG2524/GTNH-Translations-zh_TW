---
navigation:
  title: "多方塊機器"
  icon: structurelib:item.structurelib.constructableTrigger
  parent: /index.md
  position: 9
categories:
  - Machines
---

# 多方塊機器

> [!NOTE]
> 延伸閱讀: "[GTNH中文維基 - 多方塊機器](https://gtnh.huijiwiki.com/wiki/多方块机器)"。

**多方塊機器**是由複數個方塊構成的機器。其規模從小型的<ItemLink id="gregtech:gt.blockmachines:1169" showIcon="left" />到極巨型的<ItemLink id="gregtech:gt.blockmachines:15411" showIcon="left" />不等。GT多方塊機器總是具有一個**主機方塊**，通常有特定的用途，並且總是比對應的 [單方塊機器](../singleblock/singleblock_index.md)（如果存在）執行更快或配方更高效。相比只能 [超頻](../tierskipping_overcloking_parallels/overclocking.md) 的 [單方塊機器](../singleblock/singleblock_index.md)，多方塊機器還能夠進行 **[升壓](../tierskipping_overcloking_parallels/tierskipping.md)** 和 **[並行](../tierskipping_overcloking_parallels/parallels.md)**。

儘管大多數多方塊機器都有獨特的外殼和結構，但物品、流體和電力的輸入輸出方式幾乎是通用的——使用**功能性倉室**。使用<ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" />可以快速搭建多方塊機器。

# 類別

## 蒸汽機器

多方塊蒸汽機器有八種:
<ItemLink id="gregtech:gt.blockmachines:31087" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31041" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31078" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31080" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31082" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31083" showIcon="left" />、
<ItemLink id="gregtech:gt.blockmachines:31084" showIcon="left" />和
<ItemLink id="gregtech:gt.blockmachines:31086" showIcon="left" />。
它們能執行單方塊蒸汽機器無法執行的離心機、攪拌機和洗礦廠配方。

- 使用**蒸汽倉**接受蒸汽，每個蒸汽倉提供 64,000 L 快取。
- 不需要維護。
- 執行蒸汽配方時固定 125% 執行速度、62.5% 蒸汽消耗。
- 最大並行數固定為 8。

- [蒸汽壁爐](./steam_hearth.md)：批次燒製物品，支援高爐和煙燻模式，可升級為高壓結構。
- [大型蒸汽合金爐](./steam_fuser.md)：批次製作合金和處理模具成型配方，支援 8 並行及高壓結構升級。
- [大型蒸汽鍛造錘](./steam_presser.md)：批次制板、合成長桿和處理礦石，支援 8 並行及高壓結構升級。
- [大型蒸汽攪拌機](./steam_blender.md)：批次混合粉末和流體，支援無單元配方、8 並行及高壓結構升級。
- [大型蒸汽離心機](./steam_seperator.md)：批次提純礦粉和處理黏性樹脂，支援 8 並行、流體輸出及高壓結構升級。
- [大型蒸汽研磨機](./steam_grinder.md)：批次研磨礦石和材料，支援 8 並行及高壓結構升級，只產出配方的第一個物品。
- [大型蒸汽壓縮機](./steam_squasher.md)：批次壓塊和生產空氣單元，支援 8 並行及高壓結構升級。
- [大型蒸汽洗礦廠](./steam_purifier.md)：批次洗礦，支援普通與簡易兩種模式、8 並行及高壓結構升級。

## 電力機器

多方塊電力機器種類繁多，使用**能源倉**接受電力。它們需要維護，但透過更換更高等級能源倉就能升級。

- [工業高爐](./electric_blast_furnace.md)：利用線圈爐溫處理鋁和高溫材料，是早期雙倉升壓的入門機器。
- [真空冷凍機](./vacuum_freezer.md)：冷卻熱錠、處理部分流體及冷卻單元。
- [蒸餾塔](./distillation_tower.md)：同時分離流體中的全部餾分，並按塔層分別輸出。
- [超淨間](./cleanroom.md)：為內部機器提供超淨環境，用於部分電路等配方；加工前需達到 100% 潔淨度。

# 結構

## 主機方塊

GT多方塊機器總是具有一個主機方塊，主機正面的朝向決定整個結構的朝向。

- <ItemLink id="gregtech:gt.metatool.01:16" showIcon="left" /><kbd>右鍵</kbd>正面 → 旋轉結構。
- <ItemLink id="gregtech:gt.metatool.01:16" showIcon="left" /><kbd>右鍵</kbd>其他面（遵循GT九宮格）→ 改變主機朝向。
- <ItemLink id="gregtech:gt.metatool.01:16" showIcon="left" /> <kbd>Shift</kbd> + <kbd>右鍵</kbd> → 鏡像翻轉結構。

部分主機正面可朝上或朝下，少數機器（如<ItemLink id="gregtech:gt.blockmachines:1126" showIcon="left" />）只能水平朝向。

## 預覽並搭建

使用<ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" />：

- <kbd>右鍵</kbd>主機 → 預覽全息投影。
- <kbd>Shift</kbd> + 長按<kbd>右鍵</kbd>主機 → 自動放置背包中方塊搭建。
- 對著空氣<kbd>右鍵</kbd> → 配置通道。

## 倉室

大多數多方塊機器透過通用的功能倉室進行I/O。倉室有等級之分（ULV ~ UHV+），每個等級提供不同的容量或吞吐量。

| 倉室類型 | 用途 |
|----------|------|
| 輸入匯流排 / 輸出匯流排 | 物品 |
| 輸入倉 / 輸出倉 | 流體 |
| 能源倉 / 動力倉 | 電力 |
| 蒸汽倉 | 蒸汽（蒸汽機器專用） |
| 維護倉 | 修復維護問題 |
| 消聲倉 | 排放汙染 |

只要結構方塊數量達標，倉室可以放置任意個（維護倉通常只允許一個）。廉價倉室可替代昂貴的結構方塊。

## 共用

GT多方塊機器一般允許**共用**——讓兩臺機器共享同一面牆上的結構方塊和倉室。

- **維護倉**、**輸入匯流排**、**輸入倉**、**消聲倉**可以共用。
- 共用**輸出倉/匯流排**時注意溢位銷毀。
- 共用**能源倉**時注意供電是否充足：通常一個能源倉最多被兩臺機器共用；雙倉升壓的能源倉不能被共用。

## 結構檢測

多方塊機器並不持續檢測結構完整性：

- 主機初次放置 → 100 tick 後檢測。
- 周圍方塊更新 → 50 tick 倒計時（每次更新重置）。
- 按下GUI中"更新結構檢查"按鈕 → 1 tick 後立即檢測。

在間隔時間內破壞並補全結構可實現**熱更新**。使用物質操縱者（MK I以上）可在 1 tick 內完成熱更新。

# 圖形使用者介面

<kbd>右鍵</kbd>主機方塊開啟GUI。絕大多數機器使用GT風格的GUI，ZPM階段後的部分高階機器使用TecTech風格的GUI。

## GT風格GUI

右側欄位提供基本配置開關：

| 按鈕 | 功能 |
|------|------|
| 電源面板 | 開啟並行配置和電力故障事件提示 |
| 更新結構檢查 | 強制進行結構檢查 |
| 電源開關 | 開機/關機（關閉後等待當前配方執行完畢） |

中部左側提供至少四個配置開關（並非所有機器都可自由選擇）：

- **溢位銷毀**：不銷毀 / 僅物品 / 僅流體 / 兩者都銷毀。
- **輸入隔離**：防止不同輸入匯流排的物品在同一配方中使用。
- **批處理模式**：將多個相同配方合併執行，減少配方檢查次數降低TPS。
- **鎖定配方**：阻止機器執行其他配方。

工具快捷操作（<kbd>右鍵</kbd>主機，消耗耐久）：

- <ItemLink id="gregtech:gt.metatool.01:16" showIcon="left" /> → 旋轉結構。
- <ItemLink id="gregtech:gt.metatool.01:22" showIcon="left" /> → 切換輸入隔離 / 切換模式。
- <ItemLink id="gregtech:gt.metatool.01:26" showIcon="left" /> → 切換批處理模式。
- <ItemLink id="gregtech:gt.metatool.01:14" showIcon="left" /> → 開關機。
- <ItemLink id="gregtech:gt.metatool.01:12" showIcon="left" /> → 靜音。

## TecTech風格GUI

僅存在於ZPM階段及之後的少數機器（如<ItemLink id="gregtech:gt.blockmachines:15300" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:15311" showIcon="left" />、<ItemLink id="gregtech:gt.blockmachines:14003" showIcon="left" />）。

核心特徵是指標燈系統：
- 閃爍藍色：參數太低。
- 綠色：正常。
- 閃爍橙色：參數太高。
- 通常關鍵參數的指標燈可以左鍵點選設定

TecTech機器**總是溢位銷毀**，安全銷毀按鈕沒有實際作用。參數儲存卡可以將一臺TecTech機器的配置複製到另一臺。

# 維護

## 維護問題

僅結構中需要<ItemLink id="gregtech:gt.blockmachines:90" showIcon="left" />的多方塊結構才需維護。放置主機時預設出現全部六種維護問題，必須修復後才能投入使用。

| 故障 | 對應工具 |
|------|----------|
| "管道鬆了。" | 扳手 |
| "有些螺絲沒有到位。" | 螺絲刀 |
| "有什麼東西卡住了。" | 軟錘 |
| "板子凹凸不平。" | 鍛造錘 |
| "有個零件不應該在這裡。" | 撬棍 |
| "電路短路了。" | 電烙鐵（消耗 10k EU + 1 焊料） |

**產生機制**：每持續執行 1000 tick，有 1/6000 機率產生 1 個隨機維護問題。平均約 83.3 小時出現一次。

**負面影響**：每個維護問題使能耗增加 10%；全六種問題則直接停機。部分機器有特殊的維護懲罰（如<ItemLink id="gregtech:gt.blockmachines:32013" showIcon="left" />出現維護問題則直接將動能歸零）。

## 修復手段

| 階段 | 方式 |
|------|------|
| LV | 工具盒<kbd>右鍵</kbd>維護倉（需裝齊所有工具+焊料） |
| MV | 布萊恩科技航空專用強化膠帶FAL84型修復 |
| HV | 法杖核心：維護（消耗vis） |
| IV | 無人機下行模組配合無人機控制中心批次管理 |
| LuV | 自動維護倉（需消耗材料） |
| UV | Debug維護倉（免費自動維護） |

可預先對維護倉完成一次維護，機器讀取後會清除維護倉內的維護狀態，再額外維護一次使維護倉快取狀態。之後若出現維護問題，維護倉會自動消耗一次快取的維護狀態。

# 檢測配方

多方塊機器開機時遍歷所有倉室檢查配方。**輸入組**是檢測配方的核心概念——不在同一輸入組的物料不會共同作為配方原料。

## 輸入隔離

開啟輸入隔離後，每個輸入匯流排連同所有輸入倉和控制器的物品槽共同構成一個獨立的輸入組。這能有效防止不同匯流排上的原料意外混合執行非預期配方。

## 配方優先順序

跨輸入組配方之間具有可控制的優先順序順序。
1. **樣板輸入倉室**（<ItemLink id="gregtech:gt.blockmachines:2715" showIcon="left" /> 和 <ItemLink id="gregtech:gt.blockmachines:2714" showIcon="left" />）優先於普通倉室
2. 被**染色**的普通輸入倉室。按照<ItemLink id="gregtech:gt.metaitem.01:32468" showIcon="left" />圖形使用者介面中的順序，優先順序從黑色到白色依次降低。
3. 輸入匯流排優先於輸入倉；
4. 物理位置：從前往後、從上往下、從左往右。

> [!TIP]
> 給倉室上色是實現配方執行順序調整的一個方法。

# 執行配方

## 升壓

參見 **[升壓](../tierskipping_overcloking_parallels/tierskipping.md)**。

使用兩個同等級能源倉共輸入 4A 電流，即可使機器獲得與電壓等級匹配的額定功率，處理高一等級的配方，稱為**雙倉升壓**。你會在使用<ItemLink id="gregtech:gt.blockmachines:1000" showIcon="left" />時第一次嘗試它。

IV階段開始出現部分無法升壓的機器（如<ItemLink id="gregtech:gt.blockmachines:810" showIcon="left" />）。

## 並行

參見 **[並行](../tierskipping_overcloking_parallels/parallels.md)**。

並行是機器在同一時間間隔內同時處理數個相同配方的能力。[單方塊機器](../singleblock/singleblock_index.md)不具備此能力。

一般而言，每擁有 $$4^n$$ 的最大並行數，就能在一定程度上等價於 $$n$$ 次無損超頻。並行只對同一配方生效。

## 超頻

參見 **[超頻](../tierskipping_overcloking_parallels/overclocking.md)**。

多方塊機器除了 4/2 有損超頻外，少部分機器還支援 4/4 無損超頻，部分機器擁有特殊超頻方式。它還支援到達 1 tick 後的超頻（1tOC）。

計算順序：先並行 → 再超頻（先無損後有損）。

## 批處理

批處理將多個相同配方合併為一個大配方執行，**不提供時間折扣也不增加並行**。唯一目的是降低配方檢查頻率以減少 TPS 壓力。

開啟批處理後機器會試圖將耗時延至 128 tick。對單位時間產出無影響。蒸汽機器無法開啟批處理。

# 故障

與 [單方塊機器](../singleblock/singleblock_index.md) 不同，多方塊機器故障會**完全中止配方且不返還原料**。

| 故障 | 處理方法 |
|------|----------|
| "結構不完整。" | 檢查缺失的結構方塊 |
| "缺少消聲倉/維護倉等。" | 補充相應倉室 |
| "由於機器損壞關機。" | 修復全部維護問題 |
| "配方需要更高的功率。" | 檢查能源倉數量和安培數 |
| "配方需要更高電壓才能啟動。" | 檢查電壓等級是否足夠 |
| "物品/流體輸出空間不足。" | 補充輸出匯流排/輸出倉 |
| "由於缺少能量關機。" | 檢查供電 |

故障時可透過 `/powerfails clear` 清除維度中的跳電提示圖示，或 `/sp invite <玩家ID>` 共享跳電資訊。

# 爆炸

與 [單方塊機器#爆炸](../singleblock/singleblock_index.md#爆炸) 類似，多方塊機器的**帶電倉室**遇雨雪會爆炸。主機方塊、結構方塊和不快取電力的倉室遇雨雪不會爆炸。為能源倉超壓供電也會爆炸。