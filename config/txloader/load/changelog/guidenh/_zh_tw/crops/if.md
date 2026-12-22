---
item_ids:
  - gregtech:gt.blockmachines:28055
navigation:
  title: 工業農場
  parent: crops.md
  icon: gregtech:gt.blockmachines:28055
categories:
    - Crops
    - New Multiblocks
author: Skorched
date: 2026-05-24
---

# 工業農場

玩到某個階段後，如果你想把小型作物管理器壓到極限，它們就會開始明顯吃力。CropsNH 自帶了解決方案：<Color id="GREEN">工業農場</Color>。

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:28055" />
</GameScene>

<Color id="GREEN">工業農場</Color> 是一臺 MV 級多方塊，專門用來大規模種植和收穫作物。它同一時間只能種一種作物，但隨著苗床等級提高、機器長度增加，總容量也會大幅提升。<Color id="GREEN">工業農場</Color> 會在機器內部模擬作物的生長過程，就像它們真的種在世界裡一樣。它只需要水、電，以及在裝有施肥模組時所需的肥料。產出會受到作物平均屬性、環境加成以及升級模組效果的共同影響。機器共有 5 種獨特升級模組可選，而升級槽數量則隨機器長度變化，為 1 到 12 個；但這些升級模組的等級必須和苗床等級完全一致。

<br clear="all"/>

## 搭建：

<Color id="GREEN">工業農場</Color> 的長度會根據苗床等級在 3 到 14 格之間變化。升級模組只能放在結構頂層的木框架位置，而且其等級必須和苗床等級完全一致。匯流排和倉室則只能替換結構兩端中央的農業磚機械方塊。玻璃決定能源倉可接受的最高等級。雷射靶倉不被支援；如果安裝了超頻生長加速模組，則可以使用多個多安能源倉，否則只允許按需放置多個普通能源倉。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視/搭建結構，其中子通道 `if_tier` 用於指定機器等級，`glass` 用於指定玻璃等級；如果希望自動放置升級模組，還需要把子通道 `if_upgrade` 設為 `1`。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:28055" /> <ItemImage id="gregtech:gt.blockmachines:28055" />
- 26-48 個 <ItemLink id="cropsnh:cropsnh.casings1" /> <ItemImage id="cropsnh:cropsnh.casings1" />
- 4-48 個等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 3-36 個苗床（分等級） <ItemImage id="cropsnh:cropsnh.seedBed:2" />
- 1-12 個 <ItemLink id="gregtech:gt.blockframes:809" /> <ItemImage id="gregtech:gt.blockframes:809" />
- 0-12 個升級模組（任意木框架位置） <ItemImage id="cropsnh:cropsnh.environmentalEnhancementUnit:2" />
- 1+ 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 1+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 1+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆：

<Color id="GREEN">工業農場</Color> 可以共享任意側面的牆體，以節省機械方塊、玻璃和匯流排/倉室。最推薦也最高效的方式，是把另一臺農場直接倒置疊在上方共享頂層，因為這樣能連同整排升級模組一起共用。

## 使用：

> [!WARNING]
> 這一節數學內容比較多；如果你不需要精確計算，直接讀文字說明也足夠理解這些數值大致是怎麼來的

<Color id="GREEN">工業農場</Color> 無論等級和長度如何，始終以固定 5 秒為一個執行週期。每輪開始時，它會從輸入倉中消耗水；如果安裝了施肥模組，還會從輸入匯流排中額外消耗肥料。消耗量取決於機器的總種子容量，如下式所示。這裡不管機器裡實際塞了多少種子，都是按總容量來計算。

<Latex formula="\text{每輪耗水 (L)} = \lceil \text{種子容量} \times 2^{\text{超頻次數}} \times \frac{100}{256} \rceil" />
<Latex formula="\text{每輪耗肥 (L)} = \lceil \text{種子容量} \times 2^{\text{超頻次數}} \times \frac{100}{256} \rceil "/>

<Color id="GREEN">工業農場</Color> 會模擬內部作物的生長，並把平均結果按比例放大。除「水分加成」和「天空加成」外，它使用的都是和現實世界裡種植作物相同的公式；而這兩項在工業農場中會自動視為拉滿。它既不要求直接看到天空，也不受天氣影響。第一步，是先把各種環境加成相加，求出作物的營養值。

<Latex scale="0.8" formula="\text{濕度加成} = \max \Bigg( 0,\min \Bigg( 1,\frac{\text{生物群系濕度\%} - 0.5}{0.3 }\Bigg)\Bigg) \times 14"/>

<Latex scale="0.8" formula="\text{生物群系加成} = \min(2\text{, 滿足的生物群系偏好數}) \times 14"/>
<Latex scale="0.8" formula="\text{營養值} = 17.9 + \text{施肥加成} + \max(\text{濕度加成, 生物群系加成})" />

> [!NOTE]
> <Color id="GREEN">施肥加成</Color> 在未施肥時為 1，施肥時為 1.5

接下來，根據生長速度和生長倍率，計算作物整體的生長百分比。這些主要由營養值和作物平均屬性決定，如下式所示。注意，施肥模組不僅會提供上面的施肥加成，還會額外讓生長倍率再提高 50%。即便理論上作物在 5 秒內可以長超過一次，每輪生長進度上限仍然是 100%。

<Latex scale="0.65" formula="\text{生長速度} (\text{營養值} \geq \text{作物等級} \times 2) = \frac{(6 + \text{作物生長}) \times (100 + \text{營養值} - 10 \times \text{作物等級})}{100}" />
<Latex scale="0.65" formula="\text{生長速度} (\text{營養值}< \text{作物等級} \times 2) = \max\Biggl(0,\frac{(6 + \text{作物生長}) \times (100 + 4 \times (\text{營養值} - 10 \times \text{作物等級}))}{100}\Biggr)" />
<Latex scale="0.65" formula="\text{生長倍率} = (1 + \text{生長加速模組數}) \times {\text{施肥加成}} \times 2^{\text{超頻次數}}" />

> [!NOTE]
> 這裡的 $$\text{超頻次數}$$ 指的是工業農場實際執行的超頻層數

<Latex scale="0.65" formula="\text{生長\%} = \min \Bigg( 1, \frac{1}{\lceil \text{作物生長點數} \div (\text{生長速度} \times \text{生長倍率} \times (100 \div 256)) \rceil} \Bigg)" />

最後，再根據加算獎勵與乘算獎勵求出總產出。這一部分主要同樣取決於作物的平均屬性，並再次受到施肥模組強化。苗床獎勵與進階收穫模組獎勵也會在這裡一起結算。

<Latex scale="0.60" formula="\text{加算獎勵} = 0.01 \times (\text{作物收穫} + 1)" />
<Latex scale="0.60" formula="\text{乘算獎勵} = (\text{作物掉落率})^{\text{作物等級}} \times 1.03^{\text{作物收穫}} \times (1 + \text{苗床加成} + 0.5_{\text{施肥}}) \times (1 + 0.2 \times \text{收穫模組數})"/>
<Latex scale="0.60" formula="\text{產出} = (\text{產出堆疊數} + \text{加算獎勵})\times \text{產出基礎機率} \times \text{乘算獎勵} \times \text{生長}\%" />

## 升級模組：

<Color id="GREEN">工業農場</Color> 可以安裝多種升級模組，用來提高作物生長速度和機器整體效能。升級模組共有 5 種，而升級槽數量則取決於機器長度，在 1 到 12 個之間；這是因為它們只能放在結構頂層的木框架位置。升級模組的等級必須與苗床等級完全一致。

- <ItemImage id="cropsnh:cropsnh.advancedHarvestingUnit:2" /> __進階收穫模組（MV+）__：每個模組使掉落量增加 +20%，能耗增加 +50%。更高等級版本效果完全相同。每臺結構最多只能裝 2 個進階收穫模組
- <ItemImage id="cropsnh:cropsnh.fertilizerUnit:2" /> __施肥模組（MV+）__：讓 <Color id="GREEN">工業農場</Color> 在每輪開始時必須消耗 <Color id="GREEN">富集肥料</Color>，以提升產出。安裝後普通物品肥料將無法在機器中使用。它會讓生長速度變為 x1.5、掉落數量增加 +50%、能耗增加 +50%；但一旦缺少富集肥料，機器就會停機。更高等級版本效果相同，但每輪需要更多富集肥料。每臺結構最多只能裝 1 個施肥模組
- <ItemImage id="cropsnh:cropsnh.environmentalEnhancementUnit:2" /> __環境最佳化單元（MV+）__：在控制器介面中解鎖環境模組槽位，並使每個模組增加 +50% 能耗。環境模組可以改變機器內部模擬的溫度和/或生物群系，從而為作物提供理想生長條件。更高等級版本效果完全相同。每臺結構最多只能裝 2 個環境最佳化單元
- <ItemImage id="cropsnh:cropsnh.growthAccelerationUnit:2" /> __生長加速模組（MV+）__：每個模組使作物生長速度增加 +100%，能耗增加 +125%。它與超頻生長加速模組互斥，更高等級版本效果完全相同。每臺結構可安裝的生長加速模組數量沒有上限
- <ItemImage id="cropsnh:cropsnh.overclockedGrowthAccelerationUnit:7" /> __超頻生長加速模組（ZPM+）__：解鎖使用 <Color id="RED">多安能源倉</Color> 的能力，並讓 <Color id="GREEN">工業農場</Color> 像其他多方塊一樣，在供電足夠時進行超頻。基礎電壓取決於苗床等級。每次超頻都會讓產出、水耗與肥料消耗翻倍，但不會縮短基礎週期時長。它與普通生長加速模組互斥，更高等級版本效果完全相同。每臺結構最多只能裝 1 個超頻生長加速模組