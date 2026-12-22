---
navigation:
  parent: /items_blocks_index.md
  title: 諧振倉
  icon: appliedenergistics2:tile.BlockVibrationChamber
categories:
- network infrastructure
item_ids:
- appliedenergistics2:tile.BlockVibrationChamber
---

# 諧振倉

<BlockImage id="appliedenergistics2:tile.BlockVibrationChamber" meta="0" nbt='{inv:{item0:{}},proxy:{p:0,g:462L,k:-1L},burnSpeed:130,orientation_up:"UP",burnTime:1600.0d,id:"BlockVibrationChamber",maxBurnTime:1600.0d,orientation_forward:"NORTH"}' />

雖然網路的主要供能方式是<ItemLink id="appliedenergistics2:tile.BlockEnergyAcceptor" />（能源接收器），但諧振倉可直接生成中小量級的AE能源。

網路的[能量](../ae2_mechanics/energy.md)存滿時，諧振倉會減緩工作速度以減少燃料消耗，但它不會完全停止工作。

透過燒燃料生產能源，能源生產量根據me網路能源消耗量智慧調節，當網路中其它機器能量消耗大時高功率運作並加快燃燒速度；當網路中其它機器能量消耗小時低功率運作並降低燃燒速度。

產出範圍1-40AE/tick(1.10.2以下1-10AE/T)。

## 配置

諧振倉各屬性可在.minecraft/config/ae2/common.json中修改。

*   baseEnergyPerFuelTick設定諧振倉未經升級的基礎效率。
*   minEnergyPerGameTick設定產能水平下限（即便網路不需要能量，諧振倉也會緩慢消耗燃料）。
*   maxEnergyPerGameTick設定諧振倉未經升級的輸出上限（和速度）。

## 配方

<RecipeFor id="appliedenergistics2:tile.BlockVibrationChamber" />
