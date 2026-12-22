將粒子加速到極高的能量，然後讓它們對撞，生成新粒子
電中性粒子不受影響
設定{color_electron_volt:目標束流能量}（最高{color_electron_volt:{var:max_energy} {TeV}}）與{light_purple:最大循環次數}
每秒循環一次
{hr}
{color_mode:加速器模式}
在大型強子對撞機的小環裡加速束流
加速器模式下，每次循環會將{color_electron_volt:束流能量}提升：{color_eu_usage:循環內消耗的{EU}數} * {color_electron_volt:{var:ev_per_eu} {eV}} / {gold:束流通量}
直到當前束流能量達到{color_electron_volt:目標束流能量}，或是當前循環次數達到設定的{light_purple:最大循環次數}
若當前束流能量已經達到{color_electron_volt:目標束流能量}，則每次循環將當前{gold:束流通量}增加{color_formula:{var:rate_gain}} * 當前{gold:束流通量}
但若當前{gold:束流通量}超過{color_formula:{var:nerf_cutoff}}，改為將當前束流通量增加({color_formula:{var:rate_gain}} * {gold:束流通量})^{dark_red:{var:nerf_power}}
{color_eu_usage:功耗}消耗的初始值為每{gold:束流通量}{color_amperage:1A} {VNF:tier}，並隨{light_purple:已完成循環次數}以二次方增長
{color_eu_usage:功耗P} = ({color_amperage:1A} {VNF:tier}) * {gold:當前束流通量R} * ({light_purple:已完成的循環數N}+1)^2
當前循環次數達到設定的{light_purple:最大循環次數}時，自動切換至對撞機模式
{hr}
{color_mode:對撞機模式}
將束流分為{color_formula:兩股}，沿相反方向發射入大型強子對撞機的大環，讓它們在那裡對撞並生成新粒子
{color_electron_volt:對撞能量}是{color_electron_volt:束流能量}的{color_formula:{var:collision_multiplier}}倍
若{color_electron_volt:對撞能量}超過了某種粒子的靜質量，這種粒子將會開始出現在輸出裡
{color_name:過濾式束流輸出倉}和機率表允許你檢查可能的輸出名單，並過濾它們
{hr}
{color_mode:增幅流體}
{color_name:增幅流體}可提高{gold:束流通量}超過{color_formula:{var:nerf_cutoff}}後的{dark_red:縮放指數}
{color_name:無流體}：{dark_red:{var:nerf_power}}
{color_name:{fluid:quarkgluonplasma}}：{dark_red:{var:nerf_power_qgp}}
{color_name:{fluid:molten.magmatter}}：{dark_red:{var:nerf_power_magmatter}}
使用增幅流體時，{color_electron_volt:束流能量}立即設為{color_electron_volt:{var:max_energy} {TeV}}，每次循環消耗{gold:束流通量 {L}}的流體
若提供的{color_name:增幅流體}發生變化，束流必須重新加速
{hr}
大型強子對撞機一共有四個模組，透過模組頂部的字母標識：
{aqua:E - 電磁相互作用} - 帶電物質感測器（{aqua:CMS}）
{dark_green:W - 弱相互作用} - 進階全輕子吸收阱（{dark_green:ATLAS}）
{white:S - 強相互作用} - 絕對晶格整合色動力封裝器（{white:ALICE}）
{dark_purple:G - 引力相互作用} - 定域視界曲率約束器（{dark_purple:LHCb}）