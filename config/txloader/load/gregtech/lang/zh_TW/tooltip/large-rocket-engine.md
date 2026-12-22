燃燒{color_key:火箭燃料}發電（每秒至少 {var:min_fuel} {L}）
輸出功率沒有上限，僅受{white:動力倉}大小限制
但在 {color_eu_usage:{var:cap1} {EU/t}} 和 {color_eu_usage:{var:cap2} {EU/t}} 處存在會降低燃料效率的軟上限（未增壓）
{color_danger:未啟用時請勿放入火箭燃料——啟動時燃料將被銷毀！}
{hr}
燃燒過程還需要以下額外輸入：
每小時消耗 {color_amount:{var:lubricant_amount}L} 的{white:{var:lubricant}}（增壓時 ×{var:boost}）
每刻消耗相當於當前 {EU/t} {color_amount:{var:air_percent}%} 的{white:空氣}（僅透過進氣倉輸入）
每刻消耗相當於當前 {EU/t} {color_amount:{var:coolant_percent}%} 的{white:{var:coolant}}進行增壓（可選）
{hr}
若空氣耗盡，它將停機並需手動重啟
增壓會將軟上限分別提升至 {aqua:{var:cap1_boosted} {EU/t}} 和 {aqua:{var:cap2_boosted} {EU/t}}
預熱時間取決於當前輸出功率，為 {var:warmup_min}-{var:warmup_max} 秒
{hr}
每 {aqua:{var:pollution_unit} {EU/t}} 產生 {dark_purple:{var:pollution}} 汙染