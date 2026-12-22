三種模式：{light_purple:輕型} | {blue:標準} | {dark_green:重型}
{hr}
每點{color_name:渦輪總等級}提供{color_parallel:{var:parallels}並行}
{color_speed:{var:speed}%執行速度}
{color_efficiency:{var:eu_eff}% {EU}消耗}
{color_name:非巨型渦輪}效果會降低……
每級{color_name:結構}獲得{var:slots_per_tier}個{color_name:渦輪槽位}
執行需要{aqua:(配方等級 * {var:fluid_per_tier} {L}/s)}的{color_key:煤油}
改為提供{color_key:生物催化推進液}，可使並行數變為{color_parallel:{var:tier2_mult}倍}
{color_note:超頻上限為倉室等級 + 1}
{hr}
{light_purple:輕型模式}：
- {color_speed:+{var:light_speed}%速度加成}
- 最大配方等級為{aqua:(電壓等級 - {var:light_offset})}
{hr}
{blue:標準模式}：無變化
{hr}
{dark_green:重型模式}：需要{color_key:生物催化推進液}
- {color_parallel:並行數}除以{color_parallel:{var:heavy_div}}
- {red:能耗}乘以{red:{var:heavy_eu}}
- {light_purple:超頻無上限}
- 部分配方{dark_red:必須}使用{dark_green:重型模式}