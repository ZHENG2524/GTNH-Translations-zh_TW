---
navigation:
  parent: /items_blocks_index.md
  title: ME流體介面
  icon: ae2fc:fluid_interface
item_ids:
  - ae2fc:fluid_interface
categories:
- devices
---

# ME二合一介面

<Row gap="20">
<BlockImage id="ae2fc:fluid_interface" scale="4" />
<ItemImage id="ae2fc:part_fluid_interface" scale="4" />
<ItemImage id="ae2fc:part_fluid_p2p_interface" scale="4" />
</Row>

*"來自AE2FC的神秘力量"*

介面的作用類似於小型箱體/流體儲罐，能夠根據槽位設定從[網路儲存](../ae2_mechanics/import_export_storage.md)自動補充或清空物品。其單遊戲刻可處理多達9組物品，若搭配高速管道可實現快速輸入輸出。

另一個重要特性是，介面最多可儲存9種不同流體（普通儲罐僅能存1種），同時兼具物品儲存功能。本質上它們是帶有增強功能的箱體/複合儲罐，斷開網路連接時仍可作為普通容器使用。

## 內部工作機制

介面本質上是一個整合多組超強<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" />和<ItemLink id="appliedenergistics2:item.ItemMultiPart:260" />，並配備多組<ItemLink id="appliedenergistics2:item.ItemMultiPart:280" />的複合裝置：

<GameScene width="450" height="200" zoom="3" interactive={true}>
  <ImportStructure src="../assets/structures/interface_internals.snbt" />

  <BoxAnnotation color="#dddddd" min="2.3 0.3 1.3" max="9.7 1 1.7">
    控制庫存數量的多組電平發信器
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 4 1.3" max="9.7 4.7 1.7">
    控制庫存數量的多組電平發信器
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 1.3 1.3" max="9.7 2 1.7">
    單遊戲刻可傳輸1組物品的超級輸入匯流排陣列
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 1.3" max="9.7 3.7 1.7">
    單遊戲刻可傳輸1組物品的超級輸出匯流排陣列
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 1" max="10 3 2">
    9個獨立儲存槽位
  </BoxAnnotation>

  <IsometricCamera yaw="15" pitch="15" />
</GameScene>

## 特殊互動

介面與其他AE2[裝置](../ae2_mechanics/devices.md)有以下特殊互動：

* 在未配置的介面上安裝<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" />時，儲存匯流排將直接存取該介面所在網路的[全部儲存](../ae2_mechanics/import_export_storage.md)，如同將儲存匯流排安裝在網路本身。若介面設定庫存物品，此功能將被禁用。

<GameScene width="200" height="150" zoom="3" interactive={true}>
  <ImportStructure src="../assets/structures/interface_storage.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

* [子網](../ae2_mechanics/subnetworks.md)中的ME介面與介面存在特殊互動：未配置的介面將允許ME介面直接推送物品至子網儲存，跳過介面槽位填充，且僅在儲存有空位時才會推送新批次。

<GameScene width="320" height="200" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/fluid_interface_storage.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
    介面（必須為扁平版）
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
    儲存匯流排陣列
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
    目標機器（可多臺或多面輸入）
  </BoxAnnotation>

  <IsometricCamera yaw="185" pitch="30" />
</GameScene>

## 變體類型

介面有兩種形態：標準版和扁平版/[子部件](../ae2_mechanics/cables_subparts.md)：

* **標準介面**：允許所有面進行物品存取，並提供全向網路連接
* **扁平介面**：作為線纜子部件，可密集排布。僅允許正面存取物品，且不提供正面網路連接

兩者可透過合成相互轉換。

## 設定項

* 上方9個槽位定義需要維持的庫存物品/流體
* 右鍵流體容器（如桶）可設定流體過濾
* 點選槽位旁的扳手設定庫存數量

## 可安裝升級

介面支援以下[升級卡](upgrade_cards.md)：
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:29" /> 啟用模糊匹配（按耐久或忽略NBT）
* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:53" /> 啟用自動合成請求，優先從儲存提取，不足時觸發[自動合成](../ae2_mechanics/autocrafting.md)

## 優先順序設定

點選GUI右上角扳手設定優先順序，高優先順序介面優先獲取物品。

## 配方

<Recipe id="ae2fc:fluid_interface" />

<RecipeFor id="ae2fc:part_fluid_interface" />
