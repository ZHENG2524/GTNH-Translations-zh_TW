（溶）解您所有煩惱！
{hr}
可消耗一種{aqua:鹼}來提升{color_mechanic:效率}：
{aqua:{var:sodium_hydroxide_rate}/min}的{aqua:氫氧化鈉}：{color_mechanic:{var:sodium_hydroxide_eff}%}
{aqua:{var:potassium_hydroxide_rate}/min}的{aqua:氫氧化鉀}：{color_mechanic:{var:potassium_hydroxide_eff}%}
{aqua:{var:caesium_hydroxide_rate}/min}的{aqua:氫氧化銫}：{color_mechanic:{var:caesium_hydroxide_eff}%}
{aqua:{var:francium_hydroxide_rate}/min}的{aqua:氫氧化鍅}：{color_mechanic:{var:francium_hydroxide_eff}%}
{hr}
燃燒酸液時產生{dark_green:毒性殘留物}。
若{dark_green:毒性殘留物}超過{dark_aqua:容量}，該多方塊結構將{color_danger:爆炸}！
每刻，{dark_green:毒性殘留物}增加量為：{green:0.05 * 基礎燃料熱值({EU}/{L})^0.8 * 燃料消耗量({L}) * rand({var:residue_rand_min}, {var:residue_rand_max})}
每刻，{dark_green:毒性殘留物}減少量為：{green:基礎衰減 * 衰減增益 * 毒性殘留物^0.08}
{yellow:當多方塊結構停用時，殘留物衰減速度降低為原來的1/10}
{hr}
最多放入{blue:{var:robot_arm_amount_for_decay_boost}個機械臂}以提升{blue:衰減增益}：
{white:衰減增益 =} {green:sqrt(機械臂數量) * N^(機械臂等級 - 1)}，其中{green:N={var:robot_arm_bonus_low}}（{tier-color:arm_tier_low:{VN:arm_tier_low}-}）或{green:N={var:robot_arm_bonus_high}}（{tier-color:arm_tier_high:{VN:arm_tier_high}+}）
每分鐘，有{green:機械臂數量 / (45 * (機械臂等級 + 1))}的機率損毀其中{blue:一個機械臂}。
{hr}
該結構分為{color_mode:3個等級}，等級決定{blue:基礎衰減}與{dark_aqua:容量}：
{color_mode:T1}：{color_mode:強化無機機械方塊}：{blue:{var:tier1_decay}}：{dark_aqua:{var:tier1_capacity}}
{color_mode:T2}：{color_mode:精密靜止機械方塊}：{blue:{var:tier2_decay}}：{dark_aqua:{var:tier2_capacity}}
{color_mode:T3}：{color_mode:終極靜態機械方塊}：{blue:{var:tier3_decay}}：{dark_aqua:{var:tier3_capacity}}