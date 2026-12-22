初次啟動時消耗{color_voltage:{var:startup_eu}}{color_tier:{EU/t}}，以{color_amount:100%}潔淨度空閒時消耗{color_voltage:{var:idle_eu}}{color_tier:{EU/t}} 
可以從{VNF:min_tier}能源倉中接受{TC:min_tier:{var:min_tier_amperage}A}電流輸入。
從 {VNF:min_tier_for_oc}開始可以超頻，潔淨度增長更快。
{hr}
{color_danger:警告：}
低於{color_loss:100%}潔淨度時，內部機器有機率丟失產物
每個維護問題降低{color_loss:{var:maint_penalty}%}最大潔淨度。
{color_note:內部機器產生的汙染會導致超淨間關機。}