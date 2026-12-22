每次執行最多消耗{color_amount:{var:fuel_percent}%}的{color_name:燃料}
至少需要{color_amount:{var:min_helium}%}的{color_key:氦}儲量才能開始執行
{color_key:氦}可使熱交換器效率線性提升，滿容量時達到{color_amount:100%}
反應爐每次執行損失已儲存{color_key:氦}的{color_amount:{var:helium_lost}%}
消耗{color_eu_usage:{var:power} {EU/t}}，缺少{color_key:氦}時最多增至{color_amount:{var:power_penalty}倍}
{hr}
單次執行時長取決於反應爐填充水平
介於{color_amount:{var:min_time}秒}與{color_amount:{var:max_time}秒}之間
其中{color_amount:10%}為固定值，{color_amount:90%}遵循公式{aqua:y = 1 - (1 - x)^3}（{white:x}為填充比例）
每個維護問題使效率降低{color_amount:20%}
{hr}
提供{color_key:冷卻液}、{color_key:水}或同時提供兩者可加速配方，
每秒分別推進總配方時間的{color_amount:{var:coolant_speedup}%} / {color_amount:{var:water_speedup}%} / {color_amount:{var:total_speedup}%}
達到最大加速效果所需的流體量隨{color_key:TRISO燃料丸}數量變化
每顆燃料丸每刻消耗{color_amount:{var:coolant_per_ball}}{color_key:冷卻液}和{color_amount:{var:water_per_ball}}{color_key:蒸餾水}