---
item_ids:
  - gregtech:gt.blockmachines:15564
navigation:
  title: 整合礦石處理廠
  parent: reworks.md
  icon: gregtech:gt.blockmachines:15564
categories:
    - Structure Reworks
author: Skorched
date: 2026-05-23
---

# 整合礦石處理廠

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:15564"/>
</GameScene>
<Color id="GREEN">整合礦石處理廠（IOF）</Color> 是一臺 UHV 級多方塊，可以把整套礦物處理流程壓縮成一步完成。它的設計目標是徹底取代現有的各類礦處理產線、提升總體吞吐並減少卡頓。<Color id="GREEN">IOF</Color> 會在解鎖 <ItemLink id="gregtech:gt.blockmachines:14003" /> 後不久開放，這也正是玩家開始大量積累礦石、需要更輕鬆更快速地把它們處理成粉的階段。<Color id="GREEN">IOF</Color> 支援所有礦石變種（粉碎礦石、洗淨礦石等），並且只要並行數足夠，甚至可以同時處理不同配方。總並行數與輸入功率線性相關，沒有理論上限。副產物則取決於 <Color id="GREEN">IOF</Color> 當前所處的模式。整機共有 7 種模式，對應 7 條不同的礦處理路線（篩選、洗礦、化學浸洗等）。
<br clear="all"/>

> [!NOTE]
> 除了結構以外，相比舊版整合礦石處理廠還有以下改動：
> - 支援雷射靶倉，可用於重度超頻
> - 模式切換按鈕現在直接出現在介面中
> - 倉室位置限制大幅減少，擺放自由度更高


## 搭建
<Color id="GREEN">IOF</Color> 沒有分級結構部件。玻璃可以是任意等級，且不會影響機器執行。倉室和匯流排可以替換結構上任意一塊 <Color id="GREEN">潔淨不鏽鋼機械方塊</Color>。<Color id="RED">支援多安能源倉和雷射靶倉</Color>，適合追求極高吞吐。使用 <ItemLink id="structurelib:item.structurelib.constructableTrigger" /> 可以檢視或搭建結構，並使用子通道 `glass` 指定玻璃等級。

假設不使用 <ItemLink id="gregtech:gt.blockmachines:32026" /> 來代工零部件，單臺 <Color id="GREEN">IOF</Color> 的建造成本大約包括 7.21k 中子態素、3.89k 銥、3.03k 宇宙中子態素、3.02k 矽岩以及 880 基岩錠，外加其他材料。

### 需要：
- 1 個 <ItemLink id="gregtech:gt.blockmachines:15564" /> <ItemImage id="gregtech:gt.blockmachines:15564" />
- 462 個 <ItemLink id="gregtech:gt.blockcasings8:7" /> <ItemImage id="gregtech:gt.blockcasings8:7" />
- 0-163 個 <ItemLink id="gregtech:gt.blockcasings4:1" /> <ItemImage id="gregtech:gt.blockcasings4:1" />
- 96 個 <ItemLink id="gregtech:gt.sheetmetal:84" /> <ItemImage id="gregtech:gt.sheetmetal:84" />
- 90 個任意等級玻璃 <ItemImage id="bartworks:BW_GlasBlocks:15" />
- 23 個 <ItemLink id="gregtech:gt.blockframes:306" /> <ItemImage id="gregtech:gt.blockframes:306" />
- 7 個 <ItemLink id="gregtech:gt.blockcasings5:8" /> <ItemImage id="gregtech:gt.blockcasings5:8" />
- 7 個 <ItemLink id="miscutils:gtplusplus.blockcasings.2:6" /> <ItemImage id="miscutils:gtplusplus.blockcasings.2:6" />
- 7 個 <ItemLink id="gregtech:gt.blockcasings3:10" /> <ItemImage id="gregtech:gt.blockcasings3:10" />
- 7 個 <ItemLink id="miscutils:miscutils.blockcasings" /> <ItemImage id="miscutils:miscutils.blockcasings" />
- 1 個能源倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:40" />
- 1 個維護倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:90" />
- 1 個消聲倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:91" />
- 1+ 個輸入匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:70" />
- 1+ 個輸入倉（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:50" />
- 1+ 個輸出匯流排（任意機械方塊） <ItemImage id="gregtech:gt.blockmachines:80" />

### 共牆
<Color id="GREEN">IOF</Color> 的每個側面都可以共牆，以節省機械方塊、板金屬、框架和倉室。若在正下方倒置再疊一臺、並讓底層互相重疊，是最划算也最推薦的共牆方式。不過不要共用能源倉，因為只要還有並行空間，這臺機器就會儘可能拉滿安培輸入。

## 使用
<Color id="GREEN">IOF</Color> 可以處理 GTNH 裡幾乎所有礦石及其變種（粉碎礦石、洗淨礦石等）。每處理 1 個礦石，固定消耗 30 EU/t、2L 潤滑油和 200L 蒸餾水。若某條配方還需要額外輸入，比如化學浸洗用到的過硫酸鈉，也必須一併提供。處理速度則取決於供電和當前模式。

整機共有 7 種模式，對應 7 條不同的礦處理路線，如下所示。可以在控制器介面中切換模式，也可以直接用螺絲刀右擊控制器。潛行並手持螺絲刀右擊控制器，則會自動銷毀石粉。
| 模式 | 耗時 | 路線 | 最大吞吐 |
| --------------- | --------------- | --------------- | --------------- |
| 1 | 30s | 粉碎 -> 洗礦 -> 熱力離心 -> 粉碎 | 357,914 /s |
| 2 | 15s | 粉碎 -> 洗礦 -> 粉碎 -> 離心 | 715,828 /s |
| 3 | 10s | 粉碎 -> 粉碎 -> 洗礦 | 1,073,742 /s |
| 4 | 20s | 粉碎 -> 洗礦 -> 篩選 | 536,871 /s |
| 5 | 17s | 粉碎 -> 化學浸洗 -> 粉碎 -> 離心 | 631,613 /s |
| 6 | 32s | 粉碎 -> 化學浸洗 -> 熱力離心 -> 粉碎 | 335,544 /s |
| 7 | 1s | 鍛造錘 -> 鍛造錘 -> 簡易洗礦池 | 10,737,418 /s |

所有礦處理配方本質上都屬於 LV 配方，因此基礎時間和基礎功耗也都來自 LV。<Color id="GREEN">IOF</Color> 完全 <Color id="RED">不會</Color> 進行常規超頻，但每提供 30 EU/t 就會增加 1 並行。理論上並行數沒有硬上限，不過由於蒸餾水會受到整數上限限制，機器最終仍然會封頂在 10,737,418 並行，也就是 322,122,540 EU/t。這意味著超過 256A UHV 的供電並不會進一步提升機器表現，而額外放更多 ME 儲存輸入倉、一次塞入超過 20 億蒸餾水也同樣沒有意義。