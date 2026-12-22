---
navigation:
  parent: /items_blocks_index.md
  title: 壓印器
  icon: appliedenergistics2:tile.BlockInscriber
categories:
- machines
item_ids:
- appliedenergistics2:tile.BlockInscriber
---

# 壓印器

<ItemImage id="appliedenergistics2:tile.BlockInscriber" scale="4" />

壓印器可透過[壓印模板](presses.md)壓印電路板和[處理器](processors.md)，也可將若干物品打成粉末。它能接受AE2能量（AE）和Fabric/Forge能量（E/FE）。其可設定為面敏感，如此從不同面輸入的物品會進入不同槽位。可用<ItemLink id="appliedenergistics2:item.ToolCertusQuartzWrench" />旋轉以利用此特性。也可將其設定為將產物彈出至相鄰容器。

輸入快取的大小可以調整。假如需要用單個容器為許多壓印器提供材料，則可使用小快取，以提高材料的分配效率（而非第一臺填滿至64個但其餘的仍為空）。

4種電路板壓印模板可用於製作[處理器](processors.md)。

<Row>
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:13" scale="4" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:14" scale="4" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:15" scale="4" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:19" scale="4" />
</Row>

而名稱壓印模板則可像鐵砧一樣命名物品，便於在<ItemLink id="appliedenergistics2:item.ItemMultiPart:500" />中標記事物。

<ItemImage id="appliedenergistics2:item.ItemMultiMaterial:21" scale="4" />

## 設定

* 壓印器可設定為面敏感（解釋見下），或是允許從所有面輸入，並交由內部過濾決定目標槽位。在非面敏感模式下，無法從其頂部和底部槽位抽取物品。
* 壓印器可設定為向相鄰容器彈出物品。
* 壓印器的輸入快取可調，大快取適用於手動供材的獨立壓印器，而小快取適合大量並行的壓印器。


## GUI與面敏感性

處於面敏感模式時，壓印器會根據物品輸入輸出的面決定其目標槽位。

![壓印器GUI](../assets/images/inscriber_gui.png) ![壓印器各面](../assets/images/inscriber_sides.png)

A. **頂部輸入**需從頂面存取（允許輸入輸出）

B. **中央輸入**需從左面、右面、正面、背面存取（允許輸入，不允許輸出）

C. **底部輸入**需從底面存取（允許輸入輸出）

D. **輸出**可從左面、右面、正面、背面抽出（允許輸出，不允許輸入）

## 簡單自動化

如下例，壓印器的面敏感性和可旋轉性使其能按下述方式半自動化：

<GameScene width="350" height="220" zoom="4" showBackground={false}>
  <ImportStructure src="../assets/structures/inscriber_hopper_automation.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

也可以在非面敏感狀態直接輸入輸出物品。

## 升級

壓印器支援以下[升級](upgrade_cards.md)：

* <ItemLink id="appliedenergistics2:item.ItemMultiMaterial:30" />（加速卡）

## 配方


<RecipeFor id="appliedenergistics2:tile.BlockInscriber" />
