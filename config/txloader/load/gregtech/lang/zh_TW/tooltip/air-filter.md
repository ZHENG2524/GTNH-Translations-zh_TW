控制器中需要一個{color_name:渦輪轉子}
工作範圍：{color_range:{var:chunk_size}x{var:chunk_size}}區塊
工作時消耗{color_voltage:{var:eu_usage}} {color_tier:{EU/t}}
{hr}
每個{color_name:消聲倉}每秒減少汙染值（淨化量）為：
{color_amount:{var:global_multiplier} * B * 渦輪效率 * 向下取整({var:scaling_factor}^消聲倉等級)}
（工作範圍內單區塊）
- 此控制器的機器等級增益值（B）為{color_amount:{var:tier_bonus}}
- 渦輪效率即{color_name:渦輪轉子}效率
- 消聲倉等級由{color_name:能源倉}等級限制
{hr}
在{color_name:輸入匯流排}中放入{color_key:吸附過濾網}，可使淨化效率變為{color_amount:{var:boost_per_filter}倍}
每個過濾網可使用{color_time:{var:filter_lifespan}}秒
每個維護問題降低{color_amount:{var:maint_penalty}%}淨化量