---
navigation:
  title: 作物基礎
  parent: crops.md
  icon: cropsnh:plantLens
categories:
    - crops
author: Skorched
date: 2026-05-20
---

# 作物基礎

這套作物系統內容很多，所以先把最基礎的東西講清楚。想真正開始種 CropsNH，你得先做出第一批 <Color id="RED">GT 工具</Color>，這樣才能合成作物架。所有 CropsNH 作物都要種在作物架上，所以這是絕對繞不過去的起點。

## 獲取種子

<Color id="GREEN">種子</Color> 的獲取方式很多，具體要看你想拿的是哪一種作物。有些作物只需要把「普通版」植物種到作物架上就能獲得，例如樹苗。把原版樹苗種到作物架上，就會變成對應類型的 <Color id="GREEN">盆景</Color>。

如果你想知道某個種子怎麼來，可以在 NEI 裡檢視它的用途，看它是透過雜交獲得、直接合成得到，還是根本沒有顯示任何配方。如果什麼都不顯示，那通常就說明要把它的「普通版」植物直接種到作物架上。後面幾頁會把這些機制分別講清楚。

左鍵已種下的種子會收穫作物（前提是已經成熟）並將其移除；是否掉落種子，則部分取決於該種子的 <Color id="RED">抗性</Color>（下面會解釋）。<Color id="BLUE">強化鏟子</Color> <ItemImage id="cropsnh:reinforcedSpade" /> 可以提高你拿回種子的機率。

# 作物屬性

作物屬性大體分成兩類：

- 種子屬性
- 土壤屬性

## 種子屬性

<Color id="GREEN">種子屬性</Color> 由 3 部分組成：

- <Color id="BLUE">生長</Color> - 決定作物在滿足條件時的生長速度
- <Color id="RED">產量</Color> - 決定收穫時的掉落數量
- <Color id="GREEN">抗性</Color> - 影響若干其他機制，例如掉落種子的機率、被踩壞的難易度、生成雜草的可能性等等

如果想讓農場有好產出，把這些屬性養高非常重要。

當你第一次種下一株作物時，就能看到它的屬性（第一株一般是 1/1/1），而且相關資訊都會顯示在提示框裡，比如當前生長進度。

## 土壤屬性

雖然這不是遊戲裡的「正式名稱」，但這裡指的是決定種下的種子表現如何的那組屬性。它們分為：

- <Color id="BLUE">肥料</Color> - 加快作物生長，並在雜交時避免屬性下降
- <Color id="RED">水</Color> - 讓植物保持濕潤，降低生病機率
- <Color id="GREEN">除草劑</Color> - 防止病害傳播

這 3 項數值分別可以透過 <Color id="BLUE">肥料</Color> <ItemImage id="cropsnh:fertilizer" />、<Color id="RED">灑水壺</Color> <ItemImage id="ExtraUtilities:watering_can" /> 和 <Color id="GREEN">除草劑</Color> <ItemImage id="cropsnh:weedEX" /> 來提高。

> [!NOTE]
> 有些種子 <Color id="RED">無法</Color> 在世界中、任何土壤上自然生長，必須透過 [工業農場](if.md) 進行種植

## 關於等級的一些經驗結論：

下面這些可以當作大體規則來記：

- 4 級：最後一個可以在任意地點直接種植的等級
- 5 級：如果能看到天空，這是最後一個還能在任意地點種植的等級
- 11 級：如果所在生物群系濕度達到 80% 以上，這是最後一個還能在任意地點種植的等級
- 12 級：對需要露天條件的更高階作物來說，這是最後一個還能只靠「看得到天空」就在任意地點種植的等級