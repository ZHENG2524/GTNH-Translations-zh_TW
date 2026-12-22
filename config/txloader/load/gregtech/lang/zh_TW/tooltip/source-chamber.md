使用特定的{color_mechanic:粒子源材料}產生粒子束流
{lang:gtnhlanth.tt.beaminfo}
{hr}
NEI顯示{color_mechanic:粒子源材料}列表及屬性
所有配方持續時間均為1秒，產出1個束流包
在{color_eu_usage:需求{EU/t}}之上，提高輸入功率會使能量漸進地接近{light_purple:最大材料能量}
{hr}
粒子束流具有{dark_purple:類型}、{blue:能量}、{dark_green:聚焦}和{gold:通量}
{dark_purple:類型}決定電荷、靜質量和{blue:最大粒子能量}
{blue:能量}代表粒子束流攜帶的能量，單位為電子伏特（eV）
{dark_green:聚焦}代表粒子束流的寬度
{gold:通量}代表粒子束流中每包的粒子數量
{hr}
{blue:輸出束流能量}{color_formula: = min({blue:最大粒子能量}, {color_note:aeV})}
其中 {color_note:aeV}{color_formula: = {light_purple:最大材料能量} * (1 - 1.001^({blue:-能量比率} × ({color_eu_usage:提供的 {EU/t}} - {color_eu_usage:需求的 {EU/t}})))}