---
navigation:
  parent: /ae2_mechanics_index.md
  title: 量子環
  icon: appliedenergistics2:tile.BlockQuantumLinkChamber
item_ids:
- appliedenergistics2:tile.BlockQuantumRing
- appliedenergistics2:tile.BlockQuantumLinkChamber
---
# 量子環

# 什麼是量子環？
量子環時AE原版自帶的無線傳輸頻道解決方案，它不僅支援無線傳輸頻道，還可以跨維度。其耗能較高，在剛解鎖AE系統的電壓階段可能對電網造成壓力，請提前計算好需求。作為參考，每對量子環耗電約1000EU/t。

# 量子糾纏奇點
<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:48" showIcon="left" />是由一個<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:47" showIcon="left" />分裂而來，它們具有獨特的NBT條目，可以用來連接一對量子環，創造模式直接拿出的量子糾纏奇點沒有任何作用，因為它們沒有有效的配對NBT。

想要獲得量子糾纏奇點，必須先在<ItemLink id="appliedenergistics2:tile.BlockCondenser" showIcon="left" />中切換到奇點輸出模式並填滿一個<ItemLink id="appliedenergistics2:item.ItemMultiMaterial:38" showIcon="left" />。在得到一個奇點之後，將它與一個終界珍珠粉丟在地上，並在附近引發一次爆炸。爆炸之後就會生成一對互相配對的量子糾纏奇點。你可以用鐵砧重新命名它們來區分不同的量子環系統，以免混淆。

需要注意的是爆炸物依然會造成傷害與地形破壞，所以請遠離重要場所。如果你不想破壞大片地形，AE也提供了<ItemLink id="appliedenergistics2:tile.BlockTinyTNT" showIcon="left" />用來製造糾纏奇點，它只會破壞很小範圍的地形，並且沒有傷害。

# 多方塊結構
量子環是由<ItemLink id="appliedenergistics2:tile.BlockQuantumRing" showIcon="left" />與<ItemLink id="appliedenergistics2:tile.BlockQuantumLinkChamber" showIcon="left" />組成的多方塊結構，有效的量子環傳輸系統由一對量子環多方塊結構構成，當結構成型後，向每個量子環提供足夠的能源並且向量子連結倉中各放入配對完成的一對量子糾纏奇點的其中之一即可連接兩個量子環。

通常來說一對量子環中的一個都遠在異國他鄉，為了保持系統執行，你必須強制載入兩個量子環所在區塊並且同時保持兩側的能源供應。成型並且連結成功的兩個量子環都可以直接從ME網路獲取能量，但為了抵抗多人線上伺服器或其他原因造成的區塊載入、能源供應波動，請務必在外部區域的量子環處提供單獨的能源供應，可以使用  <ItemLink id="appliedenergistics2:tile.BlockEnergyCell" showIcon="left" />、<ItemLink id="appliedenergistics2:tile.BlockDenseEnergyCell" showIcon="left" />或<ItemLink id="appliedenergistics2:tile.BlockCreativeEnergyCell" showIcon="left" />，你也可以直接連接小型的GT發電機，但功率必須足夠大以維持量子環的開機過程，直到它成功啟動轉而從ME網路汲取能量。

量子環只有每條邊的中心方塊才能連接[線纜](../items_blocks/cables.md)，一對量子環最多只能傳輸32個頻道。

<GameScene zoom="3" width="600">
  <ImportStructure src="../assets/structures/quantum_bridge.snbt" />
</GameScene>