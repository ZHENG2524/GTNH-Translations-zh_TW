---
navigation:
  parent: /items_blocks_index.md
  title: 處理器
  icon: appliedenergistics2:item.ItemMultiMaterial:23
categories:
- misc ingredients blocks
item_ids:
- appliedenergistics2:item.ItemMultiMaterial:22
- appliedenergistics2:item.ItemMultiMaterial:23
- appliedenergistics2:item.ItemMultiMaterial:24

---

# 處理器

<Row>
  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:22" scale="4" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:23" scale="4" />

  <ItemImage id="appliedenergistics2:item.ItemMultiMaterial:24" scale="4" />
</Row>

處理器是AE2[裝置](../ae2_mechanics/devices.md)和機器的基礎合成材料之一。它們也是你遇到的第一個大型自動化挑戰。共有三種處理器，分別由金、<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:10" />、鑽石製成。可在<ItemLink id="appliedenergistics2:tile.BlockInscriber" />中以[壓印模板](presses.md)透過多步合成過程製造（通常由一系列壓印器和帶有過濾的管道實現）。

## 生產步驟

<Column gap="5">
  1.  收集/製造所需材料：矽、紅石、金、<ItemLink id="gregtech:gt.metaitem.01:8516" />、鑽石。

  <RecipeFor id="gregtech:gt.metaitem.01:17856" />

  <br />

  2. 壓印出中間產物電路板

  <Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:20" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:16" />
  </Row>

  <Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:17" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:18" />
  </Row>

  <br />

3. 最終組裝步驟

  <Row>
    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:23" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:23" />

    <RecipeFor id="appliedenergistics2:item.ItemMultiMaterial:24" />
  </Row>
</Column>
