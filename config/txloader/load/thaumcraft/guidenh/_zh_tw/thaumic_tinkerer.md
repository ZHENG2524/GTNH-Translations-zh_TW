---
item_ids:
  - ThaumicTinkerer:enchanter
  - ThaumicTinkerer:repairer
  - ThaumicTinkerer:spellCloth
  - ThaumicTinkerer:kamiResource:0
  - ThaumicTinkerer:ichorPickGem
  - ThaumicTinkerer:ichorclothChestGem
navigation:
  title: 神秘工匠
  parent: ./index.md
  icon: 'ThaumicTinkerer:enchanter'
  position: 20
---

# 神秘工匠

<Column width="600" align="center" gap="8">

<Column width="300" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/thaumcraft_logo.png" x="50" y="132" width="2078" height="445" displayWidth="300" wrap="inline" title="Thaumcraft" />
</Column>

**神秘工匠(Thaumic Tinkerer,簡稱 TT)**為神秘時代增加了訂製附魔、耐久修復、方塊搬運、蘊魔作物和大量功能器具。<br>
後續還可以研究<Color color="#B7A0D6">KAMI</Color>相關，以靈液為核心的靈布裝備、靈寶工具、傳送設施等。

它的內容可以分別服務於裝備強化、材料生產和基地建設。滲透附魔臺與奧法修復臺適合接入已有裝備與源質系統；<br>
蘊魔作物依靠要素組合培育；KAMI 則會進一步用到虛空材料、銥鋨合金與較高的法杖魔力容量。

NH 重寫了許多研究前置和配方，具體材料以當前 NEI 為準。本頁側重各類器具的機制、用途與 NH 特化內容。

## 滲透附魔臺

<GameScene interactive={true} wrap="square" align="right" width="240" height="220" showBackground={false} allowLayerSlider={false} gridButtonEnabled={false}>
  <ImportStructure src="/assets/structures/osmotic_enchanter.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

<ItemLink id="ThaumicTinkerer:enchanter" showIcon="left" />是TT新增的一種強大的附魔臺。<br>
可以直接選擇裝備的附魔種類與等級，以法杖中的 Vis 完成附魔。<br>
各項附魔消耗不同的元始要素，高等級的消耗增長很快。

**周圍的柱子**

附魔臺需要附近 **6 根柱子**。柱子的底部與附魔臺處於同一高度，位於 X、Z 兩個方向各不超過 **4 格**的範圍內。<br>
每根柱子由 **2～12 個<ItemLink id="Thaumcraft:blockCosmeticSolid:0" showIcon="left" />**豎直疊成，頂部放置<ItemLink id="Thaumcraft:ItemResource:1" showIcon="left" />。

投影展示了每根柱子使用兩個圖騰的佈置。<br>
符合範圍與高度條件的其他位置也能使用，柱子不要求固定的六邊形佈局。

**附魔物件與供能**

- 附魔物件需要**尚未附魔**，並具有對應附魔所要求的物品類型與可附魔性。
- 介面只提供已登記、能夠用於該物品且研究條件已滿足的附魔。精準採集與時運等互斥關係仍然生效。
- 放入的法杖需要杖端的基礎 Vis 消耗係數**不超過 100%**。鐵杖端、銅杖端等不滿足條件；手杖也不能放入。
- Vis 在加工中逐步吸收，總需求可以超過法杖當前儲量。供能不足時可取出法杖補充魔力，再繼續供能。
- 工作期間物品會被鎖定，無法取走或改變附魔選擇。柱子失效會中斷工作。

滲透附魔臺採用注魔配方，中心材料是普通附魔臺，周圍需要黑曜石圖騰、神秘金屬板和祛魔之布。<br>
配方不穩定度為 **12**，相關研究會增加 **3 點扭曲**。

**祛魔之布**

<ItemLink id="ThaumicTinkerer:spellCloth" showIcon="left" />與物品在合成中組合，可以清除該物品的附魔，便於重新設計附魔組合。

> [!WARNING]
> 祛魔之佈會清除物品上已有的附魔。處理帶有稀有或難以再次取得的附魔的裝備前，先確認準備保留的效果。

## 常用附魔

神秘工匠的附魔研究位於其研究頁中，完成對應研究後可在滲透附魔臺中選用。<br>
它們分別影響挖掘方式、戰鬥或移動，選擇時可以圍繞裝備的用途安排。

**挖掘與採集**

- **隧道(Tunnel)**: 連續沿直線挖掘會提高挖掘速度，適合開鑿通道。
- **碎裂(Shatter)**: 提高對高硬度方塊的挖掘速度。
- **解離(Disintegrate)**: 對工具適合處理的普通方塊，如石頭、泥土和地獄岩，提供很高的挖掘速度；處理其他目標的能力降低，並消耗雙倍耐久。
- **燃燒之觸(Flaming Touch)**: 專用於木質方塊的高速挖掘，處理其他目標的能力降低，同樣消耗雙倍耐久。

**戰鬥與移動**

- **吸血(Vampirism)**: 將攻擊造成的部分傷害轉為持有者的生命恢復。
- **即時備戰(Quick Draw)**: 加快弓的拉弓速度。
- **騰迅(Ascent Boost)**: 用於護腿，提高跳躍高度。
- **落雪(Slow Fall)**: 用於靴子，降低下落速度與摔落傷害；潛行時可以暫時關閉效果。

還有群戰、單殺、致命一擊、英勇、貓爪與震盪波等戰鬥附魔，可以在對應研究中檢視效果和適用裝備。<br>
耐久消耗較高的挖掘附魔適合與修復設施或不會損壞的靈寶工具配合使用。

## 耐久修復與狀態防護

**奧法修復臺**

<ItemLink id="ThaumicTinkerer:repairer" showIcon="left" />使用<Color color="#B7A0D6">工具源質(Instrumentum)</Color>修復放入的物品。每點工具源質可以恢復 **8 點耐久**。

源質從修復臺的連接面供入，適合透過源質管道接入工具源質庫存。佩戴揭示之護目鏡時可以檢視剩餘損傷；修復期間會輸出紅石訊號。

自動化可以插入需要修復的物品，並在修復完成後抽出，用於建立裝備回收、修復與重新供給的循環。<br>
它按物品的可修復屬性接受物件，**匠魂工具無法被修復**。

源質庫存與分配方式見[鍊金與源質](./alchemy_essentia.md)。

**防身護身符**

<ItemLink id="ThaumicTinkerer:cleansingTalisman" showIcon="left" />佩戴並啟用後，會承接多種負面狀態，以自身耐久消耗換取解除效果。部分扭曲引起的狀態也能處理，但消耗的耐久較大。

**法杖核心：癒合**

<ItemLink id="ThaumicTinkerer:focusHeal" showIcon="left" />在持續使用時消耗法杖魔力，緩慢恢復施法者的生命。適合在戰鬥間隙恢復狀態，需要保留相應 Vis.

## 搬運、收集與裝置介面

**轉移核心**

<ItemLink id="ThaumicTinkerer:focusDislocation" showIcon="left" />可以收起一個方塊，儲存後再放到其他位置。容器、熔爐和部分刷怪籠也能搬運，取起方塊時扣除 Vis，放回時不再扣費。

攜帶方塊實體的物件需要普通方塊 **5 倍**的 Vis，刷怪籠則為 **20 倍**.<br>
核心無法搬運部分方塊，其中包含靈氣節點、部分 AE 方塊、複合管道、強化源質罐與其他特殊裝置。

**向量變換介面與轉位儀**

- <ItemLink id="ThaumicTinkerer:interface" showIcon="left" />與目標方塊綁定後，可以作為其物品、流體等介面的延伸。<br>
使用<ItemLink id="ThaumicTinkerer:connector" showIcon="left" />綁定，距離限制為 **4 格**。它與目標共用相應能力，適合在裝置周圍增加接入位置。
<br>
- <ItemLink id="ThaumicTinkerer:dislocator" showIcon="left" />在紅石觸發時，交換前方方塊與綁定位置的方塊，並移動相應位置上的實體。<br>
綁定距離為 **16 格**，方向可以用法杖調整。

**磁鐵與工具執行器**

- <ItemLink id="ThaumicTinkerer:magnet" showIcon="left" />作用於掉落物，作用於生物。藍色模式吸引，紅色模式排斥；<br>
範圍為紅石訊號強度的一半，最大 **7.5 格**。生物磁鐵還可用靈魂模具設定目標類型及成年、幼年篩選。
<br>
- <ItemLink id="ThaumicTinkerer:animationTablet" showIcon="left" />使用放入的工具或物品執行左鍵、右鍵動作，可以選擇持續執行或受紅石控制。<br>
用於收割、放置與其他自動操作時，工具類型與耐久也會影響工作。

這些器具可以補充現有物流與紅石控制，更完整的收集、庫存檢測和生產輔助見[魔法自動化](./magic_automation.md)。

## 照明、移動與隨身器具

**照明與暗化**

<ItemLink id="ThaumicTinkerer:brightNitor" showIcon="left" />放在背包中時也會照亮持有者附近，方便探索洞穴與缺少固定照明的區域。

<ItemLink id="ThaumicTinkerer:gaseousLightItem" showIcon="left" />和<ItemLink id="ThaumicTinkerer:gaseousShadowItem" showIcon="left" />可以釋放向附近擴散的光明或暗影氣體，分別用於照亮和壓低區域亮度。

<ItemLink id="ThaumicTinkerer:gasRemover" showIcon="left" />可驅散附近這兩類氣體，方便改變已經佈置的區域。

**移動與儲存**

- <ItemLink id="ThaumicTinkerer:focusFlight" showIcon="left" />消耗魔力使施法者升空，提供短距離移動與越過障礙的能力。
- <ItemLink id="ThaumicTinkerer:focusEnderChest" showIcon="left" />可以遠端存取終界儲存。與 EnderStorage 聯動時，還可以綁定對應顏色的終界箱。
- <ItemLink id="ThaumicTinkerer:xpTalisman" showIcon="left" />佩戴並啟用後收集附近經驗球，可以藉助背包中的玻璃瓶將經驗轉為附魔之瓶，用於儲存和轉移。
- <ItemLink id="ThaumicTinkerer:revealingHelm" showIcon="left" />將神秘金屬頭盔的防護與揭示之護目鏡的觀察能力結合，適合保留頭部防護時使用。

## 元素之焰

神秘工匠的六種元素之焰會參與環境轉化和後續蘊魔種子研究。

- <ItemLink id="ThaumicTinkerer:fireFire" showIcon="left" />: 將部分普通環境方塊轉為地獄對應物，例如石頭轉為地獄岩。
- <ItemLink id="ThaumicTinkerer:fireWater" showIcon="left" />: 提供水與冰雪方向的環境轉化，可以改變部分地獄地形。
- <ItemLink id="ThaumicTinkerer:fireAir" showIcon="left" />: 將部分方塊轉為沙漠環境對應物。
- <ItemLink id="ThaumicTinkerer:fireEarth" showIcon="left" />: 將石頭、圓石等方塊轉為泥土，也有沙礫轉黏土等轉化。
- <ItemLink id="ThaumicTinkerer:fireOrder" showIcon="left" />: 當前版本沒有可用的方塊轉化結果，其研究仍是蘊魔種子的前置。
- <ItemLink id="ThaumicTinkerer:fireChaos" showIcon="left" />: 解除其他元素之焰的魔法效果，將它們轉回普通火焰。

> [!WARNING]
> NH 預設允許元素之焰擴散和改造方塊。需要控制其作用範圍，避免在基地、農場、木質建築或重要設施旁釋放；混沌之焰轉回的普通火焰也可能繼續燃燒。

## 蘊魔作物

<ItemLink id='ThaumicTinkerer:infusedSeeds:0:{mainAspect:{Aspects:[{key:"aer",amount:1}]},aspectTendencies:{Aspects:[]}}' showIcon="left" />攜帶主導要素和元始要素傾向。不同主導要素對應不同的產物池，可以利用要素組合培育出提供特定材料的作物。

蘊魔種子研究需要完成六種元素之焰研究。六種元始種子都透過注魔取得，以小麥種子為中心材料，加入 **4 個對應要素的水晶簇**.<br>
每次需要**作物源質 32、收穫源質 32、對應元始源質 16**，不穩定度為 **4**。複合要素種子需要透過後續培育取得。

種子可以種在普通耕地上，種植時會將其轉為蘊魔耕地。生長需要至少 **9 級光照**，成熟後收穫會產生種子、對應產物，並給土壤留下要素殘留。

成熟作物收穫後會把自身的主導要素留在下方耕地中。耕地可保留的殘留總量為 **20 點**，超過後會隨機削減部分要素。

作物成熟收穫時，自身主導要素可能與土壤中的要素組合，使掉落種子變成新的複合要素種子。<br>
例如，<Color color="#B7A0D6">風 + 火 = 光明</Color>。在積累風要素殘留的土壤上種植火要素作物，收穫時有機會取得光明種子。繼續沿要素組成關係培育，可以到達更複雜的主導要素。

**元始要素傾向**

傾向會影響生長、產量與變種能力。一株作物的傾向總量最多為 **50 點**，超過後會隨機減少部分傾向。

| 傾向 | 主要作用 |
| --- | --- |
| 水(Aqua) | 加快生長 |
| 土(Terra) | 增加成熟收穫後留下的土壤殘留 |
| 火(Ignis) | 提高產生複合要素種子的機會 |
| 秩序(Ordo) | 增加產物抽取次數 |
| 混沌(Perditio) | 增加種子掉落量 |
| 風(Aer) | 加快從鄰接作物取得傾向的過程 |

複合要素作物可以從鄰接的元始作物取得對應傾向，這種方式每種傾向最多積累 **5 點**。鄰接的複合作物之間還會轉移傾向，較高的傾向需要繼續透過這種交換培育。

**產物與 NEI**

當前神秘工匠提供了蘊魔種子的 NEI 產物查詢，可以檢視某種要素作物的候選產物與機率。這些機率來自對應的產物池，秩序傾向還會影響收穫時抽取產物的次數。

- **四種自然元素**的作物可以產出對應蘊魔穀物，繼續透過鍊金製作風、火、水、地元藥水。
- **秩序與混沌**作物分別提供玻璃與沙子。
- **思維(Cognitio)**的產物池包含紙、書、書架與知識碎片。
- **異域(Alienis)**的產物池包含終界珍珠、終界之眼與虛空種子等。
- 其他複合要素也有自己的產物池，可以從目標物品的 NEI 頁面反查適合培育的主導要素。

準備長期收穫時，需要同時保留種子及其傾向、土壤殘留和生長位置，讓培育與生產使用合適的種植區域。

## KAMI 的研究入口

<Color color="#B7A0D6">KAMI</Color> 的核心入口是**靈液(Ichor)**研究，前置覆蓋原版神秘時代的主要分類與神秘工匠中的相關研究。補全前置後，才能繼續發展靈布、靈寶及其高階器具。

解鎖靈液研究非常困難，往往意味著研究者的扭曲已經達到了300+,所以建議做好扭曲防護措施。

可以使用在`NEI`檢視靈液配方的前置檢視解鎖情況。方便排查隱藏前置，任務書也提示關注神秘撬棍、咒靈之劍等容易漏掉的研究。

## 靈液、靈布與靈寶

**次元裂片**

<ItemLink id="ThaumicTinkerer:kamiResource:6" showIcon="left" />與<ItemLink id="ThaumicTinkerer:kamiResource:7" showIcon="left" />是靈液的重要材料。

- 在**地獄**由玩家擊殺的殭屍豬人，有 **1/16** 的機會掉落地獄碎片。
- 在**終界**由玩家擊殺的終界人，有 **1/32** 的機會掉落終界碎片。
- NH 還提供次元裂片的注魔製造路線，會用到禁忌魔法的各類碎片、魔晶和對應中心材料；養蜂路線也提供持續供應的途徑。

掉落要求對應維度與玩家擊殺，安排刷怪供應時需要把這些條件納入設計。<br>
可以在對應維度使用`EEC`刷取對應怪物，也會掉落碎片。

**靈液**

<ItemLink id="ThaumicTinkerer:kamiResource:0" showIcon="left" />由地獄之星進行注魔取得。

配方以一顆地獄之星為中心，周圍放置無暇鑽石、地獄碎片、終界之眼和終界碎片，一次得到 **2 份靈液**.<br>
源質需求為**人類 32、光明 32、靈魂 64、異域 16、秩序 16**，不穩定度為 **10**。靈液研究本身增加 **5 點扭曲**。

**靈布與靈寶**

- <ItemLink id="ThaumicTinkerer:kamiResource:1" showIcon="left" />結合靈液、附魔之布、虛空金屬箔、銥鋨合金箔與無暇鑽石，是靈布法袍和後續覺醒裝備的主要材料。
- **靈寶(Ichorium)**結合靈液、虛空金屬、銥鋨合金與無暇鑽石。使用 GT 的靈寶錠與材料形態，繼續製造板、螺絲、指環和各類工具部件。

這兩條奧術合成配方均需要**六種元始要素各 125 Vis**。法杖容量與Vis減免會影響實際可製作的配方，相關裝備和減免來源見[法杖、Vis 與節點](./wands_vis_nodes.md)。

**靈寶法杖部件**

<ItemLink id="ThaumicTinkerer:kamiResource:4" showIcon="left" />為全部元始要素提供 **30%** 的 Vis 減免。<ItemLink id="ThaumicTinkerer:kamiResource:5" showIcon="left" />可使法杖每種元始要素的容量達到 **1000 Vis**。

這條路線能容納大型奧術配方與持續使用核心所需的魔力。杖端、杖柄和成品法杖之間仍需分別完成對應研究與合成。

## 靈布裝備與覺醒

普通靈布裝備包括<ItemLink id="ThaumicTinkerer:ichorclothHelm" showIcon="left" />、<ItemLink id="ThaumicTinkerer:ichorclothChest" showIcon="left" />、<ItemLink id="ThaumicTinkerer:ichorclothLegs" showIcon="left" />和<ItemLink id="ThaumicTinkerer:ichorclothBoots" showIcon="left" />。<br>
它們不會損耗耐久，可以繼續透過注魔覺醒，獲得不同的移動、防護與觀察能力。

- <ItemLink id="ThaumicTinkerer:ichorclothHelmGem" showIcon="left" />: 提供揭示能力、水下呼吸和清晰水下視野，並在飢餓時繼續維持生命恢復。
- <ItemLink id="ThaumicTinkerer:ichorclothChestGem" showIcon="left" />: 提供持續飛行、摔落保護和普通投射物防護。
- <ItemLink id="ThaumicTinkerer:ichorclothLegsGem" showIcon="left" />: 提供火焰防護，並將受到的火焰傷害轉為生命恢復。
- <ItemLink id="ThaumicTinkerer:ichorclothBootsGem" showIcon="left" />: 提高移動、跳躍與跨越能力，可以自動走上一格高的方塊，並提供急迫和摔落保護。

覺醒裝備的效果可以透過**切換啟用護甲**快捷鍵控制，預設鍵位為`U` .<br>
NH 預設關閉了覺醒護腿的自動放置照明功能，保留覺醒靴子將腳下泥土變為草方塊的效果。

覺醒配方用到高階寶石、靈寶部件與其他魔法器具，不穩定度較高。<br>
完成材料生產後，需要穩定的注魔祭壇和足夠的源質儲備。祭壇供給與穩定性見[注魔合成](./infusion_crafting.md)。

## 靈寶工具與基岩維度

<ItemLink id="ThaumicTinkerer:ichorPick" showIcon="left" />、<ItemLink id="ThaumicTinkerer:ichorShovel" showIcon="left" />、<ItemLink id="ThaumicTinkerer:ichorAxe" showIcon="left" />和<ItemLink id="ThaumicTinkerer:ichorSword" showIcon="left" />不會損耗耐久，還能繼續覺醒。

覺醒工具可以潛行右鍵切換工作模式:

- <ItemLink id="ThaumicTinkerer:ichorPickGem" showIcon="left" />: 單方塊、**5×5 範圍**與**10 格直線**挖掘，並具有破壞基岩的能力。
- <ItemLink id="ThaumicTinkerer:ichorShovelGem" showIcon="left" />: 單方塊、**5×5 範圍**與同類方塊的豎直柱狀挖掘。
- <ItemLink id="ThaumicTinkerer:ichorAxeGem" showIcon="left" />: 單方塊、**5×5 範圍**與整樹砍伐。
- <ItemLink id="ThaumicTinkerer:ichorSwordGem" showIcon="left" />: 單體、附近同類目標的範圍攻擊，以及取得靈魂之心的模式。

> [!WARNING]
> 範圍與直線挖掘會同時處理多個方塊。在基地或裝置附近使用覺醒工具前，檢查當前模式與作用方向，避免破壞需要保留的方塊。

**基岩維度**

覺醒靈寶鎬的基岩破壞能力還與**基岩維度**相連。潛行挖掘主世界 **Y=0～4** 的基岩可以形成入口，進入後可繼續挖掘基岩和其中的豎直礦脈。

這一維度提供了特殊的採礦空間。在 GTNH 中礦物內容經過調整，傳統礦機需要先有能夠挖掘的空間，基岩清理仍要安排相應手段。

任務書提醒，離開時可能被送到附近地表或方塊內部。進入前準備返程、挖掘與位置記錄，可以減少出入口變化帶來的麻煩。

## KAMI 的建造與傳送器具

**大量方塊的儲存與放置**

- <ItemLink id="ThaumicTinkerer:blockTalisman" showIcon="left" />綁定一種方塊後，可以吸收背包中超過一組的同類方塊，並保留一組供使用。它可以儲存超過 20 億個同類方塊，也能向容器存入或在世界中放置。
- <ItemLink id="ThaumicTinkerer:placementMirror" showIcon="left" />按選定範圍預覽並批次放置方塊。材料可以來自背包，也可以來自儲存對應方塊的黑洞指環。
- <ItemLink id="ThaumicTinkerer:protoclay" showIcon="left" />能夠在持有者的覺醒靈寶工具之間切換，讓當前目標由適合的工具處理。
- <ItemLink id="ThaumicTinkerer:ichorPouch" showIcon="left" />提供較大的隨身物品空間，同時保留法杖核心袋的用途。NH 禁止在巫術(Witchery)的夢境維度使用它。

**仙域之門與召喚核心**

<ItemLink id="ThaumicTinkerer:warpGate" showIcon="left" />透過<ItemLink id="ThaumicTinkerer:skyPearl" showIcon="left" />記錄其他仙域之門的位置。一個門可儲存 **10 個目的地**，方便連接基地、採礦點與其他長期使用的位置。

仙域珍珠綁定目標門後，放入出發門即可建立前往目標的單向連接。往返路線需要在兩端分別配置珍珠；門的介面還能限制其他門向它連接。

<ItemLink id="ThaumicTinkerer:focusRecall" showIcon="left" />使用快捷欄中已綁定的仙域珍珠，消耗 Vis 將施法者傳送到對應目標。它把固定傳送網路擴充為隨身返程手段。

</Column>