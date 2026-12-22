---
navigation:
  parent: /items_blocks_index.md
  title: 升級卡
  icon: appliedenergistics2:item.ItemMultiMaterial:25
  position: 410
categories:
- tools
item_ids:
- appliedenergistics2:item.ItemMultiMaterial:25
- appliedenergistics2:item.ItemMultiMaterial:28
- appliedenergistics2:item.ItemMultiMaterial:26
- appliedenergistics2:item.ItemMultiMaterial:27
- appliedenergistics2:item.ItemMultiMaterial:68
- appliedenergistics2:item.ItemMultiMaterial:29
- appliedenergistics2:item.ItemMultiMaterial:30
- appliedenergistics2:item.ItemMultiMaterial:31
- appliedenergistics2:item.ItemMultiMaterial:53
- appliedenergistics2:item.ItemMultiMaterial:69
- appliedenergistics2:item.ItemMultiMaterial:64
- appliedenergistics2:item.ItemMultiMaterial:54
- appliedenergistics2:item.ItemMultiMaterial:55
- appliedenergistics2:item.ItemMultiMaterial:56
- appliedenergistics2:item.ItemMultiMaterial:63
- appliedenergistics2:item.ItemMultiMaterial:65
- appliedenergistics2:item.ItemMultiMaterial:66
- appliedenergistics2:item.ItemMultiMaterial:67
---

# 升級卡

<Column>
  <Row>
    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:26" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:27" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:68" scale="2" />
	
    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:53" scale="2" />   
	
    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:64" scale="2" />
  </Row>
  <Row>
    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:29" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:56" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:67" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:69" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:54" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:55" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:63" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:65" scale="2" />

    <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:66" scale="2" />
  </Row>
</Column>

升級卡能改變AE2[裝置](../ae2_mechanics/devices.md)和機器的行為，增加速度，加強過濾功能，啟用紅石控制，如此種種。

## 升級卡元件

<Row>
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:25" scale="2" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:28" scale="2" />
</Row>

檢視 [高階卡](../ae2_mechanics/upgrade_card.md)。

升級卡需用基礎卡或高階卡合成。

<Row>
  <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:25" />

  <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:28" />
</Row>

## 紅石卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:26" scale="2" />

紅石卡為裝置新增紅石控制功能，在其 GUI 中增加一個切換按鈕，用於在不同紅石條件之間切換。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:26" />

## 容量卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:27" scale="2" />

容量卡增加輸入匯流排、輸出匯流排、儲存匯流排以及成型面板的過濾槽位數量。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:27" />

## 溢位銷毀卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:68" scale="2" />

溢位銷毀卡可應用於<ItemLink id="appliedenergistics2:tile.BlockCellWorkbench" />中的[儲存元件](storage_cells.md)，當元件已滿時會刪除傳入的物品。（請確保對你的元件進行[分區](cell_workbench.md)！）與均分卡結合使用時，如果元件中特定物品的分區已滿，即使其他物品的分區仍有空間，該物品也會被銷毀。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:68" />

## 模糊卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:29" scale="2" />

模糊卡使帶有過濾功能的裝置和工具能夠根據耐久度進行匹配，或忽略物品 NBT。這樣可以匯出所有耐久度或附魔不同的鐵斧，也可以只匯出受損的鑽石劍，而不匯出完全修復的鑽石劍。

以下範例展示了不同的模糊耐久度對比模式。左側為匯流排配置，頂部為待對比的物品。

| 25% | 耐久損失10%的鎬 | 耐久損失30%的鎬 | 耐久損失80%的鎬 | 完全修復的鎬 |
| :--------------------: | :-----------------: | :-----------------: | :-----------------: | :-----------------: |
| 幾近損壞的鎬 | ✔ | \*\*\*\* | \*\*\*\* | \*\*\*\* |
| 完全修復的鎬 | \*\*\*\* | ✔ | ✔ | ✔ |

---

| 50% | 耐久損失10%的鎬 | 耐久損失30%的鎬 | 耐久損失80%的鎬 | 完全修復的鎬 |
| :--------------------: | :-----------------: | :-----------------: | :-----------------: | :-----------------: |
| 幾近損壞的鎬 | ✔ | ✔ | \*\*\*\* | \*\*\*\* |
| 完全修復的鎬 | \*\*\*\* | \*\*\*\* | ✔ | ✔ |

---

| 75% | 耐久損失10%的鎬 | 耐久損失30%的鎬 | 耐久損失80%的鎬 | 完全修復的鎬 |
| :--------------------: | :-----------------: | :-----------------: | :-----------------: | :-----------------: |
| 幾近損壞的鎬 | ✔ | ✔ | \*\*\*\* | \*\*\*\* |
| 完全修復的鎬 | \*\*\*\* |  | ✔ | ✔ |

---

| 99% | 耐久損失10%的鎬 | 耐久損失30%的鎬 | 耐久損失80%的鎬 | 完全修復的鎬 |
| :--------------------: | :-----------------: | :-----------------: | :-----------------: | :-----------------: |
| 幾近損壞的鎬 | ✔ | ✔ | ✔ | \*\*\*\* |
| 完全修復的鎬 | \*\*\*\* | \*\*\*\* | \*\*\*\* | ✔ |

---

| 忽略 | 耐久損失10%的鎬 | 耐久損失30%的鎬 | 耐久損失80%的鎬 | 完全修復的鎬 |
| :--------------------: | :-----------------: | :-----------------: | :-----------------: | :-----------------: |
| 幾近損壞的鎬 | ✔ | ✔ | ✔ | **✔** |
| 完全修復的鎬 | **✔** | **✔** | **✔** | ✔ |

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:29" />

## 加速卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:30" scale="2" />

加速卡可以提高裝置執行速度，使輸入匯流排和輸出匯流排每次傳輸更多物品，並使壓印器和分子裝配室工作得更快。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:30" />

## 超級加速卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:56" scale="2" />

超級加速卡是普通加速卡的強化版本，但只能用於 ME-I/O 埠、ME 輸入/輸出匯流排和 ME 流體輸入/輸出匯流排。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:56" />

## 超光速加速卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:67" scale="2" />

超光速加速卡是傳輸物品或流體速度最快的 AE 卡，但只能用於 ME-I/O 埠和 ME 輸入/輸出匯流排。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:67" />

## 反相卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:31" scale="2" />

反相卡可以將裝置或工具的過濾模式從白名單模式切換為黑名單模式。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:31" />

## 合成卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:53" scale="2" />

合成卡使裝置可以向你的[自動合成](../ae2_mechanics/autocrafting.md)系統傳送合成請求，以獲取所需的物品。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:53" />

## 均分卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:69" scale="2" />

均分卡可以透過 <ItemLink id="appliedenergistics2:tile.BlockCellWorkbench" /> 應用於[儲存元件](storage_cells.md)。

它會根據卡片的[分區](cell_workbench.md)方式，將元件劃分為大小相等的分區，從而防止某一種物品佔滿整個元件。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:69" />

## 樣板容量卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:54" scale="2" />

每張樣板容量卡為介面增加 9 個樣板槽位，每個介面最多可安裝 3 張。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:54" />

## 礦典過濾卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:55" scale="2" />

允許按照礦典條目進行過濾，並支援正規表示式匹配。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:55" />

## 黏性卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:64" scale="2" />

在此元件上分區的任何物品、流體和要素只能儲存在帶有黏滯卡的元件或儲存匯流排中，不會儲存在網路中的其他地方。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:64" />

## 高階阻擋卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:63" scale="2" />

高階阻擋卡將阻擋範圍從相鄰庫存擴充到整個連接的 ME 網路。啟用後，如果目標網路中已經存在相關物品或流體，介面會阻止配方材料被輸入。

在預設模式下，只有網路中存在配方相關的物品或流體時才會觸發阻擋，不包括透鏡、電路或模具等催化劑。

在寬鬆模式下，網路中存在任何物品或流體都會觸發阻擋。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:63" />

## 鎖定卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:65" scale="2" />

鎖定卡有 4 種模式：

* 模式 1：從不鎖定合成
* 模式 2：收到紅石脈衝前鎖定合成
* 模式 3：存在紅石訊號時鎖定合成
* 模式 4：不存在紅石訊號時鎖定合成

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:65" />

## 偽合成卡

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:66" scale="2" />

安裝此卡的介面在提交合成任務後會立即完成**合成任務**，無需等待結果返回。只有當提交任務的最終輸出確實是預期產物時，此功能才會生效。

<RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:66" />