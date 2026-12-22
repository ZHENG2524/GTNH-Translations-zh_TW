{aqua:{bold:淨水等級：}}{color_tier:{var:tier}}
需要用{color_name:{item:gregtech:gt.metaitem.01:32708}}將其連接到淨水廠才能進行工作
{hr}
每次循環的初始pH在{color_misc:{var:ph_min}} - {color_misc:{var:ph_max} pH}間波動
若循環結束時的pH值在{var:ph_neutral}±{color_misc:{var:ph_deviation} pH}範圍內，配方將始終成功
否則，配方將總是失敗
使用{color_name:{var:sensor}}來讀取當前pH值
為保證安全，pH低於0或高於14時機器將停機
{hr}
每{color_time:{var:interval}}tick，消耗所有特定倉室內的{color_name:{var:alkaline}}和{color_name:{var:acid}}
每個{color_name:{var:dust}}將pH值{color_mechanic:提升}{color_amount:{var:ph_per_dust} pH}
每{white:10 {L}}的{white:{var:acid}}將pH值{color_mechanic:降低}{color_amount:{var:ph_per_acid} pH}
{hr}
{aqua:{italic:淨化水的第四步是中和溶液至pH恰好等於7，使溶液呈惰性，除了水分子}}
{aqua:{italic:自身的兩性特性（既提供也接受氫離子）外，不再具備任何氫離子活性。}}
{aqua:{italic:土壤和地質中的酸與鹼會引起水的鹼度變化，從而導致其與敏感材料發生}}
{aqua:{italic:腐蝕性反應。因此，使用相應的中和劑來平衡水的pH值是必要的。}}