---
item_ids:
  - gregtech:gt.blockmachines:810
quest_ids:
  - AAAAAAAAAAAAAAAAAAAFiA==
navigation:
  title: 合金冶煉爐
  parent: ./multiblocks_index.md
  icon: gregtech:gt.blockmachines:810
  position: -5001
---

# 合金冶煉爐

<GameScene interactive={true} wrap="square" align="right" width="220" height="200">
  <ImportStructureLib controller="gregtech:gt.blockmachines:810" />
</GameScene>

<ItemLink id="gregtech:gt.blockmachines:810" showIcon="left" />（ABS）是 IV 等級的多方塊機器，用於將粉熔鍊成熔融合金。與[<ItemLink id="gregtech:gt.blockmachines:15566" showIcon="left" />](./industrial_mixing_machine.md)和[<ItemLink id="gregtech:gt.blockmachines:31023" showIcon="left" />](./zyngen.md)相比，直接將粉處理成熔融合金使 ABS 處理基礎合金配方更快、更高效。但 ABS 無法升壓，因此更適合大規模生產，而非等級發展。

ABS 甚至可用於熔鍊一些較難處理的合金，例如其他機器都沒有配方的鉍鉛合金140。

沒有任意等級部件或任何加成，也無法升壓，即使使用多個能源倉超頻也是如此。

最低機械方塊需求很低，因此可以安裝許多匯流排/倉；ABS 有 12 種獨特的程式設計電路來處理所有配方。UV 階段解鎖[<ItemLink id="gregtech:gt.blockmachines:31150" showIcon="left" />](./mega_alloy_blast_smelter.md)後，ABS 會被其取代。

| 屬性 | 詳情 |
| --- | --- |
| 解鎖等級 | IV |
| 結構尺寸（長×寬×高） | 3x3x4 |
| 電力 | 普通 |
| 超頻 | 不完美 |
| 維護 | 需要維護 |
| 汙染 | 產生 200 gibbl/s 汙染，需要消音倉 |

## 合成與建造

### 合成

<RecipesFor id="gregtech:gt.blockmachines:810" />

<RecipesFor id="miscutils:miscutils.blockcasings:14" />

<RecipesFor id="miscutils:miscutils.blockcasings:15" />

### 結構

ABS 沒有任意等級部件。

ABS 可以旋轉或翻轉。

不支援多A能源倉和雷射能源倉，但可以安裝多個普通能源倉來超頻。唯一需要注意的是無法升壓（例如，2 個 IV 能源倉可讓 ABS 以 LuV 電壓執行，但不能處理 LuV 配方）。

使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" showIcon="left" /> 可預覽/建造結構。

| 部件 | 數量與位置 |
| --- | --- |
| <ItemLink id="gregtech:gt.blockmachines:810" showIcon="left" /> | 1 個，正面底部中央 |
| <ItemLink id="miscutils:miscutils.blockcasings:14" showIcon="left" /> | 16 個，第 2-3 層，中央留空 |
| <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> | 3-12 個，填滿第 1 層和第 4 層 |
| <ItemImage id="gregtech:gt.blockmachines:41" noTooltip /><Tooltip label="Energy Hatch">僅允許普通倉</Tooltip> | 1 個以上，替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:90" noTooltip />維護倉 | 1 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:91" noTooltip />消音倉 | 1 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排 | 1 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:51" noTooltip />輸入倉 | 0 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:81" noTooltip />輸出匯流排 | 0 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |
| <ItemImage id="gregtech:gt.blockmachines:61" noTooltip />輸出倉 | 1 個以上，可替換任意 <ItemLink id="miscutils:miscutils.blockcasings:15" showIcon="left" /> |

可以安裝多個 <ItemImage id="gregtech:gt.blockmachines:91" noTooltip />消音倉，但汙染削減率取所有消音倉的**平均值**，而非總和。例如，同時使用 <ItemLink id="gregtech:gt.blockmachines:96" />和<ItemLink id="gregtech:gt.blockmachines:95" />可將汙染降至 43%，產生的汙染反而高於只使用一個 <ItemLink id="gregtech:gt.blockmachines:96" />。

也可以額外安裝一些 <ItemImage id="gregtech:gt.blockmachines:71" noTooltip />輸入匯流排以節省機械方塊 - 只需確保滿足最低要求。

### 共用牆壁

ABS 的每一側都可以與其他機器共用牆壁，以節省機械方塊、線圈和匯流排/倉。不過，考慮到配方所需的程式設計電路數量眾多，減少獨立輸入匯流排的數量可能並無太大幫助。

## 用途

下表按電壓等級和程式設計電路（PC）列出全部 71 種配方。總共有 12 種不同的程式設計電路，需要分配至 8 個輸入匯流排（如果將最後幾種合併）。其中一些配方要等解鎖[<ItemLink id="gregtech:gt.blockmachines:31150" showIcon="left" />](./mega_alloy_blast_smelter.md)後才比較實用。

應在 ABS 上啟用輸入隔離<FloatingImage src="gregtech:textures/gui/overlay_button/input_separation_on.png" wrap="inline" x={0} y={0} w={16} h={16} scaleX={3.0} scaleY={3.0} />，以防不同輸入匯流排中的固體原料（包括程式設計電路）被用於同一配方。這樣一來，帶有許多輸入匯流排的單臺 ABS 就能同時支援多種不同程式設計電路。只要記得機械方塊數量不能低於最低要求。無論是否啟用輸入隔離，流體原料**始終共用**，除非給輸入倉染色。

<ContentTabs
  title="Organized ABS Recipes"
>

<Tab title="Recipes organized by Voltage Tier">

| 等級 | PC | 熔融合金 | 僅 ABS 可用 |
| ---- | -- | ------------ | -------- |
| LV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1054" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1033" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1056" /> | <Color id="red">✗</Color> |
| ^^ | 3 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1034" /> | <Color id="red">✗</Color> |
| ^^ | 4 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1079" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1061" />（來自基礎配方） | <Color id="red">✗</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1096" /> | <Color id="red">✗</Color> |
| MV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1057" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:346" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1341" /> | <Color id="red">✗</Color> |
| ^^ | 3 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1095" /> | <Color id="red">✗</Color> |
| ^^ | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1035" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1040" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1041" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1042" /> | <Color id="green">✓</Color> |
| ^^ | 6 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1061" />（直接配方） | <Color id="red">✗</Color> |
| ^^ | 7 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1043" /> | <Color id="green">✓</Color> |
| ^^ | 11 | <ItemLink id="NotEnoughItems:neiFluidDisplay:620" /> | <Color id="red">✗</Color> |
| HV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:624" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1030" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1031" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1055" /> | <Color id="red">✗</Color> |
| ^^ | 3 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1032" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1050" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1051" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1036" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1037" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1045" /> | <Color id="red">✗</Color> |
| ^^ | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1046" /> | <Color id="green">✓</Color> |
| ^^ | 6 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1047" /> | <Color id="green">✓</Color> |
| EV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1065" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1064" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1053" /> | <Color id="red">✗</Color> |
| ^^ | 4 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1028" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1052" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1044" /> | <Color id="red">✗</Color> |
| ^^ | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:701" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1048" /> | <Color id="green">✓</Color> |
| ^^ | 6 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1059" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1049" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1358" /> | <Color id="red">✗</Color> |
| ^^ | 21 | <ItemLink id="NotEnoughItems:neiFluidDisplay:351" /> | <Color id="red">✗</Color> |
| IV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1038" /> | <Color id="red">✗</Color> |
| ^^ | 4 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1058" /> | <Color id="red">✗</Color> |
| ^^ | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1080" /> | <Color id="green">✓</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1063" /> | <Color id="green">✓</Color> |
| ^^ | 14 | <ItemLink id="NotEnoughItems:neiFluidDisplay:981" /> | <Color id="red">✗</Color> |
| ^^ | 15 | <ItemLink id="NotEnoughItems:neiFluidDisplay:979" /> | <Color id="red">✗</Color> |
| ^^ | 20 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1003" /> | <Color id="red">✗</Color> |
| ^^ | 21 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1005" /> | <Color id="red">✗</Color> |
| LuV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:748" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1066" /> | <Color id="red">✗</Color> |
| ^^ | 3 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1372" /> | <Color id="red">✗</Color> |
| ^^ | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1062" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1069" /> | <Color id="green">✓</Color> |
| ^^ | 6 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1373" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1039" /> | <Color id="green">✓</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1070" /> | <Color id="green">✓</Color> |
| ZPM | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1067" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1074" /> | <Color id="green">✓</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1071" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1072" /> | <Color id="green">✓</Color> |
| UV | 4 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1075" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1076" /> | <Color id="red">✗</Color> |
| ^^ | -- | <ItemLink id="NotEnoughItems:neiFluidDisplay:1078" /> | <Color id="green">✓</Color> |
| UHV | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1077" /> | <Color id="green">✓</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1073" /> | <Color id="green">✓</Color> |
| UEV | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:826" /> | <Color id="green">✓</Color> |
| ^^ | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1081" /> | <Color id="green">✓</Color> |
| UIV | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:172" /> | <Color id="green">✓</Color> |
| UXV | -- | <ItemLink id="NotEnoughItems:neiFluidDisplay:184" /> | <Color id="green">✓</Color> |
{: widths="60, 60, 400, 80"}

</Tab>

<Tab title="Recipes organized by Programmed Circuit">

| 等級 | PC | 熔融合金 | 僅 ABS 可用 |
| ---- | -- | ------------ | -------- |
| LV | 2 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1054" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1033" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1056" /> | <Color id="red">✗</Color> | 
| MV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1057" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:346" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1341" /> | <Color id="red">✗</Color> | 
| HV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:624" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1030" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1031" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1055" /> | <Color id="red">✗</Color> | 
| EV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1065" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1064" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1053" /> | <Color id="red">✗</Color> | 
| IV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1038" /> | <Color id="red">✗</Color> |
| LuV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:748" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1066" /> | <Color id="red">✗</Color> | 
| LV | 3 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1034" /> | <Color id="red">✗</Color> |
| MV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1095" /> | <Color id="red">✗</Color> |
| HV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1032" /> | <Color id="red">✗</Color> |
| LuV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1372" /> | <Color id="red">✗</Color> |
| LV | 4 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1079" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1061" />（來自基礎配方） | <Color id="red">✗</Color> |
| HV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1050" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1051" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1036" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1037" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1045" /> | <Color id="red">✗</Color> | 
| EV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1028" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1052" /> | <Color id="green">✓</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1044" /> | <Color id="red">✗</Color> | 
| IV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1058" /> | <Color id="red">✗</Color> |
| UV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1075" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1076" /> | <Color id="red">✗</Color> | 
| MV | 5 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1035" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1040" /> | <Color id="red">✗</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1041" /> | <Color id="green">✓</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1042" /> | <Color id="green">✓</Color> | 
| HV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1046" /> | <Color id="green">✓</Color> |
| EV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:701" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1048" /> | <Color id="green">✓</Color> | 
| IV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1080" /> | <Color id="green">✓</Color> |
| LuV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1062" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1069" /> | <Color id="green">✓</Color> | 
| ZPM | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1067" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1074" /> | <Color id="green">✓</Color> | 
| UHV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1077" /> | <Color id="green">✓</Color> |
| UEV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:826" /> | <Color id="green">✓</Color> |
| UIV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:172" /> | <Color id="green">✓</Color> |
| MV | 6 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1061" />（直接配方） | <Color id="red">✗</Color> |
| HV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1047" /> | <Color id="green">✓</Color> |
| EV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1059" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1049" /> | <Color id="green">✓</Color> | 
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1358" /> | <Color id="red">✗</Color> | 
| LuV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1373" /> | <Color id="red">✗</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1039" /> | <Color id="green">✓</Color> | 
| MV | 7 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1043" /> | <Color id="green">✓</Color> |
| LV | 8 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1096" /> | <Color id="red">✗</Color> |
| IV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1063" /> | <Color id="green">✓</Color> |
| LuV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1070" /> | <Color id="green">✓</Color> |
| ZPM | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1071" /> | <Color id="green">✓</Color> |
| ^^ | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1072" /> | <Color id="green">✓</Color> | 
| UHV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1073" /> | <Color id="green">✓</Color> |
| UEV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:1081" /> | <Color id="green">✓</Color> |
| MV | 11 | <ItemLink id="NotEnoughItems:neiFluidDisplay:620" /> | <Color id="red">✗</Color> |
| IV | 14 | <ItemLink id="NotEnoughItems:neiFluidDisplay:981" /> | <Color id="red">✗</Color> |
| IV | 15 | <ItemLink id="NotEnoughItems:neiFluidDisplay:979" /> | <Color id="red">✗</Color> |
| IV | 20 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1003" /> | <Color id="red">✗</Color> |
| EV | 21 | <ItemLink id="NotEnoughItems:neiFluidDisplay:351" /> | <Color id="red">✗</Color> |
| IV | 21 | <ItemLink id="NotEnoughItems:neiFluidDisplay:1005" /> | <Color id="red">✗</Color> |
| UV | -- | <ItemLink id="NotEnoughItems:neiFluidDisplay:1078" /> | <Color id="green">✓</Color> |
| UXV | ^^ | <ItemLink id="NotEnoughItems:neiFluidDisplay:184" /> | <Color id="green">✓</Color> |
{: widths="60, 60, 400, 80"}

</Tab>

</ContentTabs>

## 參考資料

- [GTNH Wiki：合金冶煉爐](https://wiki.gtnewhorizons.com/wiki/Alloy_Blast_Smelter)