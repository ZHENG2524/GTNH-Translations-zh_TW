利用{EU}種植與收穫樹木
在控制器格子中放入{color_key:樹苗}，在輸入匯流排中放入{color_key:工具}
{hr}
不同的輸出需要不同的工具：
{color_key:原木}：{color_name:鋸子} {color_speed:（{var:tool_multiplier_logs_saw}倍）}、{color_name:電動鋸} {color_speed:（{var:tool_multiplier_logs_buzzsaw}倍）}、{color_name:鏈鋸} {color_speed:（{var:tool_multiplier_logs_chainsaw}倍）}
{color_key:樹苗}：{color_name:剪枝器} {color_speed:（{var:tool_multiplier_saplings_branch_cutter}倍）}、{color_name:林業剪枝器} {color_speed:（{var:tool_multiplier_saplings_grafter}倍）}
{color_key:樹葉}：{color_name:剪刀} {color_speed:（{var:tool_multiplier_leaves_shear}倍）}、{color_name:剪線鉗} {color_speed:（{var:tool_multiplier_leaves_wire_cutter}倍）}、{color_name:電動剪線鉗} {color_speed:（{var:tool_multiplier_leaves_electric_wire_cutter}倍）}
{color_key:果實}：{color_name:小刀} {color_speed:（{var:tool_multiplier_fruit_knife}倍）}
{color_note:可同時使用多種工具}
{hr}
工作固定耗時{color_time:{var:ticks_per_operation}}
{color_name:能源輸入等級}會進一步倍增產出
{color_amount:產出倍率等於：}{color_formula:2 * (等級^2) - (2 * 等級) + 5}