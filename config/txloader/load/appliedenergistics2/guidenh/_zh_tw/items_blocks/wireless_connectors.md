---
navigation:
  parent: /items_blocks_index.md
  title: 無線接入器
  icon: appliedenergistics2:tile.BlockWirelessConnector
categories:
- devices
item_ids:
- appliedenergistics2:tile.BlockWirelessConnector
- appliedenergistics2:tile.BlockWirelessHub
- appliedenergistics2:item.ToolWirelessKit
---

# ME無線聯結器

<Row gap="20">
<BlockImage id="appliedenergistics2:tile.BlockWirelessConnector" scale="4"></BlockImage>
<BlockImage id="appliedenergistics2:tile.BlockWirelessHub" scale="4"/>
<ItemImage id="appliedenergistics2:item.ToolWirelessKit" scale="4"></ItemImage>
</Row>

ME無線聯結器可建立類似<ItemLink id="appliedenergistics2:tile.BlockQuantumRing" />的網路鏈路，但存在以下限制：
- 有效傳輸距離有限
- 不支援跨維度連接

## 建立連接

使用ME無線配置工具按順序點選兩個聯結器：
1. 手持<ItemImage id="appliedenergistics2:item.ToolWirelessKit" scale="2"></ItemImage>
2. 右鍵點選第一個聯結器（綁定座標）
3. 右鍵點選第二個聯結器（建立鏈路）

潛行+點選工具可清除當前配置

成功建立連接後，聯結器紋理將發生變化：

未連接狀態：
<GameScene zoom="5" showBackground={false}>
    <ImportStructure src="../assets/structures/wireless_connector_off.snbt">
    </ImportStructure>
</GameScene>

已連接狀態：
<GameScene zoom="5" showBackground={false}>
    <ImportStructure src="../assets/structures/wireless_connector_on.snbt">
    </ImportStructure>
</GameScene>

## 染色系統
- 使用<ItemLink id="appliedenergistics2:item.ToolColorApplicator" />進行染色
- 僅允許同色聯結器/線纜間建立連接
- 支援16色通道隔離

典型應用場景：
<GameScene  zoom="3" showBackground={false} interactive={true}>
    <ImportStructure src="../assets/structures/wireless_connector_setup.snbt">
    </ImportStructure>
</GameScene>

## 能量消耗
- 基礎能耗公式：能耗 = 10^(距離/50) AE/t
- 最大有效距離：128格（基礎值）
- ~~每安裝1張能源卡降低10%能耗~~
- 滿級配置（4張升級卡）最大距離擴充至256格
