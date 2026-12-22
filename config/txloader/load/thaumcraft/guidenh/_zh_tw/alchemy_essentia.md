---
item_ids:
  - Thaumcraft:blockMetalDevice:0
  - Thaumcraft:blockStoneDevice:0
  - Thaumcraft:blockMetalDevice:1
navigation:
  title: Alchemy and Essentia
  parent: ./index.md
  icon: 'Thaumcraft:blockMetalDevice:0'
  position: 60
---

# 鍊金與源質

<Column width="600" align="center" gap="8">

<Column width="300" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/thaumcraft_logo.png" x="50" y="132" width="2078" height="445" displayWidth="300" wrap="inline" title="Thaumcraft" />
</Column>

**鍊金**利用材料中的要素進行轉化，製作魔法材料、燃料和各種研究所需物品。<br>
隨著注魔與魔法裝置展開，這些要素還可以提煉為<Color color="#B7A0D6">源質</Color>，建立能夠儲存、分流和按需供給的生產系統。

在 GTNH 中，鍊金也參與科技材料的加工。嬗變、鍊金複製等研究提供了材料轉換配方，而魔法裝置和附屬模組又擴大了源質的用途。<br>
具體配方可以結合 NEI 與魔導手冊查詢。

## 坩堝與鍊金配方

<ItemLink id="Thaumcraft:blockMetalDevice:0" showIcon="left" />是基礎鍊金設施，由放置的煉藥鍋使用法杖轉化而成。<br>
它容納 1000 mB 水，下方需要持續熱源；水沸騰並出現氣泡後，便可以分解材料和執行配方。<br>
水可以由流體管道補充，熱源可使用火、岩漿或<ItemLink id="Thaumcraft:ItemResource:1" showIcon="left" />等。

投入的材料會提供自身所含的要素。當坩堝內已有配方所需的要素，投入對應**催化物**就會消耗這些要素並生成產物。<br>
催化物的判定受研究和配方條件影響；無法執行配方時，具有要素的催化物也可能被溶解。

- <ItemLink id="Thaumcraft:ItemResource:1" showIcon="left" />可用於照明，也能為坩堝和鍊金塔提供熱源。
- <ItemLink id="Thaumcraft:ItemResource:0" showIcon="left" />是鍊金燃料，還可以加快鍊金爐的源質分餾。
- <ItemLink id="Thaumcraft:ItemResource:2" showIcon="left" />、平衡碎片及其他鍊金材料，廣泛用於後續裝置和魔法物品。

每次成功執行坩堝配方消耗 50 mB 水。配方消耗後剩餘的要素會留在坩堝中，可繼續參與其他配方。<br>
穿戴<ItemLink id="Thaumcraft:ItemGoggles" showIcon="left" />能夠檢視其種類和數量。

GTNH啟用了整疊催化物的缺水處理修復，水耗盡後會中止繼續合成。批次投料仍需留意要素餘量與研究條件，避免催化物被分解。

## 剩餘要素與咒波

坩堝內的要素會隨時間降解。每次降解會把複合要素變為它的一種組成要素，元始要素則會消失；<br>

過程中可能產生<Color color="#B7A0D6">咒波(Flux)</Color>。

坩堝中的要素總量超過 100 點時，會出現更頻繁的損耗與咒波外溢。
GTNH 還對超過 200 點的儲量啟用了額外分解，分解規模隨過量程度增長。<br>
大量製作同一種物品時，神秘鍊金塔更便於控制用量。

原料選擇可以結合相鄰配方的需求，將附帶要素用於下一種產物。投料數量則應按計劃製作的批次數計算，減少長時間留在坩堝中的殘餘。

> [!WARNING]
> 使用法杖潛行右鍵坩堝會清空其中的水和要素，並釋放咒波。大量過剩要素的降解和排空都可能汙染周圍環境，鍊金區應留出處理咒波的空間。

<ItemLink id="Thaumcraft:blockStoneDevice:14" showIcon="left" />能夠清理附近的咒波瓦斯與黏漿，需要風要素的魔力供給，並可回收部分源質。<br>
已經擴散的腐化還需要相應的淨化設施處理。

## 神秘鍊金塔

完成**自動鍊金**研究後，由一個坩堝和兩個<ItemLink id="Thaumcraft:blockMetalDevice:9" showIcon="left" />組成的結構，可用法杖啟用為鍊金塔。<br>
它適合重複製作鍊金材料，使用外部源質並按配方抽取所需數量。

- **工作條件**：下方仍需熱源，無需添水。
- **配方選擇**：催化物放入後，介面列出相關配方，可選擇已經解鎖的目標。
- **源質供給**：透過可連接的介面接入管道或源質供應器，按當前配方需求取得源質。
- **產物輸出**：從正面上層的小口輸出，出口前的容器可以直接接收產物。
- **配方記憶**：預設保留一個活動配方，每個<ItemLink id="Thaumcraft:blockMetalDevice:12" showIcon="left" />增加兩個可保留的配方。

鍊金塔便於將催化物投料、源質供應和產物回收分別接入物流系統。多個產物共用催化物時，應留意當前啟用的配方，尤其是接入自動合成後。

## 源質蒸餾

<ItemLink id="Thaumcraft:blockStoneDevice:0" showIcon="left" />把物品分解為源質，上方的<ItemLink id="Thaumcraft:blockMetalDevice:1" showIcon="left" />再將這些源質按要素分離。單臺鍊金爐上方最多疊放五個蒸餾器。

- **鍊金爐快取**：共 50 點，可以同時包含多種要素。
- **蒸餾器快取**：每個 32 點，同一時刻容納一種源質。
- **原料輸入**：從鍊金爐側面送入待分解物品。
- **燃料輸入**：從底面送入固體燃料；源動之焰可以提高分餾速度。

物品所含的要素越多，分解所需時間越長。如果單件物品的要素總量超過鍊金爐當前剩餘快取，爐子便無法繼續加工。<br>
蒸餾器中未取出的源質也會逐漸阻塞輸出，因此持續生產需要配套的源質回收。

手持源質罐子右鍵蒸餾器，可以取出與罐中類型相容的源質。<br>
使用<ItemLink id="Thaumcraft:ItemEssence:0" showIcon="left" />則每次取出 8 點，蒸餾器內不足 8 點時無法裝瓶。<br>
自動回收可使用管道、鍊金傀儡或魔法 AE 的源質輸入匯流排。

## 源質原料的選擇

NEI 的要素來源頁面可以幫助尋找原料。選擇時可同時考慮要素產量、附帶產物、獲取成本和持續生產能力。

- **主要需求**：比較每件原料提供的目標要素數量，以及鍊金爐處理它所需的時間。
- **附帶要素**：為同一原料帶來的其他源質準備儲存或去向。某種附帶源質裝滿後，也可能讓整條生產線停下。
- **穩定來源**：農場、樹場、刷怪產物和已有加工線的副產物，適合接入持續蒸餾。
- **加工形態**：同一種材料的不同物品形態可能擁有不同要素組成，可結合現有加工能力選擇原料。

需要<Color color="#B7A0D6">魔法(Praecantatio)</Color>、金屬(Metallum)或生命(Victus)等源質時，可以先按要素尋找候選原料，再比較它們的整體產出。源質系統建立後，保留常用原料的獨立供料入口，會更方便補充指定庫存。

## 罐子、標籤與安瓿

<ItemLink id="Thaumcraft:blockJar:0" showIcon="left" />容納一種源質，容量為 64 點，打破後會保留內容。罐子適合搬運、為裝置備料和建立規模較小的分類儲存區。

<ItemLink id="Thaumcraft:ItemResource:13" showIcon="left" />將罐子鎖定為指定要素，空罐子也可以使用已綁定要素的標籤。貼標籤還會影響管道系統的吸力優先順序：

- 普通未貼標籤的罐子吸力為 32.
- 普通標籤罐在未裝滿時吸力為 64，裝滿後停止吸取。
- <ItemLink id="Thaumcraft:blockJar:3" showIcon="left" />裝滿後仍會接收並銷毀多餘源質。有標籤且未滿時吸力為 48，滿後降為 32.

虛空罐子適合為長期過量的副產源質提供去向。在管網中，普通標籤罐通常會優先補滿；在 AE 儲存系統中，則需要配置儲存匯流排的優先順序與虛空罐使用選項。

玻璃安瓿和要素安瓿以 8 點為一份，便於攜帶、轉移少量源質，也用於部分配方和標籤綁定。

> [!WARNING]
> 空手潛行右鍵罐子或蒸餾器會清空其中的源質。對罐子標籤所在的一面操作可以取下標籤，點選其他面則可能排空罐子。虛空罐子接收的超量源質也會永久消失。

## 源質管道與吸力

<ItemLink id="Thaumcraft:blockTube:0" showIcon="left" />透過<Color color="#B7A0D6">吸力(Suction)</Color>決定源質的流向。接收裝置的吸力沿管道向來源傳播，普通管道每經過一段便減少 1 點；源質向吸力更高、類型相容的接收端移動。

每段普通管道同一時刻只能容納一種源質，也只響應一個吸力類型。<br>
多個不同要素的標籤罐共用管線時，它們的請求會互相影響，可能造成停流或排氣。過濾與閥門可以限制請求傳播，讓各個分支按計劃工作。

常用的分流和控制部件包括：

- <ItemLink id="Thaumcraft:blockTube:3" showIcon="left" />：貼上標籤後，只允許指定源質通過。
- <ItemLink id="Thaumcraft:blockTube:1" showIcon="left" />：可手動或由紅石控制開閉，用於隔離暫時不用的分支。
- <ItemLink id="Thaumcraft:blockTube:6" showIcon="left" />：限制傳輸方向，適合防止支路迴流。
- <ItemLink id="Thaumcraft:blockTube:5" showIcon="left" />：將傳播的吸力減半，用於調整分支之間的競爭。
- <ItemLink id="Thaumcraft:blockTube:4" showIcon="left" />：暫存合計 8 點源質，可同時包含多種類型；預設吸力較低，安裝奧術風箱可提高吸力。

<ItemLink id="Thaumcraft:ItemResonator" showIcon="left" />能夠讀取裝置或管道中的源質類型、數量和吸力。<br>
排查停流時，可以沿來源、管道和接收端檢查，找出吸力中斷或要素請求衝突的位置。

單一要素的專用線路較容易穩定執行。多種源質共享系統時，可以使用快取器和受控分支，或將主要儲存與分發交給魔法 AE.

## 離心分解與其他運輸方式

<ItemLink id="Thaumcraft:blockTube:2" showIcon="left" />從下方接收複合源質，從上方輸出它的一種組成源質。<br>
每消耗 1 點複合源質，隨機得到 1 點組成源質，輸出可能仍屬於複合要素。

這使已有的複合源質能夠用於補充更基礎的要素。上方可以接源質快取器，再為兩種可能產物分流；連續分解則需要多級裝置和相應的輸出管理。

- **鍊金傀儡**：在源質來源與罐子間搬運，可用於分散放置的儲存區。工作範圍、綁定和升級可結合傀儡研究檢視。
- <ItemLink id="Thaumcraft:blockMirror:6" showIcon="left" />：成對連接後，為注魔矩陣等採用範圍抽取的裝置提供遠處源質。
- <ItemLink id="Thaumcraft:blockTube:7" showIcon="left" />：將源質凝聚為要素源質水晶，便於按物品形式儲運。

## 魔法 AE 與源質自動合成

Thaumic Energistics 將源質存入 ME 網路，使用**源質儲存元件**與**源質終端**管理庫存。其常用介面包括：

- **源質輸入匯流排**：將蒸餾器、罐子等裝置中的源質匯入網路。
- **源質輸出匯流排**：按配置的類型向外部裝置或容器提供源質。
- **源質儲存匯流排**：將外部源質容器納入網路庫存，可為已有罐子儲存區接入統一管理。
- <ItemLink id="thaumicenergistics:thaumicenergistics.block.essentia.provider" showIcon="left" />：與源質管道介面協作，可接入鍊金塔等裝置，讓其從網路取得所需源質；也能從相鄰來源回收源質，自身吸力為 8.
- <ItemLink id="thaumicenergistics:thaumicenergistics.block.infusion.provider" showIcon="left" />：為注魔矩陣等採用範圍抽取的裝置提供網路中的源質。

<ItemLink id="thaumicenergistics:thaumicenergistics.block.distillation.encoder" showIcon="left" />可以把物品蒸餾寫成源質自動合成樣板。<br>
編碼時使用實際物品和它的要素資訊，選取需要的源質產出，再將樣板交給 ME 自動合成系統。<br>
蒸餾線負責接收原料並將提煉結果回收到網路。

這樣可以按缺少的源質下單生產。同一原料的附帶源質仍需回收，尤其是持續補充某一種常用源質時，應為長期累積的副產物安排儲存或排出。

虛空罐子接入源質儲存匯流排時，需要在匯流排介面啟用相應選項，並設定較低優先順序，讓正常儲存優先接收源質。

## 提高源質產能

源質需求擴大後，可以逐步更換提煉裝置，沿用已有的儲存和分發系統：

- <ItemLink id="thaumicbases:advAlchFurnace" showIcon="left" />：普通鍊金爐的強化選擇，熔鍊更快，仍透過上方的奧術蒸餾器輸出源質，可配合風箱使用。
- <ItemLink id="Thaumcraft:blockAlchemyFurnace" showIcon="left" />：需要元始珍珠相關研究，擁有 500 點源質快取，透過火、混沌和水的釐魔供能。<br>
原料從頂部爐口投入，底部介面輸出源質；安裝鍊金格柵後便於使用物品物流投料。
- **大型源質冶煉廠**：GT 提供的大規模提煉裝置，需要電力與釐魔，使用源質輸出倉或 ME 源質輸出倉接入後續系統。結構和擴散單元會影響加工能力。

提高提煉速度時，還要檢查蒸餾器和源質介面的輸出能力。源質長時間留在提煉裝置的快取中，通常需要先處理輸出與儲存問題。

荒古鍊金爐的火要素供能用於維持爐溫，空閒時也會消耗；混沌與水則用於提煉過程。<br>
釐魔網路的來源、連接和輸出可參閱[法杖、Vis 與節點](./wands_vis_nodes.md)。

## 常見問題

- **坩堝投料後沒有產物**：檢查水是否沸騰、研究是否完成、催化物是否匹配，以及配方要素是否已經降解。
- **催化物被溶解**：核對剩餘要素和研究條件，批次製作時注意用水與實際完成次數。
- **鍊金爐停止加工**：檢查燃料、剩餘快取和蒸餾器中的源質是否已經取走。單件原料的要素總量也可能超過剩餘快取。
- **某種源質一直不流動**：用源質諧振器檢視吸力和類型，檢查標籤、過濾管道、閥門與分支競爭。
- **鍊金塔有催化物卻不工作**：檢查熱源、當前啟用的配方及每種源質的供給路徑。
- **源質產線週期性停機**：檢查副產源質是否裝滿，以及網路中的源質儲存空間和介面輸出速度。
- **AE 中已有源質，裝置仍缺料**：檢查所用介面是否適合目標裝置，以及網路供電、頻道和配置。

</Column>