每24小時損失總儲量1%的能量。
被動損耗上限為每個{VNF:minWirelessCapacitorTier}電容{red:{var:maxPassiveDrain}} {EU/t}
此後電容每提高1級，被動損耗增加{color_danger:{var:wirelessCapPassiveDrainTierMultiplier}}倍
被動損耗還需乘以當前維護問題數方為實際損耗。
{hr}
外圍玻璃等級為最高電容等級-{var:glassTiersBelowCellAllowed}
新增更多或更換更好的電容可提升電容庫容量
{hr}
使用螺絲刀右擊啟用無線模式
僅在多方塊結構中有{TC:minWirelessCapacitorTier:{VN:minWirelessCapacitorTier}+}電容時方可啟用無線模式。
啟用後每{blue:{var:rebalanceTicks}}刻，電容庫會嘗試與
無線{EU}網路進行再平衡。
當電容庫中能量低於{red:{var:wirelessEuCap}}（{VNF:minWirelessCapacitorTier}）{EU}時
將會從網路中抽取能量輸入電容庫中。
超出此閾值時，則會從電容庫中抽取{dark_red:{bold:{underline:全部多餘}}}{EU}並輸入到無線網路
這可能會搞壞你的基地，小心點
電容等級每提高1級，此閾值增加{color_danger:{var:wirelessCapTierMultiplier}}倍