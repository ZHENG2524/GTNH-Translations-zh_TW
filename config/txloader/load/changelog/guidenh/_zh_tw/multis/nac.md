---
item_ids:
  - gregtech:gt.blockmachines:9500
navigation:
  title: 奈米晶片組裝複合體
  parent: multis.md
  icon: gregtech:gt.blockmachines:9500
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-26
---

# 奈米晶片組裝複合體
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9500" />
</GameScene>
<Color id="GREEN">奈米晶片組裝複合體（NAC）</Color> 是一臺 UEV 級多方塊，專門用於大規模組裝電路。對於晶體、濕件、生物、光學、皮米和量子電路而言，<Color id="GREEN">NAC</Color> 可以視作 <ItemLink id="gregtech:gt.blockmachines:12735"/> <ItemImage id="gregtech:gt.blockmachines:12735"/> 的直接升級版，因為它提供 <Color id="RED">無限並行</Color>、支援 <Color id="BLUE">2/2 無損超頻</Color>，並且只有在內部快取足以覆蓋整張配方的完整耗電時才會開始加工。<Color id="GREEN">NAC</Color> 還支援 <Color id="RED">多安能源倉和雷射靶倉</Color>，可以輕鬆把吞吐量推到極高水平。

所有加工都由環繞中央控制室的各類模組完成。機器共有 11 種不同模組可選，而控制室周圍一共有 12 個模組槽位。少數模組在自動化或成本上有自己的特殊要求，但大多數都相對直接。物品與 <Color id="GREEN">電路元件（CC）</Color> 會透過 <Color id="GREEN">真空傳送輸入埠（VCI）</Color>、<Color id="GREEN">真空傳送輸出埠（VCO）</Color> 以及真空傳送管道在模組間流轉，這套系統沒有容量上限，也幾乎沒有吞吐瓶頸。隨著同一種電路生產量累積，<Color id="GREEN">NAC</Color> 還會逐步「校準」到對應電路線，並獲得額外收益。
<br clear="all"/>

## 搭建：
<Color id="GREEN">NAC</Color> 由中央控制室和外圍 12 個模組槽位構成。控制室負責整機的輸入輸出，模組則負責處理各種 <Color id="GREEN">電路元件</Color>。機器支援多安能源倉和雷射靶倉，但整臺 <Color id="GREEN">NAC</Color> 只能安裝一個能源倉，而且它必須位於控制室內部或正下方。能量會像 <ItemLink id="gregtech:gt.blockmachines:14003"/><ItemImage id="gregtech:gt.blockmachines:14003"/> 一樣，按照「誰先請求誰先分配」的順序從控制室自動下發到各個模組。唯一的例外是 <ItemLink id="gregtech:gt.blockmachines:9504"/><ItemImage id="gregtech:gt.blockmachines:9504"/>，它在填充內部能量快取時的優先順序永遠最低。整機不需要維護倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構。

每個模組本身又是一臺獨立多方塊，擁有自己的控制器和結構要求。把任意一個模組槽頂部邊緣的 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/> 替換成對應模組控制器，再使用多方塊結構全息投影機即可檢視或搭建該模組。模組可以朝任意方向放置，但不能倒著建。只要搭建正確，啟用 <Color id="GREEN">NAC</Color> 後，模組控制器就會顯示「連接到主複合體」。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9500"/><ItemImage id="gregtech:gt.blockmachines:9500"/>
- 3,956 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 2,226 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 1,708-1,720 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 721 個 <ItemLink id="gregtech:gt.blockcasings12:3"/><ItemImage id="gregtech:gt.blockcasings12:3"/>
- 53 個 <ItemLink id="gregtech:gt.blockframes:324"/><ItemImage id="gregtech:gt.blockframes:324"/>
- 32 個 <ItemLink id="gregtech:gt.blockcasings12:4"/><ItemImage id="gregtech:gt.blockcasings12:4"/>
- 1 個能源倉（控制室內任意側面介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:15065"/>
- 0+ 個輸入匯流排（控制室內任意側面介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸出匯流排（控制室內任意側面介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>

## 真空傳送系統
<Color id="GREEN">NAC</Color> 獨有的物流部件是 <ItemLink id="gregtech:gt.blockmachines:9501"/>（VCI）<ItemImage id="gregtech:gt.blockmachines:9501"/> 和 <ItemLink id="gregtech:gt.blockmachines:9502"/>（VCO）<ItemImage id="gregtech:gt.blockmachines:9502"/>。它們專門用於在模組之間搬運普通物品或 <Color id="GREEN">電路元件</Color>。這套系統和光學傳遞/接收倉有些類似，必須經過染色才能工作，而且每條連接都是嚴格的一對一。由於這些倉室與具體機器綁定，它們不能在不同 <Color id="GREEN">NAC</Color> 之間互傳電路元件。連接這些倉室的真空傳送管道同樣需要染色，但線路本身可以自由拐彎。強烈建議使用 <ItemLink id="gregtech:gt.metaitem.01:32468"/><ItemImage id="gregtech:gt.metaitem.01:32468"/> 給整套系統統一上色。

VCI 和 VCO 每個都能同時容納最多 16 種不同物品堆，但總容量沒有上限，連接間的傳遞速率也沒有上限。這讓 <Color id="GREEN">NAC</Color> 的吞吐能力在後期仍然能持續擴充。存進真空傳送倉裡的內容無法直接手動取出，但你可以選擇把其中儲存的電路元件轉移到 AE2 元件裡，或者直接清空刪除。流體不會進入真空傳送系統，必須直接輸送到真正需要它們的模組。

要想確保物品被路由到正確的模組，通常有兩種辦法。第一種是在物品進入 <Color id="GREEN">NAC</Color> 之前就完成過濾；第二種則是使用 <ItemLink id="gregtech:gt.blockmachines:9510"/><ItemImage id="gregtech:gt.blockmachines:9510"/>。後者會佔用一個模組槽位，但可以根據輸入顏色、輸出顏色、物品類型和/或紅石訊號強度進行自定義分流。

----------

## 模組：
<Color id="GREEN">NAC</Color> 本體只會每 5 秒固定執行一次「打包/拆包」循環：把物品轉換為 <Color id="GREEN">電路元件</Color>，或把最終電路元件還原成真正的電路。真正負責加工和組裝的是外圍模組。整機一共有 11 種不同模組與 12 個模組槽位，但並不是所有模組都必需，而且每種模組的數量都沒有上限。即便中間多了這一整套處理流程，這些模組依舊是電路裝配線的直接升級版，因為它們擁有無限並行、對高於配方等級的每一級電壓都能執行 2/2 無損超頻（最低可壓到 5 秒），並且只有在內部快取足夠完成整次加工時才會啟動。這使得模組吞吐量極高，也不會因為跳電而吞物。需要注意的是：超頻會先於平行計算，所以長配方的加速收益尤其明顯。

<Color id="GREEN">NAC</Color> 的一般工作流如下。下圖也能幫助理解整體思路，不過它略微做了簡化，因為不是所有物品（例如拼接框架）都會真的流經奈米晶片組裝矩陣。若想看更具體的佈局思路，可以參考後文的「校準」部分。
1. 透過控制室中一個<u>已染色</u>的輸入匯流排（普通或存貨型）送入物品
2. <Color id="GREEN">NAC</Color> 將這些物品打包成 <Color id="GREEN">電路元件（CC）</Color>，並送入同色的 VCO
3. 若未在外部預處理，則使用電路元件分流器把這些打包後的 CC 路由到正確模組
4. 各模組把 CC 處理成 <Color id="GREEN">處理電路元件（PC）</Color>；PC 無法被拆包，也不能離開當前 <Color id="GREEN">NAC</Color>
5. 在 <Color id="GREEN">奈米晶片組裝矩陣</Color> 中把這些 PC 組合成 <Color id="GREEN">成品電路元件</Color>，再把它們送回控制室
6. <Color id="GREEN">NAC</Color> 將成品電路元件拆包成真正的電路，並輸出到輸出匯流排
<FloatingImage src="../assets/multis/nac_overview.png" displayWidth="384">
  <ImageAnnotation>
    Fox 繪製的奈米晶片組裝複合體流程概覽
  </ImageAnnotation>
</FloatingImage>
<br clear="all"/>

## 奈米晶片組裝矩陣 <ItemImage id="gregtech:gt.blockmachines:9504"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9504" />
</GameScene>
<Color id="GREEN">奈米晶片組裝矩陣</Color> 負責把 <Color id="GREEN">處理電路元件（PC）</Color> 組裝成最終的 <Color id="GREEN">成品電路元件</Color>。它永遠是整條生產鏈的最後一步，之後這些成品電路元件就會被送回控制室，拆包成真正的電路。該模組在填充內部能量快取時的優先順序低於其他所有模組，而且它的 2/2 無損超頻是由 <Color id="GREEN">部件裝配線外殼</Color> 等級決定，而不是由配方電壓決定。兩項資訊都能在 NEI 中直接看到，而且二者往往並不相同。
<br clear="all"/>
<Latex formula="\text{最大超頻次數} = \text{能源倉等級} - \text{配方外殼等級}"/>

輸入到 <Color id="GREEN">奈米晶片組裝矩陣</Color> 的各個原料可以分別來自不同顏色的 VCI，不必統一顏色。儘管配方表面上很像裝配線配方，但元件順序本身沒有限制。輸出顏色取決於第一個輸入物品，通常就是電路基板或機箱類 PC。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9504"/><ItemImage id="gregtech:gt.blockmachines:9504"/>
- 25 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 24 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 20 個部件裝配線外殼（分級） <ItemImage id="GoodGenerator:componentAssemblylineCasing"/>
- 12 個 <ItemLink id="gregtech:gt.blockframes:325"/><ItemImage id="gregtech:gt.blockframes:325"/>
- 8 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 3 個 <ItemLink id="gregtech:gt.sheetmetal:325"/><ItemImage id="gregtech:gt.sheetmetal:325"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>


| 電路線 | 外殼等級 |
| --------------- | --------------- |
| 晶體 | LuV |
| 濕件 | ZPM |
| 生物 | UV |
| 光學 | UHV |
| 皮米 | UEV |
| 量子 | UIV |
| 普朗克 | UMV |


## 電路元件分流器 <ItemImage id="gregtech:gt.blockmachines:9510"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9510" />
</GameScene>
<Color id="GREEN">電路元件分流器</Color> 用於過濾並整理所有 <Color id="GREEN">電路元件</Color>。透過控制器介面開啟的規則管理器，可以按照輸入顏色、輸出顏色、物品類型和/或紅石訊號強度配置自定義規則。最基本的要求是：至少選中一個輸入顏色，以及至少選中一個輸出顏色。<Color id="GREEN">電路元件分流器</Color> 不能只靠物品類型工作，更不能識別 CC 拆包後的普通物品版本。若同一種物品能匹配多個有效規則，它會被均勻分配到這些規則裡。

頂部的分流器紅石輸入倉是可選部件，它會替換結構頂部任意一個奈米晶片網格介面機械方塊，並充當外部紅石接收端。輸入紅石訊號的強度會對映到該倉介面中配置的對應頻道。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9510"/><ItemImage id="gregtech:gt.blockmachines:9510"/>
- 37 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 18 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 10 個 <ItemLink id="gregtech:gt.blockframes:765"/><ItemImage id="gregtech:gt.blockframes:765"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9515"/>（任意頂部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9515"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>

## 貼片元件處理器 <ItemImage id="gregtech:gt.blockmachines:9505"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9505" />
</GameScene>
<Color id="GREEN">貼片元件處理器</Color> 用於處理貼片類 CC。所有電路線都必需這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9505"/><ItemImage id="gregtech:gt.blockmachines:9505"/>
- 44 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 20 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 17 個 <ItemLink id="gregtech:gt.blockframes:979"/><ItemImage id="gregtech:gt.blockframes:979"/>
- 8 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 4 個 <ItemLink id="gregtech:gt.blockcasingsNH:10"/><ItemImage id="gregtech:gt.blockcasingsNH:10"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>

## 導線追蹤器 <ItemImage id="gregtech:gt.blockmachines:9509"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9509" />
</GameScene>
<Color id="GREEN">導線追蹤器</Color> 用於處理導線類 CC。所有電路線都必需這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9509"/><ItemImage id="gregtech:gt.blockmachines:9509"/>
- 46 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 28 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 25 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 20 個 <ItemLink id="gregtech:gt.blockframes:985"/><ItemImage id="gregtech:gt.blockframes:985"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>

## 奈米精度切割 <ItemImage id="gregtech:gt.blockmachines:9508"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9508" />
</GameScene>
<Color id="GREEN">奈米精度切割</Color> 用於處理螺栓、框架、記憶體晶片和晶圓類 CC。所有電路線都必需這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9508"/><ItemImage id="gregtech:gt.blockmachines:9508"/>
- 31 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 28 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 24 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 21 個 <ItemLink id="gregtech:gt.blockframes:129"/><ItemImage id="gregtech:gt.blockframes:129"/>
- 16 個 <ItemLink id="gregtech:gt.blockcasings9:12"/><ItemImage id="gregtech:gt.blockcasings9:12"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>
- 1+ 個輸入倉（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>

## 基板處理器 <ItemImage id="gregtech:gt.blockmachines:9506"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9506" />
</GameScene>
<Color id="GREEN">基板處理器</Color> 會把電路基板類 CC 放入對應的 <Color id="GREEN">浸洗液</Color> 中清潔。配方本身不會消耗浸洗液，但會逐步提升其 <Color id="GREEN">含雜度</Color>，最高到 100%。含雜度越高，模組耗電就越高，直到你透過控制器介面手動排空，或者在達到設定閾值後讓它自動排空。自動排空閾值必須設在 1-100% 之間，因此液槽最終總歸需要重新補液。

總共有四種可用浸洗液，但內部儲罐一次只能容納其中一種。啟動前需要透過普通輸入倉灌入 500,000L 到 1,000,000L 的浸洗液。超過這個範圍的部分不會被消耗，而若存量低於最大值，則含雜度增長會更快，具體如下式所示。物品計數會在多輪加工之間累計，所以無論單次配方內容如何，每處理滿 1,000 個物品才會增加一次含雜度。
<br clear="all"/>

<Latex formula="+\text{含雜度}\% = \frac{10,000,000,000,000 \times \lfloor \text{物品數} \div 1,000 \rfloor}{\text{浸洗液}^{2.5}}"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9506"/><ItemImage id="gregtech:gt.blockmachines:9506"/>
- 52 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 27 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 19 個 <ItemLink id="miscutils:blockFrameGtOctiron"/><ItemImage id="miscutils:blockFrameGtOctiron"/>
- 10 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>
- 1+ 個輸入倉（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>

| 電路基板 | 浸洗液 |
| --------------- | --------------- |
| 精英（晶體） | 三氯化鐵 |
| 濕件 | 生長催化培養基 |
| 生物 | 無菌生物催化培養基 |
| 光學 | 稜晶酸 |

----------

| 浸洗液存量 | +含雜度 | 最大處理量 |
| --------------- | --------------- | --------------- |
| 500,000L | 每 1k 物品 +0.056% | 1,786,000 物品 |
| 750,000L | 每 1k 物品 +0.021% | 4,872,000 物品 |
| 1,000,000L | 每 1k 物品 +0.010% | 10,000,000 物品 |

----------


| 含雜度 | EU/t |
| -------------- | --------------- |
| 0-15% | 70% + (2 x 含雜度%) |
| 15-65% | 100% |
| 65-100% | 100% + (2 x 含雜度%) |

## 封裝卷繞器 <ItemImage id="gregtech:gt.blockmachines:9513"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9513" />
</GameScene>

<Color id="GREEN">封裝卷繞器</Color> 用於處理板材與框架箱類 CC。它是最難做過濾與路由的模組之一，因為大多數配方都有多個輸入，而且產物往往還會被送往多個不同位置。所有電路線都必需這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9513"/><ItemImage id="gregtech:gt.blockmachines:9513"/>
- 47 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 40 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 32 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 32 個 <ItemLink id="gregtech:gt.blockframes:391"/><ItemImage id="gregtech:gt.blockframes:391"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>

## 超導分離器 <ItemImage id="gregtech:gt.blockmachines:9511"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9511" />
</GameScene>
<Color id="GREEN">超導分離器</Color> 用於處理超導體類 CC，工作時會額外消耗 1,000 L/s 的超級冷卻劑。皮米/量子電路線不需要這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9511"/><ItemImage id="gregtech:gt.blockmachines:9511"/>
- 40 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 29 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 24 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 16 個 <ItemLink id="gregtech:gt.blockcasings.cyclotron_coils:8"/><ItemImage id="gregtech:gt.blockcasings.cyclotron_coils:8"/>
- 6 個 <ItemLink id="gregtech:gt.blockcasings.cyclotron_coils:7"/><ItemImage id="gregtech:gt.blockcasings.cyclotron_coils:7"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>
- 1+ 個輸入倉（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>

## 蝕刻陣列 <ItemImage id="gregtech:gt.blockmachines:9507"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9507" />
</GameScene>
<Color id="GREEN">蝕刻陣列</Color> 會在自身的雷射源倉支援下處理晶體類 CC。若 <Color id="GREEN">NAC</Color> 已完全校準到晶體電路，那麼該模組的耗電會除以雷射源倉電流的 $$\log_4(\text{安培數}/256)$$，而配方時長則會再除以 $$\text{電壓等級} - 9$$。光學及皮米/量子電路線不需要這個模組。
<br clear="all"/>

| 電流 | EU/t |
| --------------- | --------------- |
| 256 | 100% |
| 1,024 | 50.0% |
| 4,096 | 33.3% |
| 16,384 | 25.0% |
| 65,536 | 20.0% |
| 262,144 | 16.7% |
| 1,048,576 | 14.3% |
| 4,194,304 | 12.5% |
| 16,777,216 | 11.1% |

| 電壓 | 時長 |
| --------------- | --------------- |
| UEV | 100% |
| UIV | 50% |
| UMV | 33% |
| UXV | 25% |


### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9507"/><ItemImage id="gregtech:gt.blockmachines:9507"/>
- 28 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 24 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 17 個 <ItemLink id="gregtech:gt.blockframes:582"/><ItemImage id="gregtech:gt.blockframes:582"/>
- 13 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 9 個 <ItemLink id="gtnhlanth:casing.shielded_accelerator"/><ItemImage id="gtnhlanth:casing.shielded_accelerator"/>
- 4 個 <ItemLink id="gregtech:gt.blockglass1:3"/><ItemImage id="gregtech:gt.blockglass1:3"/>
- 1 個雷射源倉 <ItemImage id="gregtech:gt.blockmachines:15230"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>

## 生物調諧器 <ItemImage id="gregtech:gt.blockmachines:9514"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9514" />
</GameScene>
<Color id="GREEN">生物調諧器</Color> 用於處理活性生物類 CC。若 <Color id="GREEN">NAC</Color> 完全校準為濕件電路，它就不再消耗生長催化培養基；若完全校準為生物電路，則連無菌生物催化培養基也一併免耗。晶體、光學和皮米/量子電路線都不需要這個模組。
<br clear="all"/>

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9514"/><ItemImage id="gregtech:gt.blockmachines:9514"/>
- 37 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 36 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 36 個 <ItemLink id="gregtech:gt.blockframes:329"/><ItemImage id="gregtech:gt.blockframes:329"/>
- 20 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>
- 1+ 個輸入倉（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>

## 光學組織器 <ItemImage id="gregtech:gt.blockmachines:9512"/>
<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:9512" />
</GameScene>
<Color id="GREEN">光學組織器</Color> 會利用兩種 3-8 級之間的淨化水來處理光學類 CC。每種淨化水都會給模組帶來額外增益，如下表所示。相同類型的效果彼此可疊乘；而在完全校準為光學電路的 <Color id="GREEN">NAC</Color> 中，所有已有的淨化水增益都會再計算一次。晶體、濕件、生物以及皮米/量子電路線都不需要這個模組。

| 水等級 | 消耗 | 增益 |
| --------------- | --------------- | --------------- |
| 3 級 | 1,000 L/s | x0.8 水消耗 |
| 4 級 | 800 L/s | x0.6 水消耗 |
| 5 級 | 800 L/s | x0.9 配方時長 |
| 6 級 | 600 L/s | x0.7 配方時長 |
| 7 級 | 600 L/s | x0.9 EU 消耗 |
| 8 級 | 400 L/s | x0.7 EU 消耗 |

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:9512"/><ItemImage id="gregtech:gt.blockmachines:9512"/>
- 55 個 <ItemLink id="gregtech:gt.blockcasings12:2"/><ItemImage id="gregtech:gt.blockcasings12:2"/>
- 49 個 <ItemLink id="gregtech:gt.blockcasings12:1"/><ItemImage id="gregtech:gt.blockcasings12:1"/>
- 48 個 <ItemLink id="gregtech:gt.blockframes:976"/><ItemImage id="gregtech:gt.blockframes:976"/>
- 40 個 <ItemLink id="gregtech:gt.blockglass1:8"/><ItemImage id="gregtech:gt.blockglass1:8"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9501"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9501"/>
- 0+ 個 <ItemLink id="gregtech:gt.blockmachines:9502"/>（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:9502"/>
- 1+ 個輸入倉（任意底部介面機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
----------
## 校準：
<Color id="GREEN">NAC</Color> 會記錄在 <Color id="GREEN">奈米晶片組裝矩陣（NAM）</Color> 中製作的每一塊電路，並統計最近 100,000 塊電路中各電路類型所佔的頻率。電路歷史只會每生產 1,000 塊後更新一次，而且總是先覆蓋最舊的資料。你可以在控制器介面中檢視當前歷史與下一批 1,000 塊電路的進度。

當某一種電路的佔比達到足夠高時，<Color id="GREEN">NAC</Color> 就會校準到該電路線，並獲得下表所示的最多三層疊加加成。任意時刻只能有一種校準生效，而且更高階段的校準總會壓過更低階段。每一級校準都會給機器名稱加上獨特字首，便於你在控制器介面中快速識別當前啟用的是哪一種。通常建議每條電路線單獨建一臺 <Color id="GREEN">NAC</Color>，這樣最容易吃滿對應的校準收益。

由於不同電路線的最佳校準策略差異很大，這裡不再逐一展開。想看更完整的案例與佈局，請直接參考 [NAC Wiki 頁面](https://wiki.gtnewhorizons.com/wiki/Nanochip_Assembly_Complex)。