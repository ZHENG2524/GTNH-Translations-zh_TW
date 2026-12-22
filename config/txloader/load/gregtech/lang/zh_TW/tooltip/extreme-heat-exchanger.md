輸入為{color_hot:岩漿}、{color_hot:熱冷卻液}、{color_hot:熱太陽能鹽}或{color_hot:電漿}
輸出為{color_cold:熔岩岩漿}、{color_cold:IC2冷卻液}、{color_cold:冷太陽能鹽}或{color_cold:熔融金屬}
過程中將蒸餾水轉化為{color_steam:過熱蒸汽}或{color_steam:超臨界蒸汽}
若高溫流體輸入速率超過特定{color_mechanic:閾值}，則輸出{color_steam:超臨界蒸汽}
{color_danger:蒸餾水耗盡時會立即爆炸}
{hr}
{color_hot:岩漿} | 超臨界閾值 {color_mechanic:80,000 {L}/s} | 最大輸入 {color_hot:160,000 {L}/s} | 最大輸出 {color_steam:640,000 {L}/t 超臨界蒸汽}
{color_hot:熱冷卻液} | 超臨界閾值 {color_mechanic:8,000 {L}/s} | 最大輸入 {color_hot:128,000 {L}/s} | 最大輸出 {color_steam:1,280,000 {L}/t 超臨界蒸汽}
{color_hot:熱太陽能鹽} | 超臨界閾值 {color_mechanic:1,600 {L}/s} | 最大輸入 {color_hot:3,200 {L}/s} | 最大輸出 {color_steam:160,000 {L}/t 超臨界蒸汽}
{hr}
{color_hot:電漿}無論輸入速率如何，始終輸出{color_steam:緻密超臨界蒸汽}
最大輸入與輸出速率取決於電漿的密度（{EU}/{L}）
{hr}
控制器中的電路能以降低蒸汽產量為代價來降低超臨界閾值
每超過1個電路，{color_mechanic:-150 {L}/s} 超臨界閾值和{color_steam:-1.5%}蒸汽輸出