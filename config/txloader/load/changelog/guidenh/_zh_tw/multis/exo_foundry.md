---
item_ids:
  - gregtech:gt.blockmachines:14050
navigation:
  title: 異星鑄造塔
  parent: multis.md
  icon: gregtech:gt.blockmachines:14050
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# 異星鑄造塔
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:14050" />
</GameScene>
<Color id="GREEN">異星鑄造塔</Color> 是一臺 UEV 級多方塊，用於把液態金屬以極高規模澆鑄進各類模具中。它可以視作 <ItemLink id="gregtech:gt.blockmachines:368" /> <ItemImage id="gregtech:gt.blockmachines:368" /> 的直接升級版，因為它能跑得更快、擁有更高的 EU 折扣以及更多並行。具體數值會隨著安裝模組的種類和數量發生很大變化。整機總共有 7 種模組可選，但根據結構等級不同，只能安裝 2/3/4 個模組。模組可以彼此不同，也可以重複安裝來疊加增益。此外還有 4 組固定模組搭配，會提供一次性的額外獎勵。
<br clear="all"/>

## 搭建：
<Color id="GREEN">異星鑄造塔</Color> 分為 3 個等級。三者唯一的結構區別在於中央使用的 <Color id="GREEN">磁力底盤</Color> 等級不同，而功能區別則只體現在模組槽位數量上，分別為 2/3/4 個。匯流排與倉室可以替換結構中任意位置的 <Color id="GREEN">異星鑄造塔基礎機械方塊</Color>。在最低機械方塊需求下，整機依然可以提供最多 25 個輸入位來服務 35 個總模具位。機器支援 <Color id="RED">多安能源倉和雷射靶倉</Color>，但若沒有 <Color id="GREEN">超級冷卻器</Color> <ItemImage id="gregtech:gt.foundrycasings:9"/> 或 <Color id="GREEN">日耀投射強化</Color> <ItemImage id="gregtech:gt.foundrycasings:7" /> 模組，就不能超頻到高於能源倉本身電壓等級的檔位。機器不需要維護倉或消聲倉。可用螺絲刀右鍵控制器關閉動畫。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> <ItemImage id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構；其中子通道 `chassis` 用於指定中央磁力底盤等級。

先在控制器介面中選擇要啟用的模組，再使用多方塊結構全息投影機去實際搭建。模組會以圓環形式套在中央立柱周圍，它們的屬性摘要會顯示在控制器介面的「顯示機器資訊」部分。模組的順序不會影響機器執行。若想拆除模組，需要先在模組選擇選單中對其按住 Shift 左鍵取消選擇，再用 <ItemLink id="gregtech:gt.Tool_Vajra" /> <ItemImage id="gregtech:gt.Tool_Vajra" /> 或其他工具把對應結構真正打掉。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:14050" /> <ItemImage id="gregtech:gt.blockmachines:14050" />
- 548 個 <ItemLink id="gregtech:gt.blockglass1:7" /> <ItemImage id="gregtech:gt.blockglass1:7" />
- 462-486 個 <ItemLink id="gregtech:gt.foundrycasings" /> <ItemImage id="gregtech:gt.foundrycasings" />
- 281 個 <ItemLink id="gregtech:gt.foundrycasings:11" /> <ItemImage id="gregtech:gt.foundrycasings:11" />
- 260 個磁力底盤（分級） <ItemImage id="gregtech:gt.foundrycasings:1" />
- 224 個 <ItemLink id="gregtech:gt.blockframes:132" /> <ItemImage id="gregtech:gt.blockframes:132" />
- 196 個 <ItemLink id="gregtech:gt.foundrycasings:12" /> <ItemImage id="gregtech:gt.foundrycasings:12" />
- 173 個 <ItemLink id="gregtech:gt.blockcasings11:7" /><ItemImage id="gregtech:gt.blockcasings11:7" />
- 1+ 個能源倉（任意異星鑄造塔基礎機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 0+ 個輸入匯流排（任意異星鑄造塔基礎機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸入倉（任意異星鑄造塔基礎機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 0+ 個輸出匯流排（任意異星鑄造塔基礎機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆：
多臺 <Color id="GREEN">異星鑄造塔</Color> 可以在四個側面共牆，以節省機械方塊、模組材料以及倉室數量。但不要共用能源倉，因為只要還有並行或超頻空間，這臺機器就會儘可能多地抽取電流。

# 模組：
在完全不裝任何模組時，<Color id="GREEN">異星鑄造塔</Color> 以 <Color id="RED">150%</Color> 速度執行，並且每一級電壓提供 <Color id="BLUE">16</Color> 並行，如下表所示。若沒有 <Color id="GREEN">日耀投射強化</Color> <ItemImage id="gregtech:gt.foundrycasings:7" />，它也無法處理 UIV+ 配方。也就是說，裸機狀態下它甚至比滿狀態的 <Color id="RED">大規模固化機</Color> 還更慢、更費電、限制也更多。但這只是底子；每裝上一種模組，整臺機器都會明顯強化。

計算並行時使用的「有效電壓」並不會像超頻那樣受能源倉等級限制，但無論你準備喂多少安培，機器仍然都需要實際裝上多個能源倉。

下表中的 「SCB」 指 <Color id="BLUE">超緻密鑄造盆</Color> 模組，而 「SCB+」 指帶有模組聯動加成後的同類配置，後文會說明其具體含義。
### 並行：

|  | LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |------------- |
| 基礎 | 16 | 32 | 48 | 64 | 80 | 96 | 112 | 128 | 144 | 160 | 176 | 192 | 208 | 224 | 240 |
| 1 個 SCB | 28 | 56 | 84 | 112 | 140 | 168 | 196 | 224 | 252 | 280 | 308 | 336 | 364 | 392 | 420 |
| 2 個 SCB | 40 | 80 | 120 | 160 | 200 | 240 | 280 | 320 | 360 | 400 | 440 | 480 | 520 | 560 | 600 |
| 1 個 SCB+ | 34 | 68 | 102 | 136 | 170 | 204 | 238 | 272 | 306 | 340 | 374 | 408 | 442 | 476 | 510 |
| 2 個 SCB+ | 46 | 92 | 138 | 184 | 230 | 276 | 322 | 368 | 414 | 460 | 506 | 552 | 598 | 644 | 690 |

整機共有 7 種模組，而結構等級決定你能裝 2/3/4 個模組。模組在控制器介面內選擇即可。它們既可以全部不同，也可以透過重複安裝來疊加增益。唯一的例外是 <Color id="GREEN">超級冷卻器</Color> <ItemImage id="gregtech:gt.foundrycasings:9" />、<Color id="GREEN">有感知的超頻器</Color> <ItemImage id="gregtech:gt.foundrycasings:5" /> 和 <Color id="GREEN">宇宙坍縮者</Color> <ItemImage id="gregtech:gt.foundrycasings:4" />，這三種模組每臺異星鑄造塔最多各裝 1 個。

<Color id="GREEN">日耀投射強化</Color> <ItemImage id="gregtech:gt.foundrycasings:7" /> 與 <Color id="GREEN">有感知的超頻器</Color> <ItemImage id="gregtech:gt.foundrycasings:5" /> 都會提高機器的 <Color id="GREEN">超頻係數</Color>。這是異星鑄造塔獨有的機制，作用方式很直接：它會把每次超頻帶來的速度倍率進一步抬高。舉例來說，普通有損超頻是 4 倍耗電換 2 倍速度；若超頻係數增加 0.35，那麼異星鑄造塔在執行同樣一次超頻時就會變成 4 倍耗電換 2.35 倍速度。

## 超緻密鑄造盆 <ItemImage id="gregtech:gt.foundrycasings:8"/>
<Color id="GREEN">超緻密鑄造盆</Color>（SCB，UEV）會在基礎的每級 16 並行之上，再額外提供每級 12 並行，並把最低機械方塊需求減少 36。也就是說，單個 SCB 就能把機器抬到每級 28 並行，並騰出足夠空間放下 61 個輸入位來服務 35 個總模具位。SCB 的安裝數量沒有上限。若它與 <Color id="GREEN">流線型鑄造器</Color> 搭配，就會解鎖一次性聯動獎勵 <Color id="GREEN">最優生產</Color>：每級電壓再 +6 並行，速度額外 +75%。

### 需要：
- 64 個 <ItemLink id="gregtech:gt.foundrycasings:8" /> <ItemImage id="gregtech:gt.foundrycasings:8" />
- 64 個 <ItemLink id="gregtech:gt.blockcasings10:13" /> <ItemImage id="gregtech:gt.blockcasings10:13" />
- 36 個 <ItemLink id="gregtech:gt.foundrycasings" /> <ItemImage id="gregtech:gt.foundrycasings" />
- 32 個 <ItemLink id="gregtech:gt.blockcasings10:14" /> <ItemImage id="gregtech:gt.blockcasings10:14" />
- 30 個 <ItemLink id="gregtech:gt.blockframes:75" /> <ItemImage id="gregtech:gt.blockframes:75" />
- 8 個 <ItemLink id="bartworks:bw.werkstoffblockscasing.01:10109"/> <ItemImage id="bartworks:bw.werkstoffblockscasing.01:10109"/>
- 8 個 <ItemLink id="gregtech:bw.sheetmetal:10109" /> <ItemImage id="gregtech:bw.sheetmetal:10109" />
- 6 個 <ItemLink id="gregtech:gt.sheetmetal:75" /> <ItemImage id="gregtech:gt.sheetmetal:75" />
- 4 個 <ItemLink id="bartworks:bw.werkstoffblockscasingadvanced.01:10109"/> <ItemImage id="bartworks:bw.werkstoffblockscasingadvanced.01:10109"/>

## 原型電壓穩定器 <ItemImage id="gregtech:gt.foundrycasings:6" />
<Color id="GREEN">原型電壓穩定器</Color>（PVS，UEV）會先從配方基礎 EU/t 中減去 10%，再把結果乘以 0.8，如下式所示。裝 1 個 PVS 相當於獲得 28% 的 EU 折扣；裝 2 個則能達到 49%。它不會縮短配方時長，因此不會直接提高機器速度。加法折扣可以和 <Color id="GREEN">日耀投射強化</Color> 疊加，而乘法折扣則可以和 <Color id="GREEN">宇宙坍縮者</Color> 疊加。PVS 的安裝數量沒有上限。若它與 <Color id="GREEN">有感知的超頻器</Color> 聯動，則會解鎖一次性獎勵 <Color id="GREEN">諧和效率</Color>：額外 -50% EU/t，並再提高 0.1 超頻係數。
<Latex formula="\text{EU/t} = (100\% - \sum \text{加算獎勵}) \times \prod \text{乘算獎勵}"/>

| 模組 | 耗電（EU/t） |
| --------------- | --------------- |
| 1 個 PVS | $$(100\% - 10\%) \times 0.8 = 72\%$$ |
| 2 個 PVS | $$(100\% - 20\%) \times 0.8^2 = 51\%$$ |
| 1 個 PVS+ | $$(100\% - 60\%) \times 0.8 = 32\%$$ |
| 2 個 PVS+ | $$(100\% - 70\%) \times 0.8^2 = 19\%$$ |

### 需要：
- 64 個 <ItemLink id="gregtech:gt.foundrycasings:6" /><ItemImage id="gregtech:gt.foundrycasings:6" />
- 32 個 <ItemLink id="gregtech:gt.blockframes:73" /><ItemImage id="gregtech:gt.blockframes:73" />
- 28 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.2:3" /> <ItemImage id="miscutils:gtplusplus.blockspecialcasings.2:3"/>
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:112" /><ItemImage id="gregtech:gt.sheetmetal:112"/>
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:391" /><ItemImage id="gregtech:gt.sheetmetal:391"/>
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:69" /><ItemImage id="gregtech:gt.sheetmetal:69"/>
- 4 個 <ItemLink id="gregtech:gt.sheetmetal:112" /><ItemImage id="gregtech:gt.sheetmetal:112"/>
- 4 個 <ItemLink id="gregtech:gt.blockcasings11:5" /><ItemImage id="gregtech:gt.blockcasings11:5" />

## 流線型鑄造器 <ItemImage id="gregtech:gt.foundrycasings:10" />
<Color id="GREEN">流線型鑄造器</Color>（SC，UEV）會在基礎 150% 速度之上，再額外增加 150% 速度，如下式所示。也就是說，裝 1 個 SC 後總速度為 300%，裝 2 個則會來到 450%。它的加法速度增益可以和 <Color id="GREEN">日耀投射強化</Color> 疊加，而 <Color id="GREEN">宇宙坍縮者</Color> 的乘法加成會在最後再結算。SC 數量沒有上限。若它與 <Color id="GREEN">超緻密鑄造盆</Color> 聯動，就會解鎖一次性獎勵 <Color id="GREEN">最優生產</Color>：每級電壓再 +6 並行，速度額外 +75%。
<Latex formula="(150\% + \sum \text{加算獎勵}) \times \prod \text{乘算獎勵}" />

| 模組 | 速度 |
| --------------- | --------------- |
| 1 個 SC | $$(150\% + 150\%) \times 1 = 300\%$$ |
| 2 個 SC | $$(150\% + 300\%) \times 1 = 450\%$$ |
| 1 個 SC+ | $$(150\% + 225\%) \times 1 = 375\%$$ |
| 2 個 SC+ | $$(150\% + 375\%) \times 1 = 525\%$$ |

### 需要：
- 64 個 <ItemLink id="gregtech:gt.foundrycasings:10" /><ItemImage id="gregtech:gt.foundrycasings:10" />
- 28 個 <ItemLink id="gregtech:gt.blockframes:974" /><ItemImage id="gregtech:gt.blockframes:974" />
- 24 個 <ItemLink id="gregtech:gt.blockframes:329" /><ItemImage id="gregtech:gt.blockframes:329" />
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:974" /><ItemImage id="gregtech:gt.sheetmetal:974" />
- 12 個 <ItemLink id="miscutils:gtplusplus.blockcasings.5:3" /><ItemImage id="miscutils:gtplusplus.blockcasings.5:3" />
- 12 個 <ItemLink id="miscutils:gtplusplus.blockspecialcasings.1:13" /><ItemImage id="miscutils:gtplusplus.blockspecialcasings.1:13" />

## 超級冷卻器 <ItemImage id="gregtech:gt.foundrycasings:9" />
<Color id="GREEN">超級冷卻器</Color>（HC，UIV）會在機器執行時消耗冷卻液，從而讓最大超頻次數突破能源倉等級本身的限制。冷卻液必須從模組自身的輸入倉送入，而不是控制器本體。額外超頻次數取決於你提供的冷卻液種類，如下表所示。每臺異星鑄造塔最多只能安裝 1 個 HC。若它與 <Color id="GREEN">宇宙坍縮者</Color> 聯動，則會解鎖一次性獎勵 <Color id="GREEN">現實潛能</Color>：允許使用永恆作為冷卻液，獲得最多 3 次額外超頻，同時耗電乘 2、速度乘 2。
| 冷卻液 | 速率 | 額外超頻 |
| --------------- | --------------- | --------------- |
| 超級冷卻劑 | 100 L/s | +1 |
| 時空 | 50 L/s | +2 |
| 永恆* | 25 L/s | +3 |

### 需要：
- 64 個 <ItemLink id="gregtech:gt.sheetmetal:389" /> <ItemImage id="gregtech:gt.sheetmetal:389" />
- 48 個 <ItemLink id="gregtech:gt.blockframes:394" /><ItemImage id="gregtech:gt.blockframes:394" />
- 36 個 <ItemLink id="gregtech:gt.foundrycasings:9" /><ItemImage id="gregtech:gt.foundrycasings:9"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings8:14" /> <ItemImage id="gregtech:gt.blockcasings8:14" />
- 19 個 <ItemLink id="miscutils:gtplusplus.blockcasings.3:10"/><ItemImage id="miscutils:gtplusplus.blockcasings.3:10" />
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:985" /><ItemImage id="gregtech:gt.sheetmetal:985"/>
- 1 個輸入倉（任意凜冰機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />

## 日耀投射強化 <ItemImage id="gregtech:gt.foundrycasings:7" />
<Color id="GREEN">日耀投射強化</Color>（HR，UIV）會為異星鑄造塔解鎖 UIV+ 配方。這包括所有涉及海珀珍、永恆、宇宙素或磁物質的流體固化器配方，以及更高階的強化玻璃與霍金輻射重組焦點相關配方。HR 數量沒有上限。它還能與自身聯動，解鎖按數量遞增的 <Color id="GREEN">超穩核心</Color> 獎勵，如下表所示。

| 模組 | 加成 |
| --------------- | --------------- |
| $$\geq$$ 1 個 HR | 解鎖 UIV+ 配方 |
| $$\geq$$ 2 個 HR | 每個 HR +75% 速度 |
| $$\geq$$ 3 個 HR | 每個 HR 每級電壓 +6 並行，總計 +0.1 超頻係數 |
| 4 個 HR | +2 次額外超頻 |

### 需要：
- 32 個 <ItemLink id="tectech:gt.godforgecasing:3" /><ItemImage id="tectech:gt.godforgecasing:3" />
- 24 個 <ItemLink id="gregtech:gt.blockframes:147" /><ItemImage id="gregtech:gt.blockframes:147" />
- 16 個 <ItemLink id="gregtech:gt.sheetmetal:588" /><ItemImage id="gregtech:gt.sheetmetal:588" />
- 16 個 <ItemLink id="tectech:tile.spatiallyTranscendentGravitationalLens" /> <ItemImage id="tectech:tile.spatiallyTranscendentGravitationalLens"/>
- 12 個 <ItemLink id="gregtech:gt.foundrycasings:7" /><ItemImage id="gregtech:gt.foundrycasings:7" />
- 12 個 <ItemLink id="gregtech:gt.blockframes:581"/><ItemImage id="gregtech:gt.blockframes:582"/>
- 12 個 <ItemLink id="gregtech:gt.blockframes:149"/><ItemImage id="gregtech:gt.blockframes:149"/>
- 12 個 <ItemLink id="gregtech:gt.blockframes:148"/><ItemImage id="gregtech:gt.blockframes:148"/>
- 12 個 <ItemLink id="gregtech:gt.blockframes:588"/><ItemImage id="gregtech:gt.blockframes:588"/>

## 有感知的超頻器 <ItemImage id="gregtech:gt.foundrycasings:5"/>
<Color id="GREEN">有感知的超頻器</Color>（SO，UMV）會把機器的超頻係數提高 0.35。換句話說，每一次有損超頻都會額外多提供 35% 速度，具體可見下表。每臺異星鑄造塔最多只能安裝 1 個 SO。若它與 <Color id="GREEN">原型電壓穩定器</Color> 聯動，則會解鎖一次性獎勵 <Color id="GREEN">諧和效率</Color>：-50% EU/t，並額外再 +0.1 超頻係數。
| 速度 | 1 次超頻 | 2 次超頻 | 3 次超頻 | 4 次超頻 | 5 次超頻 |
| --------------- | --------------- | --------------- | --------------- | --------------- |--------------- |
| 基礎 | 200% | 400% | 800% | 1,600% | 3,200% |
| $$\geq$$ 3 個 HR | 210% | 441% | 926% | 1,945% | 4,084% |
| 1 個 SO | 235% | 552% | 1,298% | 3,050% | 7,167% |
| 1 個 SO+ | 245% | 600% | 1,471% | 3,603% | 8,827% |

### 需要：
- 72 個 <ItemLink id="GoodGenerator:magneticFluxCasing"/><ItemImage id="GoodGenerator:magneticFluxCasing"/>
- 48 個 <ItemLink id="GoodGenerator:gravityStabilizationCasing"/><ItemImage id="GoodGenerator:gravityStabilizationCasing"/>
- 40 個 <ItemLink id="gregtech:gt.foundrycasings:5"/><ItemImage id="gregtech:gt.foundrycasings:5"/>
- 36 個 <ItemLink id="GoodGenerator:antimatterContainmentCasing"/><ItemImage id="GoodGenerator:antimatterContainmentCasing"/>
- 24 個 <ItemLink id="gregtech:gt.foundrycasings:1"/> <ItemImage id="gregtech:gt.foundrycasings:1"/>
- 16 個 <ItemLink id="gregtech:gt.blockframes:327"/> <ItemImage id="gregtech:gt.blockframes:327"/>

## 宇宙坍縮者 <ItemImage id="gregtech:gt.foundrycasings:4"/>
<Color id="GREEN">宇宙坍縮者</Color>（UC，UXV）會把機器耗電乘以 4、速度乘以 2，並把最低機械方塊需求提高 20。實際效果等同於強制追加 1 次有損超頻，同時只給 35 個總模具位留出 5 個輸入位。每臺異星鑄造塔最多只能安裝 1 個 UC。若它與 <Color id="GREEN">超級冷卻器</Color> 聯動，則會解鎖一次性獎勵 <Color id="GREEN">現實潛能</Color>：允許使用永恆冷卻液，耗電乘 2，速度乘 2，並獲得額外超頻。

### 需要：
- 72 個 <ItemLink id="tectech:gt.blockcasingsBA0:11"/> <ItemImage id="tectech:gt.blockcasingsBA0:11"/>
- 48 個 <ItemLink id="tectech:gt.blockcasingsBA0:10"/><ItemImage id="tectech:gt.blockcasingsBA0:10"/>
- 40 個 <ItemLink id="gregtech:gt.blockframes:583" /> <ItemImage id="gregtech:gt.blockframes:583" />
- 28 個 <ItemLink id="gregtech:gt.blockmetal9:6"/><ItemImage id="gregtech:gt.blockmetal9:6"/>
- 28 個 <ItemLink id="gregtech:gt.blockmetal9:7"/><ItemImage id="gregtech:gt.blockmetal9:7"/>
- 16 個 <ItemLink id="gregtech:gt.blockframes:139"/><ItemImage id="gregtech:gt.blockframes:139"/>
- 8 個 <ItemLink id="gregtech:gt.blockframes:585"/><ItemImage id="gregtech:gt.blockframes:585"/>
- 8 個 <ItemLink id="gregtech:gt.blockframes:586"/><ItemImage id="gregtech:gt.blockframes:586"/>
- 4 個 <ItemLink id="gregtech:gt.foundrycasings:4"/><ItemImage id="gregtech:gt.foundrycasings:4"/>
- 4 個 <ItemLink id="gregtech:gt.blockmetal9:13"/><ItemImage id="gregtech:gt.blockmetal9:13"/>

## 聯動
共有 4 組獨特的模組搭配會給異星鑄造塔額外獎勵。它們前面的各個小節都已經提到過，這裡只是集中列出，方便查閱。這些加成無論你每種模組裝幾份，都只會生效一次。舉例來說，裝兩個 SCB 再裝兩個 SC，並不會把 <Color id="GREEN">最優生產</Color> 的聯動獎勵翻倍。

- 最優生產：超緻密鑄造盆 + 流線型鑄造器，+6 每級電壓並行，+75% 速度
- 諧和效率：原型電壓穩定器 + 有感知的超頻器，-50% EU/t，+0.1 超頻係數
- 超穩核心：日耀投射強化 + 日耀投射強化，效果隨 HR 總數變化
- 現實潛能：宇宙坍縮者 + 超級冷卻器，解鎖永恆冷卻液，x2 EU/t，x2 速度

## 最優配置
模組組合非常多，而最強解並不總是一眼就能看出來。為了方便比較，下面這組表會列出幾個在不同遊戲階段特別值得考慮的方案。表中的倉位數量預設你只安裝一個能源倉；而相對吞吐量則透過下式計算，其中 N 代表「當前配方低於可用電壓多少級」。
<Latex formula="\text{吞吐量} = \text{並行} \times \text{速度} \times (\text{超頻係數})^N \times 2^{\text{額外超頻次數}}" />

雖然執行 UIV+ 配方至少需要 1 個 <Color id="GREEN">日耀投射強化</Color>，但最優配置並不總會帶著它。因此通常建議至少造兩臺 <Color id="GREEN">異星鑄造塔</Color>，再按配方電壓檔位分工。

如果你想直接檢視各個電壓階段的具體最優解，可以繼續翻閱 [Wiki 頁面](https://wiki.gtnewhorizons.com/wiki/Exo-Foundry) 的後半部分。