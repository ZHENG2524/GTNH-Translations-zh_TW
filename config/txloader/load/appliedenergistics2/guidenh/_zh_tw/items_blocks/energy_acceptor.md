---
navigation:
  parent: /items_blocks_index.md
  title: 能源接收器
  icon: appliedenergistics2:tile.BlockEnergyAcceptor
categories:
- network infrastructure
item_ids:
- appliedenergistics2:tile.BlockEnergyAcceptor
---

# 能源接收器

<Row gap="20">
  <BlockImage id="appliedenergistics2:tile.BlockEnergyAcceptor" scale="4" /> 
</Row>

該裝置可將其他科技模組的通用能源形式轉化為AE2內部使用的[AE能源](../ae2_mechanics/energy.md)。雖然<ItemLink id="appliedenergistics2:tile.BlockController" />控制器也具備此功能，但由於控制器介面較為珍貴，通常建議使用專用能源接收器。

轉換速度完全由網路能量容量決定，具體原因參見[此頁](../ae2_mechanics/energy.md)。

## 變種

能源接收器有2種變種⸺普通、面板/[子部件](../ae2_mechanics/cables_subparts.md)，便於設計緊湊設施。

能源接收器的普通和面板形態可在合成方格中轉換。

能接收其他 Mod 的能源轉換成ae能給me網路供電，比例如下：

工業時代2
1 EU = 2 AE

熱力膨脹 3
2 RF = 1 AE

旋轉機械工藝
11256 Watts/Joules = 1 AE

Buildcraft 6
1 MJ = 5 AE

電動力學 Electrodynamics
40W = 1 AE/t


可以在配置檔案中調整（以下配置檔案內容來自rv6）

powerratios {

    D:ForgeEnergy=0.5

    D:IC2=2.0

    D:UsageMultiplier=1.0

}

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockEnergyAcceptor" />
