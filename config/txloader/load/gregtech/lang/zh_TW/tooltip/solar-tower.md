為未來貢獻綠色能源
在周圍建造 1-5 環{color_name:太陽能反射器}以產生熱量
太陽能反射器越多，熱量獲取越多，整體冷卻液吞吐量也越大
最大熱量為 {color_hot:100,000}，但達到該上限不會造成任何危險
{hr}
每 {var:cycle} 秒按 1:1 的比例將{color_cold:冷太陽能鹽}轉化為{color_hot:熱太陽能鹽}
每轉化 1{L}，熱量降低 1，直到熱量降至零
多餘的冷太陽能鹽不會被消耗
{hr}
僅當{color_hot:熱量}{color_formula: >= {var:threshold}} 且{color_efficiency:效率}{color_formula: = 100%}時才會發生轉化
效率初始為 {color_efficiency:0%}，每 10 秒提高 {color_efficiency:+1%}
{hr}
{color_hot:熱量效率}{color_formula: = 1 - (熱量 - {yellow:{var:center}})^{var:exp} / {var:coefficient}}，在 {yellow:{var:center}} 時達到峰值
{color_hot:每循環熱量}{color_formula: = 反射器數量 * {color_hot:熱量效率} * ({var:loss} + 2^(環數 - 1)) - {var:loss}}
{yellow:下雨時熱量獲取減半，夜晚時停止}