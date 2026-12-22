---
item_ids:
  - Automagy:blockTally
  - Automagy:blockThirstyTank
  - Thaumcraft:blockMirror:0
navigation:
  title: Magic Automation
  parent: ./index.md
  icon: 'Automagy:blockTally'
  position: 40
---

# 魔法自動化

<Column width="600" align="center" gap="8">

<Column width="300" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/thaumcraft_logo.png" x="50" y="132" width="2078" height="445" displayWidth="300" wrap="inline" title="Thaumcraft" />
</Column>

神秘時代與**自動化魔法(Automagy)**提供了物品收集、庫存檢測、遠距離運輸和流體供給等設施。<br>
它們可以接入已有的管道、ME 網路與紅石控制，用於處理生產系統中的特定環節。

這些裝置的用途主要集中在<Color color="#B7A0D6">收集與分流、庫存條件、空間傳輸和生產輔助</Color>。

## 物品收集與分流

**掉落物收集**

<ItemLink id="Thaumcraft:blockChestHungry" showIcon="left" />能夠吞入接觸到它的掉落物。放在裝置拋出物品的位置，可以將產物收進容器，再由已有物流輸出。

**鄰接容器取物**

<ItemLink id="Automagy:blockGreedyChest" showIcon="left" />會關注相鄰容器中新加入的物品，並按配置將其中一部分轉入自身。<br>
預設分取比例為 50%,可以用法杖開啟設定，選擇取物方向與工作方式。

- **按比例分流**：從鄰接容器的輸入中取得指定份額，可用於將同一來源分配到不同用途。
- **維持庫存**：圍繞設定數量取物，適合為支線保留固定儲量。
- **取得超量部分**：讓鄰接容器保留所需庫存，將超過閾值的部分收走。
- **限定物品**：配合<ItemLink id="Automagy:enchantedPaper:1" showIcon="left" />或<ItemLink id="Automagy:enchantedPaper:2" showIcon="left" />，篩選參與分流的物品。

貪婪箱子不會從它正下方的漏斗取物；兩個貪婪箱子之間的取物還受各自方向設定影響。<br>
用於機器配方快取時，應先設定方向和篩選範圍，避免合成需要的材料被分流。

**保留物品樣本**

<ItemLink id="Automagy:blockTenaciousChest" showIcon="left" />會為各類物品保留樣本，阻止遵循其抽取規則的自動化將這些物品全部取走。<br>
它會嘗試把一個物品分成獨立的一組，供其餘庫存繼續輸出；玩家仍可以手動取出保留物。

這種容器適合留存種子、樹苗或分類樣本。配置後可以讓物流持續輸出多餘庫存，同時保留恢復生產或識別物品所需要的樣本。

## 魔鏡與遠距離物流

<ItemLink id="Thaumcraft:blockMirror:0" showIcon="left" />成對連接後，可以在遠處乃至不同維度之間傳遞物品。物品可以投入鏡面，也可以由物流送入；另一端需要安排容器或物品收集設施承接輸出。

普通魔鏡只能成對連接。拆下後會保留之前的配對資訊，也可以重新綁定新的目標；移動鏡面後，應檢查實際接收位置與回收設施。

大量連續運輸會給鏡面累積壓力，降低輸出速度。壓力會隨時間消退，秩序源質也能幫助消除壓力。<br>
多處產線共用回收點時，需要同時考慮鏡面的吞吐和接收端的處理能力。

**外出寄回物品**

<ItemLink id="Thaumcraft:HandMirror" showIcon="left" />可以隨身攜帶，綁定固定魔鏡後，透過它的介面將物品寄回目標位置。<br>
適合探索、採集和搬運時向基地傳送物品；基地一端可以使用已有的回收與分類系統接收。

**多處來源彙集**

<ItemLink id="Automagy:blockMirrorAlt:0" showIcon="left" />是只接收輸入的鏡面裝置。使用<ItemLink id="Automagy:crystalEye" showIcon="left" />指定一面已經配對的魔鏡，它便能接入對應的鏡面運輸通道。

多個聚合魔境可以將不同地點的物品送往共同的回收點，適合分散的農場、加工裝置與遠處採集點。目標魔鏡需要保持有效的配對關係，輸出端也需要持續回收物品。

> [!WARNING]
> 魔鏡出口可能產生掉落物。接收端的收集設施、容量與輸出速度應覆蓋實際吞吐，避免物品長時間留在地面並消失。將貴重材料交給鏡面物流前，應確認對應的接收位置。

## 庫存檢測與自動控制

**按物品數量發出訊號**

<ItemLink id="Automagy:blockTally" showIcon="left" />讀取目標容器中的物品，根據符文白名單或黑名單設定的條件輸出紅石訊號。它朝向被檢查的容器，訊號從相反方向輸出。

可以將計數結果接入生產裝置的紅石控制，用於庫存不足時補充、達到目標數量後停機，或在某類材料備齊後觸發後續裝置。

計數盒還可以安裝透鏡來改變檢測物件：

- <ItemLink id="Automagy:tallyLens:1" showIcon="left" />：檢測目標位置的零散掉落物，可用於檢查回收點是否積壓。
- <ItemLink id="Automagy:tallyLens:2" showIcon="left" />：根據目標方塊可能產生的掉落物進行判定，包括普通掉落與精準採集結果，可將指定方塊的出現作為觸發條件。

**遠端讀取容器**

<ItemLink id="Automagy:blockRemoteComparator" showIcon="left" />透過水晶之眼綁定目標，在距離目標 20 格以內讀取容器或相容方塊的比較器狀態。這樣可以將檢測裝置放在控制線路附近，為容器側面保留物流介面。

遠端比較器放在計數盒上方時，可以把遠處容器的物品資訊交給計數盒判斷。計數盒與遠端比較器還可以接力讀取目標，用於把庫存條件傳到更遠的控制位置。

**檢測生物數量**

<ItemLink id="Automagy:blockEntitySignal" showIcon="left" />檢測範圍內指定類型的實體，數量會影響訊號強度。<br>
配合<ItemLink id="Automagy:crystalEntityEye" showIcon="left" />選擇目標後，可以按成年或幼年動物篩選，適合控制繁殖、屠宰或其他需要判斷生物數量的設施。

最大檢測區域為 11×11×11.裝置周圍的實心方塊會改變檢測方向與區域：遮住一面會限制該方向並將範圍向對面延伸；玻璃、水等方塊不會按同樣方式遮擋檢測。<br>
佈置在圈舍附近時，應結合牆壁位置檢查覆蓋區域。

**定時觸發**

<ItemLink id="Automagy:blockHourglassMagic" showIcon="left" />提供可重複的計時與紅石輸出。<br>
它可以配置計時結束時的脈衝、計時期間的持續訊號、交替輸出和短暫斷電等模式，也可以根據輸入訊號啟動、重置或停止計時。

魔法沙漏適合為間歇供料、週期性收集或裝置觸發提供節拍。使用法杖調整時間與模式後，可以和庫存條件共同決定何時允許裝置工作。

**紅晶線路**

<ItemLink id="Automagy:blockRedcrystal" showIcon="left" />可以安裝在方塊的不同表面，並沿邊角連接。法杖用於調整它與相鄰紅晶的連接，便於在緊湊的裝置周圍佈置控制線路。

- <ItemLink id="Automagy:blockRedcrystalAmp" showIcon="left" />：把接收到的訊號增幅後定向輸出。
- <ItemLink id="Automagy:blockRedcrystalDim" showIcon="left" />：限制輸出訊號的最高強度。
- <ItemLink id="Automagy:blockRedcrystalDense" showIcon="left" />：只允許達到設定最低強度的訊號通過。
- <ItemLink id="Automagy:blockRedcrystalRes" showIcon="left" />：兩端相向佈置時，可以沿直線隔空傳遞訊號，距離最多 15 格。
- <ItemLink id="Automagy:blockRedcrystalMerc" showIcon="left" />：藉助配對魔鏡傳遞紅石訊號。兩端分別綁定對應的鏡面，並放在所綁定鏡面 8 格以內。

墨丘利紅晶可以把接收端的庫存條件傳回遠處產線，讓鏡面物流的供料與回收形成聯動。

## 流體收集與供給

<ItemLink id="Automagy:blockThirstyTank" showIcon="left" />預設容量為 16,000 mB,用於收集與儲存一種流體，也能連接流體管道。它可以吸取與自身相連、能夠用桶收取的液體，並沿同種液體的連通區域尋找來源。

GTNH 的預設配置保留鄰接水源，因此儲罐靠著水源可以持續取水；當前配置也允許露天儲罐在雨天收集水。使用其他流體時，應結合液池的連通狀態安排位置。

**用符石擴充功能**

渴飲儲罐的六個面各能安裝一個符石。符石所在的面會影響定向功能；容量、速度和銷毀等效果則可結合實際需求配置。

- <ItemLink id="Automagy:glyph:3" showIcon="left" />：向該面所指的容器輸出流體。
- <ItemLink id="Automagy:glyph:4" showIcon="left" />：從該面所指的容器取得流體。
- <ItemLink id="Automagy:glyph:5" showIcon="left" />：只在收到紅石訊號時進行主動吸取。
- <ItemLink id="Automagy:glyph:6" showIcon="left" />：保留部分流體，防止儲罐被完全抽空。
- <ItemLink id="Automagy:glyph:7" showIcon="left" />：加快取入流體的頻率，多個同類符石可以進一步提高速度。
- <ItemLink id="Automagy:glyph:8" showIcon="left" />：每個增加 16,000 mB 容量。

虹吸與嫉妒符石適合在鄰接容器之間供給流體；節制符石可以接入庫存檢測或生產裝置的控制訊號。需要保持固定流體類型時，貯存符石可以留下用於鎖定類型的餘量。

> [!WARNING]
> <ItemLink id="Automagy:glyph:1" showIcon="left" />會接收並銷毀超出容量的流體，<ItemLink id="Automagy:glyph:2" showIcon="left" />則持續銷毀儲罐內的流體。配置流體回收或副產物去向時，應確認需要保留的流體不會進入這些銷毀用途的儲罐。

**自動汲奶**

安裝<ItemLink id="Automagy:glyph:9" showIcon="left" />後，儲罐會朝符石所指方向尋找牛並取得奶，同時停止原有的周圍液體吸取。牛的位置需要落在相應的檢測區域內，儲罐還應有空間接收產物並配置輸出。

NH 中每頭牛的汲奶冷卻為 2000 遊戲刻，按正常速度約為 100 秒。冷卻記錄在牛身上，多個儲罐共用同一頭牛也受這個限制。狂飲符石可以提高搜尋頻率，持續產量還取決於能夠輪流汲奶的牛的數量。

## 生產輔助設施

**作物催生**

<ItemLink id="Thaumcraft:blockMetalDevice:8" showIcon="left" />使用草木(Herba)源質，為有效光照範圍內的植物提供生長加速。它適合輔助小麥、胡蘿蔔、馬鈴薯等普通作物的農場，收穫與產物回收可以沿用已有裝置。

佈置時需要讓燈光覆蓋實際種植區域，並持續供應 Herba.

**動物繁殖**

<ItemLink id="Thaumcraft:blockMetalDevice:13" showIcon="left" />消耗生命(Victus)源質，讓範圍內符合條件的動物進入繁殖狀態。同類動物達到 8 只或更多時，燈會停止促使這一類動物繁殖。

它可以與生物感應器和現有的動物收穫裝置配合，讓繁殖、數量控制和產物處理各自承擔一個環節。範圍內幼年動物同樣會影響數量限制，圈舍佈局與後續處理速度會影響持續生產。

**定向採掘**

<ItemLink id="Thaumcraft:blockWoodenDevice:5" showIcon="left" />安裝在<ItemLink id="Thaumcraft:blockWoodenDevice:4" showIcon="left" />的上方或下方，裝入<ItemLink id="Thaumcraft:FocusExcavation" showIcon="left" />與鎬後，可以由紅石控制沿指定方向挖掘。

採掘核心與鎬的附魔會影響工作表現，鎬的耐久則關係到能夠持續工作的時間。產物從基座的輸出口排出，也可以進入對應位置的容器；改變方向後，需要重新檢查挖掘路線與輸出位置。

混沌(Perditio)源質或相應釐魔可以提高鑽探速度。使用時可以圍繞需要開採的區域安排方向、工具和回收設施，釐魔供給則接入已有節點網路。

### 傀儡的補充用途

傀儡可以補充裝置之間的搬運、收穫與物品互動。工作由安裝的核心決定，使用<ItemLink id="Thaumcraft:GolemBell" showIcon="left" />綁定容器、位置和工作目標。

- **鍊金核心**用於在蒸餾器、罐子和相容裝置之間搬運源質。
- **收穫核心**處理相容的成熟作物，配合相應升級補種，掉落物再由收集設施接走。
- **使用核心**可以持物品或空手模擬點選操作，適用於支援這類互動的目標。

需要使用傀儡時，按工作要求選擇核心、材質與升級，並為它保留通往目標的路徑。裝置已經承擔收集、分流和庫存控制後，可以只在剩餘的互動環節安排傀儡。

</Column>