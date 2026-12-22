---
item_ids:
  - gregtech:gt.blockmachines:15541
navigation:
  title: 原木擬生場
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15541
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-27
---

# 原木擬生場

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15541"/>
</GameScene>
<Color id="GREEN">原木擬生場（TGS）</Color> 是一臺 IV 級多方塊，用於以數字化方式自動種樹和收樹。<Color id="GREEN">TGS</Color> 可以視作 EnderIO 的 <Color id="GREEN">種植站</Color> <ItemImage id="EnderIO:blockFarmStation"/> 或 <Color id="GREEN">作物管理器</Color> <ItemImage id="gregtech:gt.blockmachines:28001"/> 的直接升級版，因為它的速度和效率都明顯更高，而且樹木本身不會真的生成在世界裡，從而避免額外卡頓。<Color id="GREEN">TGS</Color> 只需要在控制器裡放入樹苗、在輸入匯流排裡放入指定收穫種類的 GregTech 工具，並為機器供電即可。鋸子產出原木，剪枝器產出樹苗，剪刀產出樹葉，小刀產出果實。不同樹種的基礎產量也會有所區別。機器固定每 5 秒執行一次，但更高的供電等級與更好的工具，都可以大幅提高每輪產出。
<br clear="all"/>

> [!NOTE]
> 這臺多方塊除結構本身外，還有如下改動：
> - 新的結構便利：木頭與樹葉都會自動生成，因此無需手動擺放；內部泥土也會自動變成草地

## 搭建
<Color id="GREEN">TGS</Color> 沒有分級結構部件。玻璃可以使用任意等級，且不會影響機器執行。匯流排和倉室可以替換結構中任意位置的無菌農場機械方塊。<Color id="RED">不支援儲存輸入匯流排與樣板輸入匯流排</Color>。<Color id="RED">不支援多安能源倉和雷射靶倉</Color>，但可以安裝多個普通能源倉進行超頻。結構成型後，內部所需的橡木原木與樹葉會自動免費生成，因此 <u>__無需手動擺放__</u>。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger"/><ItemImage id="structurelib:item.structurelib.constructableTrigger"/> 可以檢視或搭建結構，並透過 `glass` 子通道指定玻璃等級。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15541"/><ItemImage id="gregtech:gt.blockmachines:15541"/>
- 60 個 <ItemLink id="gregtech:gt.blockframes:305"/><ItemImage id="gregtech:gt.blockframes:305"/>
- 57 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15"/>
- 45-55 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:15"/><ItemImage id="miscutils:gtplusplus.blockcasings.2:15"/>
- 25 個泥土 / 草方塊 <ItemImage id="minecraft:dirt"/> <ItemImage id="minecraft:grass"/>
- 1+ 個能源倉（任意無菌農場機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意無菌農場機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意無菌農場機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 0+ 個輸入匯流排（任意無菌農場機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 0+ 個輸出匯流排（任意無菌農場機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">TGS</Color> 的每個側面都可以共牆，以節省機械方塊、框架、玻璃和匯流排/倉室。由於沒有任何配方會超過 1A 耗電，因此理論上可以讓 <u>__兩__</u> 臺機器共用 <u>__一個__</u> 能源倉。

## 使用
<Color id="GREEN">TGS</Color> 是 EnderIO <Color id="GREEN">種植站</Color> 與 <Color id="GREEN">作物管理器</Color> 的直接升級版，因為它在樹木種植與收穫上的速度和效率都明顯更高。機器固定每 5 秒執行一次，而實際產量還會隨著能源倉等級獲得額外倍率。不同樹種的基礎產量會有所不同，但一般來說大致是 5 個原木、5 個樹苗、2 個樹葉和 2 個果實。

### 倍率：
| LV | MV | HV | EV | IV | LuV | ZPM | UV | UHV | UEV | UIV | UMV | UXV | MAX | MAX+ |
| -------------- | --------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |--------------- |
| 5 | 9 | 17 | 29 | 45 | 65 | 89 | 117 | 149 | 185 | 225 | 269 | 317 | 369 | 425 |

輸入匯流排中的工具決定 <Color id="GREEN">TGS</Color> 具體會產出哪種掉落。你可以在同一個輸入匯流排裡放入多個工具，甚至混放不同種類，以便一次同時收穫多種產物。部分高階工具還會對對應產物再套一層倍率。支援的工具及倍率如下。若電動工具耗盡電力，它們會被送到輸出匯流排以便回收。

- 原木：鋸子（1 倍）、電動鋸（2 倍）、鏈鋸（4 倍）
- 樹苗：剪枝器（1 倍）、剪枝器（4 倍）
- 樹葉：剪刀（1 倍）、電動剪（2 倍）、電動剪線鉗（4 倍）
- 果實：小刀（1 倍）

## 自動化
真正麻煩的地方，在於如何把電動工具從其他產物裡分離出來、給它們充電，再重新塞回機器。GregTech 裡常見的充電方式（電池快取、極速充電器等）都不會把內部物品開放提取，因此並不適合直接拿來做這套自動化。

另一種做法，是直接使用多把超高耐久的非電動工具。這樣總產量會低一些，但幾乎不需要頻繁更換。<Color id="GREEN">奧利哈鋼</Color>、<Color id="GREEN">山銅</Color> 和 <Color id="GREEN">龍</Color> 都是不錯的候選材料。即便你選用多把電動工具，它們通常也不會太頻繁地掉到需要回充的程度。

這部分自動化不太適合在此處完整展開，如果你需要具體佈置，可以直接參考 [Wiki 頁面](https://wiki.gtnewhorizons.com/wiki/Tree_Growth_Simulator)。