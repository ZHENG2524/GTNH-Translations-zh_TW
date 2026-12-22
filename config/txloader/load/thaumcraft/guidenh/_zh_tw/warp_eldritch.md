---
item_ids:
  - Thaumcraft:ItemEldritchObject:0
  - Thaumcraft:ItemEldritchObject:2
  - Thaumcraft:ItemEldritchObject:3
  - Thaumcraft:ItemSanityChecker
  - Thaumcraft:ItemSanitySoap
  - Thaumcraft:ItemBathSalts
  - WarpTheory:item.warptheory.paper
  - WarpTheory:item.warptheory.cleanser
navigation:
  title: Warp and Eldritch Knowledge
  parent: ./index.md
  icon: 'Thaumcraft:ItemEldritchObject:0'
  position: 30
---

# 扭曲與邪術

<Column width="600" align="center" gap="8">

<Column width="300" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/thaumcraft_logo.png" x="50" y="132" width="2078" height="445" displayWidth="300" wrap="inline" title="Thaumcraft" />
</Column>

洞徹世界間最深邃秘密的學術。但往往會引人誤入歧途。<br>
深入禁忌研究，會逐漸積累<Color color="#B7A0D6">扭曲(Warp)</Color>。<br>
它帶來的耳語、幻覺與身體異變，也可能成為發現<Color color="#B7A0D6">邪術學</Color>的契機。

邪術學涉及虛空金屬、元始魔力與外域探索，並與荒古鍊金爐、元始杖芯及後續靈寶研究相聯絡。
GTNH 中的**神秘扭曲學(Warp Theory)**擴充了扭曲事件，也提供了處理永久扭曲的手段。

## 扭曲的來源與類型

魔導手冊中帶紫色禁忌知識提示的研究，是積累扭曲的重要來源。<br>
部分物品的合成、食物和魔法工具的使用也會增加扭曲；閱讀研究與物品提示時，可以留意相應標記。

| 類型 | 特性 | 處理方式 |
| --- | --- | --- |
| **臨時扭曲** | 會隨扭曲檢查逐漸消退 | 等待，或用祛邪肥皂等道具清除 |
| **黏性扭曲** | 不會自然消退，也稱一般扭曲 | 祛邪肥皂有機率減少；也可用附屬模組的淨化道具處理 |
| **永久扭曲** | 普通祛邪肥皂無法清除 | NH 可透過純淨淚水、淨化護身符等處理 |

帶有**扭曲屬性**的裝備也會增加事件判定時的扭曲。<br>
它來自當前穿戴或手持的物品，卸下相應裝備後便不再提供這部分數值；淨化道具不會消除裝備本身的屬性。

**檢視自身扭曲**

GTNH 的igi提供了直接檢視扭曲的方法，當然你也可以用以下方式查詢扭曲

- <ItemLink id="WarpTheory:item.warptheory.paper" showIcon="left" />：使用後在聊天欄顯示永久、黏性和臨時扭曲的具體數值，也會用變色、燃燒等反應提示危險程度。
- <ItemLink id="Thaumcraft:ItemSanityChecker" showIcon="left" />：手持時顯示扭曲條。深紫色為永久扭曲，淺紫色為黏性扭曲，粉色為臨時扭曲；合計 100 點時條形已滿，更高數值適合用試紙檢視。

## 扭曲事件與計時器

神秘時代自身的扭曲事件包括異常飢餓、畏光、模糊視野、魔力消耗增加，以及濃霧中的邪術守衛。部分耳語也會帶來研究點或新的發現。

- **法杖魔力被抽走**，影響隨後的合成與戰鬥。
- **背包物品換位或打亂**，以及隨機傳送、異常移動。
- **中毒、凋零、失明**等效果，或火蝠、敵對生物的出現。
- **倒計時爆炸、周圍方塊衰變與生成凋零**等會造成實際損失的事件。

事件由隨機判定觸發，能夠出現哪些事件還受扭曲強度、計時器和配置影響。<br>
下表列出 NH 預設配置中的部分事件門檻。用於選擇事件的**判定強度**由當前扭曲與計時器共同決定，還可被面甲等裝備降低。

| 判定強度門檻 | 新增的風險 |
| --- | --- |
| 50 | 抽走法杖中的 Vis |
| 125 | 背包物品換位 |
| 130 | 隨機傳送 |
| 150 | 打亂背包物品 |
| 160 | 倒計時爆炸 |
| 180 | 周圍方塊衰變 |
| 200 | 生成凋零 |

方塊衰變會影響可被該事件轉換的方塊、植物與樹葉；倒計時爆炸和凋零則可能進一步破壞周圍設施。<br>
積累扭曲時，玩家停留的位置也會決定這些事件造成的損失範圍。

**2.9 的事件衰減**

停止獲得新扭曲後，事件會逐漸減弱；計時器耗盡後，普通隨機事件會停止。<br>
**再次獲得扭曲會重新啟用計時器**，禁忌研究、相關合成或其他來源都可能使平靜重新結束。<br>
帶扭曲屬性的裝備會影響事件強度，但**不會重置計時器**。事件停止後，已有的黏性和永久扭曲仍然保留。

> [!WARNING]
> 高扭曲事件可能在玩家附近造成爆炸、破壞地形或生成凋零。大量取得扭曲、等待邪術啟示或使用有反衝的淨化道具時，應遠離重要機器、倉儲和其他玩家的設施。

## 扭曲守護與症狀處理

<Color color="#B7A0D6">扭曲守護(Warp Ward)</Color>可以在持續期間阻止普通扭曲事件。已有的扭曲數值會保留，適合在合成、探索或日常活動中壓制影響。

**淨化浴鹽與奧術水療**

<ItemLink id="Thaumcraft:ItemBathSalts" showIcon="left" />投入水中後會形成淨化之水，沐浴可取得扭曲守護。永久扭曲越高，保護時間越短。

<ItemLink id="Thaumcraft:blockStoneDevice:12" showIcon="left" />可以用水與淨化浴鹽補充上方區域的淨化之水，方便在基地中反覆取得保護。

植物魔法的<ItemLink id='Botania:brewFlask:0:{brewKey:"warpWard"}' showIcon="left" />也能提供扭曲守護，普通燒瓶中的這類藥劑每次可提供 10 分鐘保護。

<ItemLink id="WarpTheory:item.warptheory.portableshower" showIcon="left" />佩戴後會在扭曲守護消失時重新給予保護，適合長期使用帶扭曲屬性的裝備。

<ItemLink id="thaumicbases:rosehipSyrup" showIcon="left" />可降低模糊視野、異常飢餓、魔力耗竭等狀態的等級，最低等級時可以直接清除，也能處理一些普通負面藥水效果。

## 減少與清除扭曲

**祛邪肥皂**

<ItemLink id="Thaumcraft:ItemSanitySoap" showIcon="left" />使用完畢後清除全部臨時扭曲，並有機率減少 1 點黏性扭曲。

- 基礎成功率為 **33%**。
- 處於扭曲守護狀態時增加 **25 個百分點**。
- 身處淨化之水中時再增加 **25 個百分點**，兩項均滿足時為 **83%**。

肥皂需要持續使用到動作結束。批次處理黏性扭曲時，在淨化之水中使用更節省材料。

**神秘革命的肥皂**

神秘革命(Thaumic Insurgence)提供了進一步的淨化手段：

- <ItemLink id="thaumicinsurgence:item.ItemSanitySoapAlpha" showIcon="left" />(祛邪肥皂 α)：同樣清除臨時扭曲並有機率減少 1 點黏性扭曲，基礎成功率提高到 50%；配合扭曲守護與淨化之水可達到 100%.

- <ItemLink id="thaumicinsurgence:item.ItemSanitySoapBeta" showIcon="left" />：成功時將 **1 點永久扭曲轉為 2 點黏性扭曲**，再用普通肥皂或 α 肥皂清理。基礎成功率為 10%,扭曲守護與淨化之水各增加 15 個百分點；失敗時會增加 2 點臨時扭曲。

**汙穢淚水**

<ItemLink id="WarpTheory:item.warptheory.cleanserminor" showIcon="left" />在自身永久、黏性與臨時扭曲合計**至少 50 點**時，減少 5 點扭曲。<br>
扣除順序為臨時、黏性、永久，適合壓低較高的扭曲；數值降到門檻以下後便無法繼續用它清除。這項研究需要邪術揭諦與奧術石蕊試紙等前置。
**純淨淚水**

<ItemLink id="WarpTheory:item.warptheory.cleanser" showIcon="left" />能夠一次清除玩家積累的臨時、黏性和永久扭曲。<br>
由於其強力的效果，將其研究與邪術啟示錄、靈液等前置相連，材料要求也較高。

任務書的 **Purge Your Warp** 任務提供取得純淨淚水的另一條途徑，可以在尚未完成對應研究時檢視它的提交材料與獎勵。

> [!WARNING]
> 純淨淚水會按清除前的扭曲排入一連串反衝事件，**扭曲守護無法阻止這次反衝**。使用後應留在遠離基地的區域，等待集中出現的事件結束。

**淨化護身符**

<ItemLink id="WarpTheory:item.warptheory.amulet" showIcon="left" />佩戴後會週期性嘗試減少扭曲，能夠逐步處理永久扭曲，適合持續淨化。

淨化過程中仍會排入普通扭曲事件。處於扭曲守護時，這些事件會暫緩執行，保護結束後可能繼續出現；持續淨化時仍需要選擇合適的停留位置。

## 邪術研究的發現

邪術學的兩項啟示由神秘時代扭曲事件中的隨機判定取得，計算的是玩家的**永久扭曲與黏性扭曲之和**：

- **邪術揭諦(Eldritch Epiphany)**：合計**超過 25 點**時有機會解鎖，使魔導手冊出現邪術學分類，並開放虛空金屬、神智檢測儀等研究路線。
- **邪術啟示錄(Eldritch Revelation)**：合計**超過 50 點**時有機會解鎖，是開眼儀式與部分高階邪術研究的前置。

臨時扭曲和裝備附帶的扭曲不計入這兩個門檻。達到數值後還要等隨機判定，持續時間並不固定。

**扭曲守護會阻止這項判定**。如果長期佩戴行動式沐浴器或維持其他守護來源，需要在準備好應對事件的區域解除保護後等待。<br>
完成啟示後可以減少自身扭曲，已經解鎖的研究會保留。

## 血腥崇拜與開眼儀式

<Column width="240" align="right" wrap="square" alignItems="center" gap="4">

<GameScene interactive={true} width="240" height="280" showBackground={false} allowLayerSlider={false} gridButtonEnabled={false}>
  <ImportStructure src="/assets/structures/eldritch_obelisk.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

<Column width="120" align="center" gap="0">

普通的邪術方尖碑

</Column>

<GameScene interactive={true} width="240" height="280" showBackground={false} allowLayerSlider={false} gridButtonEnabled={false}>
  <ImportStructure src="/assets/structures/crimson_cult_obelisk.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

<Column width="120" align="center" gap="0">

血腥教徒的方尖碑

</Column>

</Column>

在野外探險中，你可能會發現兩種邪術方尖碑，血腥教徒的方尖碑附近可能遇到血腥教徒與血腥騎士，擊敗他們有機會獲得<ItemLink id="Thaumcraft:ItemEldritchObject:1" showIcon="left" />。<br>

掃描相關敵人有助於取得研究線索，手持書冊右鍵閱讀可解鎖**血腥崇拜(Crimson Cult)**.<br>
血腥騎士主要負責近戰，血腥教徒會使用遠端魔法。

(血腥教徒不會主動攻擊，你不擊殺全部血腥教徒可以源源不斷生成血腥騎士，大大增加了<ItemLink id="Thaumcraft:ItemEldritchObject:1" showIcon="left" />的獲取機率)

方尖碑周圍的儀式區域還可能出現邪術守衛，可將這裡視為取得血腥儀式書冊、邪術之眼與相關掃描的重要地點。

完成**血腥崇拜**與**邪術啟示錄**後，即可繼續研究**開眼儀式(Opening the Eye)**，取得通往外域的途徑。

儀式需要一座完整的野外邪術方尖碑(任意)，保留底部的邪術祭壇以及上方的兇險節點。<br>
祭壇中放入 **4 個<ItemLink id="Thaumcraft:ItemEldritchObject:0" showIcon="left" />**，再用法杖右鍵祭壇，即可開啟邪術傳送門。<br>
儀式以六種元始要素**各 100 Vis**為基礎需求，**可應用奧術合成的 Vis 減免。**

邪術之眼可以由邪術守衛掉落，也可以在完成開眼儀式研究後透過注魔製作。<br>
祭壇上方的節點參與開啟傳送門，裝瓶搬走或轉換節點會影響儀式。

魔像秘經(Gadomancy)提供了**虛空漫步者之門(Gate of the Voidwalkers)**，可以利用節點操縱儀與重定向核心建立人工入口。<br>
它同樣需要邪術之眼與法杖魔力，具體結構在對應研究中展示。

> [!WARNING]
> 虛空漫步者之門只能供一個實體通過，原入口隨後消失。透過這條路線進入前，應準備其他返程手段，或做好完成外域挑戰後再離開的準備。

## 外域探索

<Color color="#B7A0D6">外域(The Outer Lands)</Color>是一片由荒古石頭構成的獨立迷宮。通道連接不同房間，分佈著敵人、古舊之甕、研究線索與 Boss 區域。一次探索通常會涉及尋找鑰匙房、取得符文石板、開啟 Boss 房間，以及帶回元始珍珠。

透過邪術傳送門進入後，會取得**外域**研究。這裡的特殊方塊與符文還會繼續揭示研究線索；取得珍珠後，魔導手冊中的邪術與附屬研究路線也會進一步展開。

**迷宮與研究線索**

<Column width="240" align="right" wrap="square" alignItems="center" gap="4">

<GameScene interactive={true} width="240" height="280" showBackground={false} allowLayerSlider={false} gridButtonEnabled={false}>
  <ImportStructure src="/assets/structures/eldritch_key_room.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

<Column width="120" align="center" gap="0">

鑰匙房

</Column>

</Column>

- <ItemLink id="Thaumcraft:blockEldritch:5" showIcon="left" />與<ItemLink id="Thaumcraft:blockCosmeticSolid:11" showIcon="left" />：進入外域後可以掃描，發現**外域之啟示**，瞭解迷宮背後的線索。
- **圖書館等特殊房間**：具有不同於普通走廊的佈局，可以尋找研究所需的特殊方塊與戰利品。
- **古舊之甕**：分佈於通道與房間中，打破後可以取得戰利品。Boss 房間周圍也可能有較高品質的甕。
- **鑰匙房**：中央石座上方懸浮著符文石板，並有邪術守衛看守，是天然石板的來源。
- **Boss 房間入口**：帶有荒古鎖具，需要消耗符文石板啟動。

迷宮中會遇到邪術守衛、行屍走肉與邪術爪牙等敵人。狹窄通道會影響遠端攻擊和移動；濃霧、負面狀態與分岔也會增加探索時間。

外域會限制常見的創造式飛行與神秘時代懸浮能力，探索時需要考慮通道中的落差。<br>
入口位置、已走過的分岔和 Boss 房間適合做標記，以便返回。

## 符文石板與荒古鎖具

<ItemLink id="Thaumcraft:ItemEldritchObject:2" showIcon="left" />是開啟外域 Boss 房間的鑰匙。<br>
天然石板出現在專門的鑰匙房中央，需要穿過迷宮尋找，再帶到 Boss 房間入口使用。

完成開眼儀式後，可以繼續研究**符文石板**，透過注魔製造。該研究本身會增加 5 點扭曲，配方的不穩定度為 **10**。

主要材料包括：

- 作為中心材料的<ItemLink id="DraconicEvolution:infoTablet" showIcon="left" />。
- **2 個邪術之眼**與**4 個虛空種子**。
- <ItemLink id="ThaumicExploration:pureZombieBrain" showIcon="left" />。
- <ItemLink id="Automagy:crystalBrain:3" showIcon="left" />。

<Column width="240" align="right" wrap="square" alignItems="center" gap="4">

<GameScene interactive={true} width="240" height="280" showBackground={false} allowLayerSlider={false} gridButtonEnabled={false}>
  <ImportStructure src="/assets/structures/eldritch_boss_door.snbt" />
  <IsometricCamera yaw="90" pitch="0" />
</GameScene>

<Column width="120" align="center" gap="0">

boss房大門

</Column>

</Column>

源質需求為**魔力 128、異域 64、思維 64、旅行 32、黑暗 32、虛空 32**.<br>
人工石板適合在已有源質供應與材料儲備時製作，可以減少每次探索中尋找鑰匙房的時間。

**使用與消耗**

手持石板右鍵鎖具，會消耗 **1 塊石板**。鎖具經過短暫充能後改造房間，並生成對應挑戰。

每座鎖具只能啟動一次。重複取得石板後，需要在新的迷宮中尋找尚未開啟的 Boss 房間。<br>
外域的挑戰包括構裝體、典獄官、血腥邪徒與腐化，房間類型由遊戲生成規則決定。

## 外域的 Boss 挑戰

**邪術構裝體**

構裝體具有兩種戰鬥形態。遭到足以擊敗本體的攻擊時，會脫去頭部並進入無頭形態，戰鬥仍會繼續；<br>
頭部脫落還伴隨爆炸。需要繼續擊敗變化後的本體，才能取得元始珍珠。

這種變化會打斷原先的攻擊節奏，近距離作戰時需要留意脫頭瞬間與後續攻擊。

**邪術典獄官**

典獄官以遠端邪術彈幕為主要攻擊方式，還會施加凋零、虛弱等負面狀態。<br>
它在出現時具有額外的吸收生命值，耗盡這部分護盾後會進入一次狂亂，短暫無敵並展開力場。

戰鬥需要留出躲避彈幕和力場的空間。典獄官被擊敗後會掉落元始珍珠與稀有藏寶袋。

**血腥邪徒**

房間中心的血腥傳送門會持續生成血腥騎士與教徒，隨後出現血腥主教。主教會為附近邪徒提供生命恢復，優先處理它能減輕清理其他敵人的壓力。

傳送門在主教出現前具有很強的生命恢復能力。**該房間的元始珍珠由血腥傳送門掉落**，需要將傳送門擊敗；主教還會掉落稀有藏寶袋。

**腐化**

這類房間會出現腐化地形與多隻觸手，其中包含巨型腐化觸手。它們的攻擊與腐化環境會同時干擾移動，清理時需要兼顧落腳點與其他觸手的攻擊。

最後被擊敗的巨型腐化觸手會掉落元始珍珠；僅擊敗其中一隻時，房間內可能仍有其他巨型觸手。

外域探索期間可以維持扭曲守護，減少戰鬥中額外出現的扭曲事件；完成挑戰後可使用返回傳送門離開。

### 虛空金屬與元始魔力

**虛空金屬**

邪術揭諦與神秘錠研究之後，可以繼續研究虛空金屬。<ItemLink id="Thaumcraft:ItemResource:17" showIcon="left" />參與製造<ItemLink id="Thaumcraft:ItemResource:16" showIcon="left" />，還會被用於邪術之眼、符文石板和多種附屬裝置。

虛空金屬的發展方向包括：

- **虛空金屬工具與護甲**：部分工具和裝備能夠自行恢復耐久，並附帶扭曲屬性。
- **虛空金屬杖端**：降低法杖的 Vis 消耗，是繼續發展高階法杖的部件。
- **高階源質儲存**：擴大單種源質的儲存能力，適合供應較大的鍊金與注魔配方。
- **虛空神秘使法袍**：結合防護、Vis 減免與揭示之護目鏡等能力。
- **附屬材料路線**：暗影金屬、暗影要塞裝備與元始裝備等研究，會繼續利用虛空金屬相關發現。

**元始魔力與元始杖芯**

<ItemLink id="Thaumcraft:ItemResource:15" showIcon="left" />是邪術合成中的重要材料，用於邪術之眼、元始杵及多項高階魔法配方。

**法杖核心：元始**會發射強大的元始能量球，能夠破壞周圍環境；核心與能量球本身也參與元始杖芯的掃描前置。<br>
元始杖芯繼續整合多種元素杖芯研究，具體容量、充能和前置見[法杖、Vis 與節點](./wands_vis_nodes.md)。

## 元始珍珠與研究用途

<ItemLink id="Thaumcraft:ItemEldritchObject:3" showIcon="left" />是外域的重要收益，也是邪術研究向更高階裝置發展的關鍵材料。<br>
取得後進行掃描，可以發現**元始珍珠**研究；荒古鍊金爐、元始杵、元始節點操縱，以及附屬模組中的多條研究路線都會與它相連。

**荒古鍊金爐**

荒古鍊金爐擴大了源質提煉的快取與處理能力，透過火、混沌和水的釐魔工作。<br>
相關研究還需要源質蒸餾與釐魔供能知識。構材和爐體準備完成後，可以接入已有的源質儲存與物流，用於滿足大型注魔配方的需求。

設施組成、輸入輸出與供能見[鍊金與源質](./alchemy_essentia.md)。

**元始杵**

<ItemLink id="Thaumcraft:ItemPrimalCrusher" showIcon="left" />整合后土鏟、熾心鎬和虛空金屬工具的能力，可在 **3×3** 範圍內挖掘土石，並有機會從符合轉化條件的礦石中取得原礦簇。<br>
它能自行恢復耐久，適合大範圍挖掘，也具有戰鬥用途。

**元始手套與附屬裝置**

巫術學的<ItemLink id="WitchingGadgets:item.WG_PrimordialGlove" showIcon="left" />能夠容納節點，並利用節點為鑲嵌的蘊魔寶石補充能量。其插槽會穩定寶石，使用後透過回充繼續利用寶石能力。

珍珠還參與高階指環、元始裝備，以及神秘視界、汙穢魔法等附屬內容。<br>
不同路線會消耗相當多的源質和高階材料，持續取得珍珠之後可以分別發展生產裝置、工具與防護。

### 元始節點操縱

**元始節點操縱**研究提供了用珍珠改造普通靈氣節點的途徑。在節點上使用元始珍珠，會消耗珍珠並改變節點的基礎要素儲量，還可能改善節點品質。

- **已有元始要素**的基礎規模可能增加，也可能減少。
- **缺少的元始要素**有機會被補入節點。
- **複合要素**的基礎規模可能下降。
- **凋零、蒼白或普通品質**的節點，有機會向更好的品質變化。

未完成研究時也能讓珍珠與節點發生反應；完成研究會提高部分有利變化的機會。它適合在已有珍珠供應後繼續改造節點，需要同時考慮隨機結果和珍珠投入。

訂製節點、節點操縱儀與充能節點的利用方式見[法杖、Vis 與節點](./wands_vis_nodes.md)。

## 元始珍珠的持續獲取

**元始漿果**

CropsNH 的**元始漿果(Primordial Berry)**可以在成熟收穫時產出珍珠。需要先把元始珍珠作為種子種入作物架，建立第一株作物。

- 元始漿果不能透過雜交獲得，也不能自然擴散或互相育種。
- 改善屬性需要利用**作物基因提取器與作物合成器**等裝置。
- 它偏好的群系標籤包括**終界與魔法**。需要滿足至少一種適合的群系標籤，或達到足夠的群系濕度，避免作物生病。
- 生長週期較長，需要穩定的種植環境與合適的加速方式。

**珍珠碎片重組**

GTNH 還提供了<ItemLink id="dreamcraft:PrimordialPearlFragment" showIcon="left" />路線：一顆元始珍珠經鍛造錘處理得到 **3 個碎片**，再透過巫術學中的對應研究與注魔配方，將單個碎片重新制成珍珠。

重組研究需要元始珍珠與靈液相關前置。配方會消耗邪術之眼、靈液材料、極光磚和大量源質，不穩定度為 **20**.<br>
這條路線可把一顆珍珠擴充為更多珍珠，適合已有完整靈液材料和注魔供應後採用。

## 珍珠煥活與極元始珍珠

**巫術學中的珍珠煥活**

巫術學的部分元始裝備配方會抽取珍珠中的能量，留下<ItemLink id="WitchingGadgets:item.WG_Material:12" showIcon="left" />。<br>
完成**珍珠煥活(Pearl Revitalization)**研究後，可以透過注魔將它恢復為元始珍珠。

煥活配方使用六種元始要素的魔晶各一個，再加入<ItemLink id="Thaumcraft:blockCrystal:6" showIcon="left" />，消耗**六種元始源質各 64 點**和**魔力源質 384 點**，不穩定度為 **10**.<br>
製造元始手套、武器與護甲時，可以將這些留下的珍珠納入後續供料。

**極元始珍珠**

<ItemLink id="Avaritia:big_pearl" showIcon="left" />來自無盡貪婪與神秘時代的聯動，在元始珍珠研究之後繼續解鎖。<br>
以一顆普通元始珍珠為注魔中心材料，再加入另外 **7 顆**，共消耗 **8 顆珍珠**製造。

這一注魔的不穩定度為 **12**，需要六種元始源質、異域與魔力源質各 64 點，以及終結源質 32 點。大規模準備前，需要相應的源質儲備與祭壇穩定能力。

極元始珍珠作為後續配方的催化物時可以保留，用於阿卡西記錄及多項無盡裝備配方。它不可堆疊；要求同時擺放多顆的配方，需要分別準備對應數量。

## 後續防護：元始護甲

**元始護甲(Primordial Armor)**由<ItemLink id="WitchingGadgets:item.WG_PrimordialHelm" showIcon="left" />、<ItemLink id="WitchingGadgets:item.WG_PrimordialChest" showIcon="left" />、<ItemLink id="WitchingGadgets:item.WG_PrimordialLegs" showIcon="left" />和<ItemLink id="WitchingGadgets:item.WG_PrimordialBoots" showIcon="left" />組成。<br>
材料路線會用到暗影要塞裝備、虛空金屬與珍珠等，適合繼續研究高階魔法防護時關注。

各部位可以獨立進行**元始調諧**，手持裝備潛行右鍵切換。多件裝備選擇相同要素時，還可滿足部分能力所需的件數。

- **風調諧**：反射投射物；至少兩件風調諧裝備可提供創造式飛行。
- **土調諧**：受傷時提供生命恢復，靴子還能提供擊退抗性。
- **火調諧**：自動滅火，減輕火焰與爆炸傷害，頭盔可提供夜視。
- **水調諧**：清除多種負面狀態，頭盔可提供水下呼吸與水下夜視。
- **秩序調諧**：提供生命恢復，並降低原版扭曲負面狀態的等級與持續時間。
- **混沌調諧**：受到攻擊時向攻擊者施加失明與緩慢。

元始頭盔還會降低 Warp Theory 事件的判定強度。長期穿戴時，可以與行動式沐浴器等守護手段配合，管理裝備附帶的扭曲影響。

</Column>