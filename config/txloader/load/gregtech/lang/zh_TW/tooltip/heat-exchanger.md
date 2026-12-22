高溫流體：{color_hot:{fluid:lava}}、{color_hot:{fluid:ic2hotcoolant}}、{color_hot:{fluid:molten.solarsalthot}}
冷卻後變為：{color_cold:{fluid:ic2pahoehoelava}}、{color_cold:{fluid:ic2coolant}}、{color_cold:{fluid:molten.solarsaltcold}}
將{color_name:蒸餾水}轉化為{color_steam:蒸汽}
高溫流體輸入速率達到{color_note:過熱閾值}時，改為生成一半數量的{color_steam:過熱蒸汽}
{color_danger:蒸餾水耗盡{var:explode_seconds}秒後會爆炸}
{hr}
{color_hot:{fluid:lava}}：過熱閾值{color_hot:{var:lava_threshold} {L}/s}：最大輸入{color_hot:{var:lava_max_input} {L}/s}：最大輸出{color_steam:{var:lava_max_output} {L}/t的過熱蒸汽}
{color_hot:{fluid:ic2hotcoolant}}：過熱閾值{color_hot:{var:coolant_threshold} {L}/s}：最大輸入{color_hot:{var:coolant_max_input} {L}/s}：最大輸出{color_steam:{var:coolant_max_output} {L}/t的過熱蒸汽}
{color_hot:{fluid:molten.solarsalthot}}：過熱閾值{color_hot:{var:salt_threshold} {L}/s}：最大輸入{color_hot:{var:salt_max_input} {L}/s}：最大輸出{color_steam:{var:salt_max_output} {L}/t的過熱蒸汽}
{hr}
控制器中{color_name:程式設計電路}的編號每比{var:min_circuit}提升1，閾值降低{color_amount:{var:threshold_reduction}%}並減少{color_loss:{var:steam_penalty}%}的蒸汽輸出量