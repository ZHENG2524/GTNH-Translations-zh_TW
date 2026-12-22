利用TRISO燃料球的放射性衰變加熱冷卻液
需要至少{gold:{var:min_pebbles}顆燃料球}和{yellow:{var:helium} {L}氦}才能開始執行
燃料球數量低於最大值{var:max_pebbles}時，效率會降低
{hr}
效率越低，能耗越高，熱冷卻液產量越少
{color_eu_usage:能耗（{EU/t}）}{color_formula: = {var:power_usage} / 效率}
{color_hot:熱冷卻液（{L}/t）}{color_formula: = {var:coolant_rate} * 效率}
{hr}
一次執行持續{light_purple:{var:duration}小時}，與燃料球數量無關
開始時消耗最多{gold:{var:consumption}%}的已儲存{gold:燃料球}及所有{yellow:氦}
結束時輸出燃耗殆盡的TRISO燃料球
執行過程中耗盡冷卻液不會造成後果