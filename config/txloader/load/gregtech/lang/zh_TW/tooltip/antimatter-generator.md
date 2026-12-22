如同身處2205年一般湮滅反物質！
{hr}
透過將{gold:物質}與{aqua:半穩定反物質}反應發電
湮滅反應會消耗等量的{gold:物質}與{aqua:反物質}
每個處理循環均消耗{gold:所有輸入}
{red:所有無效流體都會被清空！}
工作週期為1tick，每5秒會自動檢測{gold:輸入}
{aqua:反物質}與{gold:物質}的數量不平衡{red:會降低效率！}
效率公式：Min({aqua:反物質量}/{gold:物質量}，{gold:物質量}/{aqua:反物質量})
產生的多餘{EU}將會{red:湮滅！}
每個週期最多產出{green:{var:max_output}} {EU}
{hr}
能量產出公式：{green:{bold:{underline:A}}} * ({aqua:反物質} ^ {gold:{bold:{underline:E}}}) {EU}/週期
{green:{bold:{underline:A}}}{green:反物質基礎發電量}：{green:{var:fuel_value}} {EU}/{L}
{gold:{bold:{underline:E}}}{gold:能量產出增益}：
1. {fluid:molten.copper}：{gold:1.00}
2. {fluid:molten.superconductoruivbase}：{gold:1.02}
3. {fluid:molten.superconductorumvbase}：{gold:1.03}
{hr}
使用螺絲刀將輸出模式切換至無線網路
無線模式需要{fluid:molten.superconductorumvbase}才能工作
無線模式下仍受動力倉容量限制