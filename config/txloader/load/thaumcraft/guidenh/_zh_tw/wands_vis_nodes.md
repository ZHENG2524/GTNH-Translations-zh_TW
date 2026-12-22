---
item_ids:
  - Thaumcraft:WandCasting
  - Thaumcraft:blockStoneDevice:11
navigation:
  title: Wands, Vis and Nodes
  parent: ./index.md
  icon: 'Thaumcraft:WandCasting'
  position: 70
---

# 法杖、Vis 與節點

<Column width="600" align="center" gap="8">

<Column width="300" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/thaumcraft_logo.png" x="50" y="132" width="2078" height="445" displayWidth="300" wrap="inline" title="Thaumcraft" />
</Column>

**<ItemImage id='Thaumcraft:WandCasting:0:{rod:"wood",cap:"iron"}' />法杖**是神秘時代儲存和使用 <Color color="#B7A0D6">Vis</Color> 的工具，用於奧術合成、啟用魔法設施，以及使用法杖核心。<br>隨著研究展開，你需要同時升級法杖容量、Vis減免與供能，才能讓新的配方和設施運轉起來。

在 GTNH 中，法杖製作還與**暮色森林戰利品和科技材料**有關。<br>
合成高階法杖可以提升法杖的最大容量，因此升級並不只是更換材料，也需要考慮如何降低製作它所需的魔力。

本頁介紹法杖的性質與製作門檻，以及節點、要素球和釐魔等供能方式。要素與研究點的概念可參閱[神秘時代基礎](./thaumcraft_basics.md)。

## 法杖的組成與用途

法杖由**杖柄或杖芯**與**杖端**組成。杖柄主要決定魔力容量，杖端主要決定消耗係數；部分附屬部件還帶有自動回充、魔力轉換等特殊效果。

<Color color="#B7A0D6">容量按六種元始要素分別計算。</Color> 「50 Vis 容量」則表示每種元始要素最多各存 50 Vis.

| 類型 | 奧術合成 | 法杖核心 | 主要特點 |
| --- | --- | --- | --- |
| 法杖(Wand) | 可以 | 可以 | 兼顧合成、設施互動與核心使用 |
| 權杖(Sceptre) | 可以 | 不可以 | 同一普通杖柄的容量增加 50%,額外降低 10 個百分點的 Vis 消耗 |
| 手杖(Staff) | 不可以 | 可以 | 使用長杖芯，通常有更大的容量，適合核心與設施互動 |

權杖的額外容量與減免，使它適合留在奧術工作台中。<br>
手杖有更大的容量，卻不能參與奧術合成。

長杖芯的容量要按具體部件看。例如，宏偉之木長杖芯為 125 Vis，銀樹長杖芯為 250 Vis，六種元素長杖芯則為 175 Vis.

**法杖核心(Focus)** 賦予法杖挖掘、戰鬥、移動等主動功能，杖芯則屬於法杖本身的容量部件。<br>
## 法杖製作門檻

在 GTNH 中，合成法杖還需要螺絲和暮色森林 Boss 戰利品，材料由部件的配方等級決定。

| 配方等級 | 螺絲材質 | Boss 戰利品 | 通常可取得的階段 |
| --- | --- | --- | --- |
| 0(LV) | 鋁 | <ItemLink id="TwilightForest:item.nagaScale" showIcon="left" /> | LV |
| 1(MV) | 不鏽鋼 | <ItemLink id="dreamcraft:LichBone" showIcon="left" /> | MV |
| 2(HV) | 充能合金 | <ItemLink id="dreamcraft:LichBone" showIcon="left" /> | MV |
| 3(EV) | 脈衝合金 | <ItemLink id="TwilightForest:item.fieryBlood" showIcon="left" /> | HV |
| 4(IV) | 鎢鋼 | <ItemLink id="TwilightForest:item.fieryTears" showIcon="left" /> | EV |
| 5(LuV) | 終界(TE) | <ItemLink id="TwilightForest:item.carminite" showIcon="left" /> | EV |
| 6(ZPM) | 奧利哈鋼 | <ItemLink id="TwilightForest:item.carminite" showIcon="left" /> | EV |
| 7(UV) | 銥鋨合金 | <ItemLink id="dreamcraft:SnowQueenBlood" showIcon="left" /> | IV |

普通木質杖柄、宏偉之木杖柄、六種元素杖柄和銀樹杖柄的常規配方分別使用 0、1、2、3 級材料。等級是法杖配方的分組，部分高等級材料可以提前取得，並不要求發展到同名電壓階段。

普通法杖的裝配 Vis 為**杖柄基礎消耗 + 杖柄的杖端增量 × 杖端裝配係數**，六種元始要素各需相同數量。權杖在此基礎上再乘對應杖柄的權杖倍率。<br>
例如，宏偉之木杖柄為 20 + 5 × 杖端係數，金杖端係數為 2，組裝法杖需要各 30 Vis，組裝對應權杖需要各 60 Vis.具體材料數量和附屬杖柄的參數可在 NEI 中查詢。

## Vis減免與高階法杖

<Color color="#B7A0D6">Vis減免</Color>是製作高階法杖的重要手段。

-    杖端   | 決定法杖的基礎消耗係數；部分杖端只對特定要素提供減免
- 裝備與飾品 | 提供對應要素的 Vis 減免，需要實際裝備在有效欄位
-    權杖   | 在杖端和裝備效果之外，額外減少 10 個百分點的消耗

基礎裝備中，<ItemLink id="Thaumcraft:ItemGoggles" showIcon="left" />提供 5% 減免，<ItemLink id="Thaumcraft:ItemChestplateRobe" showIcon="left" />和<ItemLink id="Thaumcraft:ItemLeggingsRobe" showIcon="left" />各提供 2%,<ItemLink id="Thaumcraft:ItemBootsRobe" showIcon="left" />提供 1%.四件合計 10%.

<ItemLink id="WitchingGadgets:item.WG_AdvancedRobeChest" showIcon="left" />與<ItemLink id="WitchingGadgets:item.WG_AdvancedRobeLegs" showIcon="left" />分別提供 5% 和 4%,能進一步降低合成消耗。

一般情況下，實際消耗按**配方需求 ×(杖端消耗係數 − 裝備減免 − 權杖減免)**計算，消耗係數最低為 0.1.裝備和權杖的這些效果按百分點相減。

一個實際例子是金杖端宏偉之木權杖：原始裝配消耗為每種元始要素 60 Vis.<br>
用容量為 50 的金杖端宏偉之木法杖，即使穿戴基礎四件套減免 10%,仍需要 54 Vis，超過其容量。<br>
相同杖柄換用較便宜的組合，或繼續增加減免，才可能跨過這一門檻。

Thaumic Machina 的 **Vis 隧道(Vis Channels)**增強會先把杖端消耗係數乘以 0.9，再計算裝備與權杖減免。<br>
例如，神秘杖端的 90% 會變為 81%,配合基礎四件套與權杖時為 61%.

## 杖端

| 註冊名 | 杖端 | 裝配係數 | 基礎 Vis 消耗 | 特性 |
| --- | --- | --- | --- | --- |
| terrasteel | <ItemLink id="ForbiddenMagic:WandCaps:2" showIcon="left" /> | 1 | 180% | — |
| iron | <ItemLink id="Thaumcraft:WandCap:0" showIcon="left" /> | 0 | 110% | 節點防護術不生效 |
| copper | <ItemLink id="Thaumcraft:WandCap:3" showIcon="left" /> | 1 | 110% | 秩序、混沌為 100% |
| gold | <ItemLink id="Thaumcraft:WandCap:1" showIcon="left" /> | 2 | 100% | — |
| silver | <ItemLink id="Thaumcraft:WandCap:4" showIcon="left" /> | 3 | 100% | 風、地、火、水為 95% |
| SOJOURNER | <ItemLink id="ThaumicExploration:sojournerCap" showIcon="left" /> | 5 | 95% | 手持時被動從附近節點抽取 Vis |
| MECHANIST | <ItemLink id="ThaumicExploration:mechanistCap" showIcon="left" /> | 5 | 95% | 提高從節點抽取 Vis 的速度 |
| cloth | <ItemLink id="TaintedMagic:ItemWandCap:1" showIcon="left" /> | 3 | 95% | — |
| thaumium | <ItemLink id="Thaumcraft:WandCap:2" showIcon="left" /> | 5 | 90% | — |
| manasteel | <ItemLink id="ForbiddenMagic:WandCaps:3" showIcon="left" /> | 6 | 85% | 配合活木、夢之木杖柄，降低 Mana 轉換消耗 |
| vinteum | <ItemLink id="ForbiddenMagic:WandCaps:1" showIcon="left" /> | 5 | 90% | — |
| alchemical | <ItemLink id="ForbiddenMagic:WandCaps:0" showIcon="left" /> | 6 | 90% | 水為 80%；配合血杖柄或注血木杖柄，降低 LP 轉換消耗；法杖攻擊附帶虛弱 |
| shadowcloth | <ItemLink id="TaintedMagic:ItemWandCap:3" showIcon="left" /> | 5 | 85% | — |
| thauminite | <ItemLink id="thaumicbases:resource:2" showIcon="left" /> | 6 | 85% | — |
| blood_iron | <ItemLink id="BloodArsenal:wand_caps:0" showIcon="left" /> | 6 | 85% | 水為 80%；配合注血木杖柄，進一步降低 LP 轉換消耗 |
| void | <ItemLink id="Thaumcraft:WandCap:7" showIcon="left" /> | 7 | 80% | — |
| elementium | <ItemLink id="ForbiddenMagic:WandCaps:5" showIcon="left" /> | 7 | 70% | 配合活木、夢之木杖柄，降低 Mana 轉換消耗 |
| crimsoncloth | <ItemLink id="TaintedMagic:ItemWandCap:2" showIcon="left" /> | 6 | 80% | — |
| shadowmetal | <ItemLink id="TaintedMagic:ItemWandCap:0" showIcon="left" /> | 8 | 70% | — |
| ICHOR | <ItemLink id="ThaumicTinkerer:kamiResource:4" showIcon="left" /> | 8 | 70% | — |

2.9 對 Forbidden Magic 的部分法杖部件作了強化，相關內容可參閱「2.9 新內容」中的「法杖部件強化」。

### 部件替換與法杖強化

Salis Arcana 提供了**杖端與杖柄／杖芯替換**研究，NEI 中可以查詢相應配方。替換會消耗新部件並銷毀舊部件，Vis 需求與直接組裝目標法杖相同；<br>
已有的永久強化會保留，更換權杖部件也能省去重新製作時使用的始源護符。替換不能改變法杖、權杖與手杖的類型。<br>
法杖強化透過注魔安裝，同一種強化每根法杖只能安裝一次，不同強化可以共存。

 - 魔子快取(Charge Buffer)：容量增加 25%
 - Vis 隧道(Vis Channels)：杖端 Vis 消耗乘以 0.9，在裝備與權杖減免之前計算
 - 接觸放能(Contact Discharge)：法杖近戰攻擊消耗 Vis，造成可穿透普通護甲的魔法傷害

## Vis 的來源

| 來源或設施 | 提供什麼 | 使用特點 |
| --- | --- | --- |
| 直接抽取普通靈氣節點 | 節點中的元始要素 Vis | 容易利用，但受節點要素種類、儲量與恢復速度限制 |
| 要素球 | 對應元始要素的 Vis | 法杖放在快捷欄並有對應空餘容量時，可以吸收附近的球 |
| 始源蘑菇 | 收穫成熟植株時產生的要素球 | 可再生的補充來源，產出要素隨機 |
| 特殊杖柄／杖芯 | 對應部件規定的自動回充或轉換 | 可能只補充一種要素，或只回充到較低儲量 |
| 法杖充能基座 | 從附近節點取得 Vis 並補入法杖 | 適合基地充能；複合要素利用需要額外設施 |
| 充能節點與釐魔網路 | 持續的釐魔輸出 | 用於固定裝置，也可經相應充能設施補充法杖 |
| 源質反應爐 | 消耗源質取得釐魔 | 經供能網路與充能設施利用，需要持續準備對應原料 |

饕餮節點、天域碎片和充能蜂提供了培育或訂製節點的途徑，適合建立長期供能來源。

## 纖毛菇、始源蘑菇與要素球

<ItemLink id="Thaumcraft:blockCustomPlant:5" showIcon="left" />是神秘時代的纖毛菇，也是製作<ItemLink id="thaumicbases:ashroom" showIcon="left" />的原料。**能夠在成熟收穫時產出 Vis 球的是始源蘑菇**，需要區分這兩種植物。

始源蘑菇的鍊金配方以纖毛菇為催化物，使用<ItemImage id='aspectrecipeindex:aspect:1:{Aspect:"perditio"}' scale="0.75" />混沌與<ItemImage id='aspectrecipeindex:aspect:1:{Aspect:"messis"}' scale="0.75" />作物要素；<br>
具體數量可在 NEI 和對應研究中檢視。成熟後左鍵打破植株，會掉落植株本身與 8～20 個隨機元始要素的要素球，每個球提供 1 Vis，植株可以重新種植。

始源蘑菇需要生長時間，下方有完整方塊支撐，上方光照至少為 9.<br>
它不能透過右鍵收穫，未成熟就打破也不能取得相同的補魔收益。其價值在於把種植與收穫變成可重複的 Vis 來源。

生物死亡也可以留下要素球，由快捷欄中有對應空餘容量的法杖吸收。

普通元素杖柄的自動回充通常只針對某一種要素，而且只補充到容量的一小部分。<br>
植物魔法聯動杖柄還能把 Mana 轉換為 Vis，但需要相應充能條件與魔力供給。

## 觀察節點與辨認儲量

**靈氣節點(Aura Node)**是世界中的魔力集中點。節點能夠供掃描，也可以作為法杖的魔力來源。使用<ItemLink id="Thaumcraft:ItemThaumometer" showIcon="left" />觀察，或穿戴<ItemLink id="Thaumcraft:ItemGoggles" showIcon="left" />，可以更清楚地辨認節點。

觀察一個節點時，需要分開看四項資訊：

| 資訊 | 決定什麼 |
| --- | --- |
| 要素組成 | 能直接提供哪些元始要素，以及是否有可進一步利用的複合要素 |
| 當前儲量 | 眼下還有多少可抽取的魔力 |
| 基礎上限 | 節點正常回充能夠恢復到的規模，也影響充能節點的輸出 |
| 類型與品質 | 特殊行為、恢復速度，以及改造後的表現 |

NH 的節點記錄功能可以幫助管理已經掃描過的節點，預設可用 I 鍵查詢。

### 節點的類型

節點有六種主要類型。類型表示特殊行為，不是從低到高的等級；同一類型還可能有不同品質和不同的要素組成。

<Column width="500" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/aura_node_types.png" x="0" y="140" width="2170" height="440" displayWidth="500" wrap="inline" title="靈氣節點的類型" />
</Column>

| 類型 | 核心外觀 | 性質與需要留意的地方 |
| --- | --- | --- |
| 標準(Normal) | 白色，核心穩定 | 最常見的普通節點，沒有額外類型效果 |
| 兇險(Sinister) | 紫黑色 | 常與黑曜石圖騰、邪術設施有關，會改變周圍群系，也可能產生危險生物 |
| 純淨(Pure) | 白色渦旋 | 常見於銀樹，能夠把周圍群系轉為魔法森林，有助於限制腐化環境 |
| 汙染(Tainted) | 紫色煙霧 | 與腐化之地有關，會傳播腐化環境與相應危害 |
| 震盪(Unstable) | 白色，核心不斷跳動 | 會釋放要素球並損失魔力，不能視為穩定的長期供能節點 |
| 饕餮(Hungry) | 白色圓環 | 吸引並吞噬附近實體與物品，也會破壞方塊；可透過吸收物品要素培育容量 |

> [!WARNING]
> 饕餮節點會吞噬物品並傷害玩家，還會影響周圍方塊。貴重物品、掉落物和生產設施都可能受到損失；培育和改造應在有防護的獨立區域進行。

## 節點的品質與自然恢復

節點的品質分為普通、明亮、蒼白與凋零。它們描述恢復能力，與前面的類型獨立；一個純淨節點也可以同時是明亮節點。

<Column width="400" align="center" wrap="top-bottom" gap="0">
  <FloatingImage src="/assets/images/aura_node_states.png" displayWidth="400" wrap="inline" title="靈氣節點的品質" />
</Column>

| 品質 | 自然恢復 | 外觀 |
| --- | --- | --- |
| 普通 | 約每 30 秒進行一次恢復 | 沒有額外品質名稱 |
| 明亮(Bright) | 約每 20 秒進行一次恢復 | 比普通節點鮮豔 |
| 蒼白(Pale) | 約每 45 秒進行一次恢復 | 較為灰暗 |
| 凋零(Fading) | 不自然恢復魔力 | 非常灰暗，不斷閃爍 |

### 抽取節點與節點防護術

法杖可以直接抽取節點的元始要素，但不能直接把複合要素存進法杖。如果一個節點只有複合要素，需要其他利用方式。

**進階節點引流術**和**大師節點引流術**分別提高到兩倍與三倍抽取速度。<br>
這些研究改善的是傳輸速度，不會提高節點本身的自然回充速度或要素上限。

**節點防護術**讓正常抽取保留各要素至少 1 點，降低抽乾造成損傷的風險。<br>
但它有例外：潛行抽取會越過保護，使用普通木質或鐵杖端等低端法杖時也不能依賴這項保護。

> [!WARNING]
> 將節點中的某種要素抽到零，可能使該要素消失或損傷節點品質；耗盡全部要素還可能導致節點消失。

## 節點搬運、穩定與培育

**缸中節點**提供了搬運節點的方式。裝罐會帶來損傷風險，缸中節點不會自然恢復魔力，不能直接當作可隨時抽取的便攜電池。

裝罐前應關注節點的當前狀態，再結合對應研究瞭解封裝與釋放方式。把節點移到基地後，還需要處理鄰近節點的相互作用和節點本身的危險類型。

 - <ItemLink id="Thaumcraft:blockStoneDevice:9" showIcon="left" /> ：阻止被穩定節點與其他節點相互抽取魔力，自然恢復速度減半；逐漸修復某些不良狀態
 - <ItemLink id="Thaumcraft:blockStoneDevice:10" showIcon="left" /> ：保護節點不被抽取，但允許它從較不穩定的鄰居取得魔力，大幅抑制自然恢復，更適合有計劃的節點培育

節點穩定器位於節點下方。**向穩定器通入紅石會關閉它**，不要與上方節點換能器需要紅石啟用的行為混淆。

較大的節點能夠從較小的鄰居取得魔力，饕餮節點還能利用吞噬物品的要素提高規模。<br>
這類培育需要時間與條件，不是把任意兩顆節點靠近就能合併。節點品質、穩定器和物品所含要素，都會影響方案是否適合目標用途。

## 節點調節器與品質修復

<ItemLink id="thaumicbases:nodeManipulator" showIcon="left" />與**節點調節核心**提供了主動改造節點的方式。<br>
不同核心對應不同效果，需要結合核心自身的研究理解。

| 調節核心 | 用途 |
| --- | --- |
| <ItemLink id="thaumicbases:nodeFoci:8" showIcon="left" /> | 修復凋零、蒼白品質，也可處理震盪類型 |
| <ItemLink id="thaumicbases:nodeFoci:0" showIcon="left" /> | 把普通品質提升為明亮 |
| <ItemLink id="thaumicbases:nodeFoci:7" showIcon="left" /> | 為節點補充未滿的魔力，改善回充表現 |
| <ItemLink id="thaumicbases:nodeFoci:2" showIcon="left" /> | 在魔力被消耗後，有機會返還部分儲量，不提高上限 |

調節器位於節點正上方，透過安裝的核心工作。當前實現中，穩定核心修復凋零到蒼白約需 5 分鐘，蒼白到普通約需 10 分鐘；<br>
明亮核心把普通品質改為明亮約需 20 分鐘。時間按節點持續載入、正常遊戲速度計算。

改變品質可以提高恢復能力，也能改善後續充能節點的輸出，但不能增加要素種類與基礎上限。

節點調節器與換能器都需要佔用節點上方的位置，應把品質調節與後續轉換視為不同環節。

### 節點調基與隨機改造

需要改變節點的基礎要素時，還可以使用<ItemLink id="gadomancy:BlockNodeManipulator:5" showIcon="left" />。它與前面的節點調節器不同，能夠**隨機改造節點的要素組成、基礎規模、品質或類型**。

| 隨機結果的方向 | 可能產生的變化 |
| --- | --- |
| 拆分複合要素 | 把複合要素的基礎規模用於其組成要素 |
| 合併要素 | 改變節點的基礎組成，形成複合要素 |
| 補充要素 | 加入原本缺少的元始要素 |
| 改變品質 | 品質可能提升，也可能下降 |
| 改變類型 | 可能取得其他類型，包括額外的生長(Growing)類型 |

每次改造需要向操縱儀**累計提供六種元始要素各至少 70 Vis**，由放入的法杖或手杖支付。

節點調基適合改造要素組成不理想的節點，但隨機結果中也有負面變化。<br>
想取得六種要素齊全的供能節點，還可以結合人工節點的訂製、節點蜂的培育與品質調節，比較材料投入、時間和風險。

> [!WARNING]
> 節點操縱儀的隨機改造可能降低品質或改變節點類型，不應未經評估就對節點使用。

### 天域碎片與人工節點

<ItemLink id="ThaumicHorizons:synthNode" showIcon="left" />是一種人工 Vis 容器。<br>
它與自然節點的區別在於：**要素種類和容量可以由材料指定，但不會自行恢復魔力**，需要外部釐魔供能。

<ItemLink id="Thaumcraft:ItemWispEssence" showIcon="left" />是增加容量的材料。每個天域之華為其對應要素增加 4 點上限，新增容量並不會同時充滿。

複合要素也可以加入碎片。要為複合要素充能，供能網路需要提供其分解後的相關元始要素；只有部分供能齊全時，不能按完整的複合要素充入。

**天域碎片還可用於訂製普通節點。** 利用釐魔充入所需魔力後，透過節點封裝把它變為缸中節點，再釋放為普通靈氣節點。由此能夠把材料定義的要素組成，轉為可自然恢復或繼續改造的節點。

這一方式需要已有釐魔來源完成初次充能。可使用現有充能節點，或<ItemLink id="ThaumicHorizons:essentiaDynamo" showIcon="left" />等供能設施。<br>
源質反應爐透過消耗源質產生釐魔，而消耗法杖 Vis 的反應爐屬於能量轉移。

### 充能蜂與節點培育

充能蜂，可以把養蜂用於魔法供能。效果作用在蜂箱的有效工作範圍內，會受領地基因與蜂箱倍率影響；應檢視蜜蜂實際繼承的效果基因。


 - 充能蜂(Empowering):隨機增加要素的基礎上限與當前儲量，也可能加入新的要素
 - 復興蜂(Rejuvenating) :補滿節點已有的魔力，不靠此效果增加上限
 - 聯結蜂(Nexus) :改善品質，可逐級從凋零升到明亮；也能處理震盪類型

充能蜂的要素選擇隨機，聯結蜂的品質提升則可與擴容配合，改善後續供能表現。<br>
蜜蜂效果需要作用到目標節點，培育也需要持續工作。<br>
缸中節點可以用於這類培育，但會排除天域碎片這種人工容器；要對訂製節點使用節點蜂，需要先完成封裝轉換。

工業蜂箱的加速路徑能夠明顯改變培育速度。養蜂機制、遺傳與加速條件可參閱林業相關內容，本頁重點說明它們對節點的作用。

### 充能節點與釐魔

**充能節點(Energized Node)**把節點利用方式從「儲存魔力後慢慢抽取」，改為持續輸出<Color color="#B7A0D6">釐魔(Centi-Vis，簡稱 CV)</Color>。<br>
1 CV 等於 0.01 Vis，節點顯示的輸出表示每遊戲刻可提供多少 CV.

<ItemLink id="Thaumcraft:blockStoneDevice:11" showIcon="left" />負責轉換，需要節點下方的穩定器在整個過程中工作，換能器位於節點上方並由紅石啟用。完成後仍需要維持這兩種設施的工作條件。

**轉換依據節點的基礎要素規模。** 複合要素也能折算為元始要素輸出，因此包含複合要素的節點未必比只含元始要素的節點差。

輸出不會按節點儲量直接等比例增加。要素先分解為元始要素，同一元始要素從不同來源得到的貢獻取最大值，不簡單相加；再應用品質係數並取整，最後開平方並向下取整。

例如，普通品質節點同時包含 100 火與 100 能量。能量分解為火與秩序，火的有效規模仍為 100，不是 200，最終火與秩序分別輸出 10 CV/t.<br>
因此，把節點顯示的所有要素直接相加，不能得到正確產量。

明亮、普通、蒼白與凋零的品質係數分別為 1.2、1、0.8 與 0.5，在開平方前應用，節點更大通常能夠提供更多釐魔，**充能節點不能再被法杖直接抽取，也不按普通節點方式自然回充。** 它要透過魔力中繼器與相應裝置利用；六種輸出仍然分別受限，不因總輸出很高就能夠補足缺失的要素。

> [!WARNING]
> 直接關閉或破壞充能節點下方的穩定器，會引發爆炸與咒波汙染。需要撤回時，先撤去**換能器**的紅石訊號，保持穩定器工作，等節點完全恢復普通形態後再拆除。恢復後的節點已被抽乾，仍有損傷風險，不應反覆切換。

### 釐魔網路與法杖自動充能

<ItemLink id="Thaumcraft:blockMetalDevice:14" showIcon="left" />用於傳遞釐魔。節點與中繼器的連接需要在 8 格距離內並保持可見的傳導路徑；中繼器還能連接其他中繼器，把供能範圍延伸到基地中的裝置。

網路採用樹形連接：每個中繼器只有一個上游來源，可以向多個下游供能。距離、連接關係和各要素的輸出餘量，共同決定裝置是否能夠獲得魔力。

| 充能設施 | 用途 |
| --- | --- |
| <ItemLink id="Thaumcraft:blockStoneDevice:5" showIcon="left" /> | 自動為放置的法杖補魔，可利用附近普通節點；GTNH 還啟用了從釐魔網路充能的功能 |
| <ItemLink id="Thaumcraft:blockStoneDevice:8" showIcon="left" /> | 配合基座利用普通節點中的複合要素，轉換存在能量損失 |
| <ItemLink id="Thaumcraft:blockMetalDevice:2" showIcon="left" /> | 位於奧術工作台上方，將釐魔用於補充工作台中的法杖 |

法杖充能基座與工作台充能中繼器，適合把節點供能用於基地日常合成。<br>
需要長期使用時，應同時考慮節點輸出、網路連接、法杖容量與合成消耗。

## 常見問題

| 現象 | 檢查方向 |
| --- | --- |
| 杖端、杖柄齊全，但法杖無法合成 | 核對研究、暮色戰利品、螺絲材料與實際 Vis 消耗 |
| 法杖充滿，仍不能製作高階法杖 | 比較每種要素的實際需求與容量，檢查杖端、裝備和權杖減免 |
| 穿了減免裝備，消耗仍比預想高 | 鐵杖端有消耗懲罰；不同杖端還可能對不同要素採用不同係數 |
| 長法杖容量很大，工作台卻不能使用 | 長法杖不支援奧術合成，需要法杖或權杖 |
| 節點有魔力，法杖卻抽不出來 | 檢查是否為複合要素、缸中節點或已經轉換的充能節點 |
| 節點一直恢復得很慢 | 檢查品質、穩定器影響與鄰近節點；凋零品質不會自然恢復 |
| 完成防護術，節點仍被抽乾 | 檢查是否潛行抽取，或使用普通木質、鐵杖端等低品質部件 |
| 種了纖毛菇，沒有得到 Vis 球 | 纖毛菇是原料，需要始源蘑菇成熟後收穫，並讓有容量的法杖吸收球 |
| 天域碎片設了容量，法杖仍抽不到魔力 | 容量不是當前儲量，先提供完整的釐魔供能 |
| 人工節點封裝後比預想小 | 封裝採用當時已充入的要素量，應在封裝前檢查實際儲量 |
| 充能蜂培養的節點要素不均衡 | 效果隨機增加要素，總容量與六種所需魔力齊全是不同條件 |
| 節點轉換後，原有供能方式失效 | 充能節點使用釐魔網路，不能再用法杖直接抽取 |
| 釐魔裝置時好時壞 | 檢查網路連接、載入情況、各要素輸出及其他裝置的競爭消耗 |

</Column>