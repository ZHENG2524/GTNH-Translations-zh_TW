加速粒子束流，以使其透過相對論性拉莫爾效應產生光子束流
因此電中性{dark_purple:粒子}和{dark_green:聚焦}低於25的束流不受影響
{lang:gtnhlanth.tt.beaminfo}
{hr}
執行需要消耗{color_amount:32,000 {var:fluidUnit}/s}的{color_cold:冷卻劑}，並返回{color_hot:熱冷卻劑}
{lang:gtnhlanth.tt.coolant.oxygen}
{lang:gtnhlanth.tt.coolant.nitrogen}
{lang:gtnhlanth.tt.coolant.coolant}
{lang:gtnhlanth.tt.coolant.Scoolant}
{hr}
提升功率可提升{gold:輸出束流通量}
使用溫度更低的{aqua:冷卻液}能降低{dark_green:束流聚焦}的損耗
升級{light_purple:天線機械方塊}的等級以提升機器效能
以下公式中的所有{blue:能量}單位必須為千電子伏特（keV）
{hr}
{blue:輸出束流能量}{color_formula: = {color_note:IR} * {color_note:功率係數}}
其中 {color_note:IR}{color_formula: = ({blue:輸入束流能量})^(1.13 * ({light_purple:天線等級})^(4/9)) / 40,000,000}
且 {color_note:功率係數}{color_formula: = 1 - 0.15^({color_eu_usage:總輸入{EU/t}} / (30,384 * ({light_purple:天線等級})^2.5))}
{hr}
若 {dark_green:輸入束流聚焦} > {color_note:機器聚焦}，則 {dark_green:輸出束流聚焦}{color_formula: = ({dark_green:輸入束流聚焦} + {color_note:機器聚焦}) / 2.5}
若 {dark_green:輸入束流聚焦} ≤ {color_note:機器聚焦}，則 {dark_green:輸出束流聚焦}{color_formula: = {dark_green:輸入束流聚焦} * {color_note:機器聚焦} / 100}
其中 {color_note:機器聚焦}{color_formula: = max(10, min(90, 1.5^(12 - {color_cold:冷卻劑溫度}/40)))}
{hr}
{gold:輸出束流通量}{color_formula: = floor( 2.5^({light_purple:天線等級}) * sqrt({color_eu_usage:總輸入{EU/t}}) * {gold:輸入束流通量} / 15,000)}