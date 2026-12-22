透過電場加速粒子束，使其獲得更高能量
因此電中性{color_mechanic:粒子}不受影響
{lang:gtnhlanth.tt.beaminfo}
{hr}
執行需要消耗{aqua:長度 * 1,000 {var:fluidUnit}/s}的{aqua:冷卻劑}，並返回{red:熱冷卻劑}
{lang:gtnhlanth.tt.coolant.oxygen}
{lang:gtnhlanth.tt.coolant.nitrogen}
{lang:gtnhlanth.tt.coolant.coolant}
{lang:gtnhlanth.tt.coolant.Scoolant}
{hr}
增加結構長度/能量輸入會提升{blue:輸出束流能量}，但會降低{dark_green:輸出束流聚焦}
使用溫度更低的{aqua:冷卻液}能降低{dark_green:束流聚焦}的損耗
{hr}
{blue:輸出束流能量}{color_formula: = max(}{color_note:V}{white:, 50) * 10^}{color_note:IE}
其中{color_note:V}{color_formula: = 0.25 * (長度 - 1) * cbrt({color_eu_usage:提供的{EU/t}})}
且{color_note:IE}{color_formula: = 1 + min({blue:輸入束流能量}, 7500) / }{blue:最大粒子能量}
{hr}
{dark_green:輸出束流聚焦}{color_formula: = ({dark_green:輸入束流聚焦} + {color_note:機器聚焦度})/2}，若{dark_green:輸入束流聚焦}{color_formula: > {color_note:機器聚焦度}}
{dark_green:輸出束流聚焦}{color_formula: = {dark_green:輸入束流聚焦} * {color_note:機器聚焦度}/100}，若{dark_green:輸入束流聚焦}{color_formula: <= {color_note:機器聚焦度}}
其中{color_note:機器聚焦度}{color_formula: = min(90, max(5, (-0.9 * (長度-1) * 1.1^(0.2 * {aqua:冷卻劑溫度}) + 110)))}