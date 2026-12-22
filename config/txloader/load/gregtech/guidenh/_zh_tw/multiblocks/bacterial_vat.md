---
item_ids:
  - gregtech:gt.blockmachines:12712
quest_ids:
  - AAAAAAAAAAAAAAAAAAAKAQ==
navigation:
  title: 細菌培養缸
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:12712
  position: -3001
---
# 細菌培養缸

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:12712" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:12712" showIcon="left" />（BV）是 HV 等級的多方塊機器，用於大規模發酵流體。

培養缸中的細菌會將有機化合物分解並轉化成新物質，例如，通用酵母菌可將葡萄汁轉化為葡萄酒。細菌種類及相應配方由放入機器控制器方塊內、帶有菌種的培養皿決定。

發酵過程與環境承載能力密切相關，因此為達到最大生長效率和產量，輸出倉的容量應儘量保持在 50% 左右。

雖然 UV 階段推進必定需要 BV，但之後玩家可以在[<ItemLink id="gregtech:gt.blockmachines:31151" showIcon="left" />](./quantum_force_transformer.md)中合成所有必要流體。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | HV |
| 結構尺寸（長×寬×高） | 5x5x4 |
| 電力 | 普通 |
| 超頻 | 有損 |
| 維護 | 需要維護 |
| 汙染 | 不產生汙染 |

## 合成與建造

### 合成
<RecipesFor id="gregtech:gt.blockmachines:12712" />

<RecipesFor id="gregtech:gt.blockcasings4:1" />

<ItemLink id="gregtech:gt.blockmachines:12713" showIcon="left" />可省略，僅輻射相關配方需要它。

<RecipesFor id="gregtech:gt.blockmachines:12713" />

### 結構

BV 有一個任意等級部件。玻璃決定**配方最高等級，但不限制能源倉最高等級**。

BV 可以旋轉或翻轉。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉進行超頻。

只允許安裝一個輸出倉和一個放射倉。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構，並透過子通道「glass」指定玻璃等級。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:12712" showIcon="left" /> | 1 個，正面底部中央 |
| <ItemLink id="gregtech:gt.blockcasings4:1" showIcon="left" /> | 19-45 個，填滿第 1 層和第 4 層 |
| <ItemImage id="bartworks:BW_TieredGlass" /><Color id="blue">任意等級</Color>玻璃 | 32 個，第 2、3 層，中間留空 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通能源倉</Tooltip> | 1 個以上，可替換任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，可替換任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 0 個以上，可替換任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 1 個以上，可替換任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 0 個以上，可替換任意機械方塊 |
| <ItemImage id="gregtech:gt.blockmachines:61" noTooltip />輸出倉 | 1 個，可替換任意機械方塊 |
| <ItemLink id="gregtech:gt.blockmachines:12713" showIcon="left" /> | 0-1 個，可替換任意機械方塊 |

### 共用牆壁

BV 的每一側都可以與其他機器共用牆壁，以節省玻璃、機械方塊和匯流排/倉。輸出倉和放射性倉也可以共用，有助於簡化自動化並節省放射性材料。四臺機器共用牆壁時，一個倉可放在頂部，另一個放在底部。

沒有配方耗電超過 1A，因此兩臺機器可以共用一個能源倉。

## 用途
BV 配方有 4 項執行要求：玻璃等級、電壓、培養菌種和放射性。

可以在 NEI 中檢視這些要求。例如，下方的配方需要：
- EV 或更高等級的玻璃
- HV 或更高電壓
- 至少 83 西弗
- 需要 <ItemImage id="bartworks:BioLabParts" nbt='tag:{Name:"Binni Bacteria"}' label="right" />

<RecipeFor id="NotEnoughItems:neiFluidDisplay:94" />

請注意，這是 HV 配方，但執行時至少需要 EV 等級玻璃。

### 培養菌種
所有 BV 配方都需要在控制器方塊內放入含有培養菌種的特定培養皿。培養皿可從<ItemImage id="gregtech:gt.blockmachines:12699" noTooltip />[生物實驗室](/singleblock/bio_lab.md)獲得；該 HV 及以上等級的單方塊機器可處理所有生物技術相關配方。

有關如何製作含培養菌種培養皿的更多資訊，請檢視<ItemImage id="gregtech:gt.blockmachines:12699" noTooltip />[生物實驗室](/singleblock/bio_lab.md)指南。

### 放射倉
少數奇異和外星細菌需要輻射才能存活，可透過裝有放射材料棒或長棒的放射性倉提供輻射。

<ItemLink id="gregtech:gt.blockmachines:12713" showIcon="left" />與輸入匯流排類似，但無論配方是否執行都會持續消耗物品。幸運的是，可隨時使用機器控制覆蓋板禁用放射倉。

放射倉內的材料決定輻射強度（西弗，sv），但內建輻射閘門可以按設定值削減輻射。降低西弗值沒有其他好處，除非配方要求精確數值，因為高西弗值材料通常壽命更短。

點選放射倉 GUI 左上方的螺絲刀按鈕<FloatingImage src="gregtech:textures/gui/overlay_button/screwdriver.png" wrap="inline" x={0} y={0} w={16} h={16} scaleX={4.0} scaleY={4.0} />即可控制輻射閘門。

不同材料的壽命也各不相同，但大多數都很短。下表列出部分放射性材料的強度、壽命和質量。

<Column width="380">
  | 材料 | 強度 | 壽命 | 質量 |
  |----------|----------|-----------|------|
  | <ItemLink id="gregtech:gt.metaitem.01:23090" showIcon="left" /> | 83 sv | 198.80 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22090" showIcon="left" /> | ^^ | 397.60 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23096" showIcon="left" /> | 90 sv | 98.75 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22096" showIcon="left" /> | ^^ | 197.50 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23097" showIcon="left" /> | 92 sv | 80.850 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23098" showIcon="left" /> | ^^ | ^^ | ^^ |
  | <ItemLink id="gregtech:gt.metaitem.02:22097" showIcon="left" /> | ^^ | 161.70 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22098" showIcon="left" /> | ^^ | ^^ | ^^ |
  | <ItemLink id="gregtech:gt.metaitem.01:23100" showIcon="left" /> | 94 sv | 66.20 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23101" showIcon="left" /> | ^^ | ^^ | ^^ |
  | <ItemLink id="gregtech:gt.metaitem.02:22100" showIcon="left" /> | ^^ | 132.40 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22101" showIcon="left" /> | ^^ | ^^ | ^^ |
  | <ItemLink id="gregtech:gt.metaitem.01:23103" showIcon="left" /> | 95 sv | 59.90 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22103" showIcon="left" /> | ^^ | 119.80 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23324" showIcon="left" /> | 130 sv | 14.40 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22324" showIcon="left" /> | ^^ | 28.80 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23326" showIcon="left" /> | 140 sv | 10.65 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22326" showIcon="left" /> | ^^ | 21.70 s | 2 kg |
  | <ItemLink id="gregtech:gt.metaitem.01:23327" showIcon="left" /> | 150 sv | 7.85 s | 1 kg |
  | <ItemLink id="gregtech:gt.metaitem.02:22327" showIcon="left" /> | ^^ | 15.70 s | 2 kg |
  {: widths="200, 60, 60, 60"}
</Column>

點選倉 GUI 中的聲音按鈕，或手持鍛造錘右擊放射倉，即可啟用聲音消音。

### 產出速率

BV 是一個封閉系統，細菌生長的環境承載能力（K）有限。所有封閉系統都遵循 S 型種群曲線：初始種群較小時增長緩慢，種群增加後增長加快，隨後環境資源有限成為限制因素，增長再次放緩。**封閉系統在 K/2 時增長最快**。

BV 輸出倉的大小等同於細菌培養物的環境承載能力（K）。輸出倉為空或接近滿倉時，細菌幾乎不會生長。理想情況下，輸出倉容量應儘量保持在 50% 左右，以實現最大生長效率和產量。更具體地說，輸入和輸出流體數量最多可根據輸出倉與 K/2（即半滿）的接近程度乘以 x1,001。固體原料和培養菌種不受影響。乘數（m）按以下公式計算，其中 Fill% 為當前流體液位佔最大容量的比例。

<Latex formula="m=\lceil -4,000\times(\text{Fill}\% - 0.5)^2\rceil + 1,001" />

該公式為二次函式，用於體現 S 型種群曲線的導數。不過，向上取整會在 K/2 周圍增加一小段緩衝區，使接近最大乘數的數值也能取整至最大值，因此輸出倉不必恰好達到 50% 容量即可獲得 x1,001 增益。較大的輸出倉緩衝區更大，但初始時也需要更多流體才能達到 K/2。建議從很小的輸出倉開始，隨著獲得更多輸出流體，再逐漸升級到更大的容量。下表列出各種輸出倉以及獲得最大 x1,001 乘數（m）的閾值。圖表直觀展示了填充百分比與乘數的大致關係。

<Row>
  <Column width="310">
| 倉 | 最低 | K/2 | 最高 | 範圍 |
| --- | --- | --- | --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:60" showIcon="left" scale="0.8"> ULV</ItemLink> | 3,874 L | 4,000 L | 4,126 L | 252 L |
| <ItemLink id="gregtech:gt.blockmachines:61" showIcon="left" scale="0.8"> LV</ItemLink> | 7,748 L | 8,000 L | 8,252 L | 504 L |
| <ItemLink id="gregtech:gt.blockmachines:62" showIcon="left" scale="0.8"> MV</ItemLink> | 15,495 L | 16,000 L | 16,505 L | 1,010 L |
| <ItemLink id="gregtech:gt.blockmachines:63" showIcon="left" scale="0.8"> HV</ItemLink> | 30,989 L | 32,000 L | 33,011 L | 2,022 L |
| <ItemLink id="gregtech:gt.blockmachines:64" showIcon="left" scale="0.8"> EV</ItemLink> | 61,977 L | 64,000 L | 66,023 L | 4,046 L |
| <ItemLink id="gregtech:gt.blockmachines:65" showIcon="left" scale="0.8"> IV</ItemLink> | 123,953 L | 128,000 L | 132,047 L | 8,094 L |
| <ItemLink id="gregtech:gt.blockmachines:66" showIcon="left" scale="0.8"> LuV</ItemLink> | 247,905 L | 256,000 L | 264,095 L | 16,190 L |
| <ItemLink id="gregtech:gt.blockmachines:67" showIcon="left" scale="0.8"> ZPM</ItemLink> | 495,810 L | 512,000 L | 528,190 L | 32,380 L |
| <ItemLink id="gregtech:gt.blockmachines:68" showIcon="left" scale="0.8"> UV</ItemLink> | 991,619 L | 1,024,000 L | 1,056,381 L | 64,762 L |
| <ItemLink id="gregtech:gt.blockmachines:69" showIcon="left" scale="0.8"> UHV</ItemLink> | 1,983,237 L | 2,048,000 L | 2,112,763 L | 129,526 L |
| <ItemLink id="gregtech:gt.blockmachines:12103" showIcon="left" scale="0.8"> UEV</ItemLink> | 3,966,474 L | 4,096,000 L | 4,225,526 L | 259,052 L |
| <ItemLink id="gregtech:gt.blockmachines:12104" showIcon="left" scale="0.8"> UIV</ItemLink> | 7,932,947 L | 8,192,000 L | 8,451,053 L | 518,106 L |
| <ItemLink id="gregtech:gt.blockmachines:12105" showIcon="left" scale="0.8"> UMV</ItemLink> | 15,865,893 L | 16,384,000 L | 16,902,107 L | 1,036,214 L |
| <ItemLink id="gregtech:gt.blockmachines:12106" showIcon="left" scale="0.8"> UXV</ItemLink> | 31,731,785 L | 32,768,000 L | 33,804,215 L | 2,072,430 L |
| <ItemLink id="gregtech:gt.blockmachines:12737" showIcon="left" scale="0.8"> 巨型</ItemLink> | 48,418,862 L | 50,000,000 L | 51,581,138 L | 3,162,276 L |
{: widths="55, 85, 85, 85, 75"}
</Column>
<FunctionGraph xRange="0..100" xLabel="Fill %" yLabel="Multiplier" width="220">
  <Plot expr="(-4000 * (x/100 - 0.5)^2) + 1001" />
</FunctionGraph>
</Row>

請注意，乘數（m）在配方開始時立即計算。BV 連續執行時，這一點很重要，因為上一道配方的產出會影響下一道配方的乘數（m）計算。理想情況下，最佳產出範圍應大於輸出流體的數量，以確保獲得最大乘數。

## 參考資料
- [GTNH Wiki：細菌培養缸](https://wiki.gtnewhorizons.com/wiki/Bacterial_Vat)