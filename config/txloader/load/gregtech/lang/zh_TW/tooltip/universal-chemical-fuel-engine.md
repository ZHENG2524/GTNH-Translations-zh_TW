燃燒！燃燒！燃燒！
使{yellow:助燃劑}與{color_key:燃氣}、{color_key:柴油}或{color_key:火箭燃料}反應，以最高{color_efficiency:150%}的效率發電
除{color_name:動力倉}的容量外，輸出功率沒有軟上限或硬上限
沒有助燃劑時不會發電
若{color_name:動力倉}已滿，或輸出功率超過動力倉吞吐量，多餘電力會被銷毀
{hr}
效率取決於{yellow:助燃劑}和{gold:燃料}的比例（{color_formula:R}）
助燃劑比例越高，效率越高
效率遵循指數曲線{color_formula:exp(-C / R) * {var:efficiency_ceiling}}，其中{color_formula:C}為燃料類型決定的常數
{color_key:燃氣/柴油}：{color_formula:C = {var:gas_coefficient}} | {color_key:火箭燃料}：{color_formula:C = {var:rocket_coefficient}}
{hr}
每秒產生{color_pollution:sqrt({EU/t})}點汙染