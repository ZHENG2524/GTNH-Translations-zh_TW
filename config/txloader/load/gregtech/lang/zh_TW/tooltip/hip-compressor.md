熱等靜壓裝置在執行時升溫
當它達到最大溫度時,它會{color_danger:{bold:過熱!}}
只有讓機器完全冷卻後才能解決這個問題
當{color_danger:過熱時},配方的處理速度會大大降低
{hr}
一些合成配方{bold:需要}熱等靜壓裝置才能處理
如果機器在{color_danger:過熱}時啟動這些配方,配方將會被強制取消!
使用{color_name:熱感測器倉}來讀取當前的溫度
{hr}
更先進的線圈可以更好地控制熱量 - 裝置在過熱之前可以工作更長時間
裝置在執行時每秒以{color_hot:升溫}{color_hot:({var:heat}% x {var:coil_factor} ^ (線圈等級 - 1))}
裝置未執行時以每秒{color_cold:{var:base_cooling}%}的基礎速度{color_cold:冷卻}
冷卻速度自停機時起每秒鐘額外增加{color_cold:{var:cooling_increase}%}
{hr}
執行速度為同電壓單方塊機器的{color_speed:{var:speed}%}（{color_danger:過熱時為{var:overheated_speed}%}）
功率係數：只需要使用配方要求功率的{color_eu_usage:{var:eu}%}（{color_danger:過熱時為{var:overheated_eu}%} {EU/t}）
並行：每{color_tier:電壓}增加{color_parallel:{var:parallels}}（{color_danger:過熱時為{var:overheated_parallels}}）