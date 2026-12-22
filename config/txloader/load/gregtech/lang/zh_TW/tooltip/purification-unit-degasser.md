{aqua:{bold:淨水等級：}}{color_tier:{var:tier}}
需要用{color_name:{item:gregtech:gt.metaitem.01:32708}}將其連接到淨水廠才能進行工作
{hr}
操作開始時，{color_name:{var:control_hatch}}將輸出一個紅石訊號
為了推進處理過程，你需要解碼訊號所代表的操作
要解碼訊號，將訊號強度轉化為一個0-15的4位二進位數
將最低位標記為1，最高位標記為4
{hr}
{white:{bold:位 1: }}{color_misc:{bold:惰性氣體氣滌脫臭氧}}
若此位為開，你需要向機器輸入一種{color_name:惰性氣體}
要確定輸入哪一種惰性氣體，將位{color_misc:2-3}轉化為一個2位二進位數
0: {white:{var:gas0_amount} {L} {var:gas0}} / 1: {white:{var:gas1_amount} {L} {var:gas1}} / 2: {white:{var:gas2_amount} {L} {var:gas2}} / 3: {white:{var:gas3_amount} {L} {var:gas3}}
{hr}
{white:{bold:位 2: }}{color_misc:{bold:超導去離子}}
若此位為開，你需要向機器輸入{white:{var:supercon_amount} {L}}的{white:熔融超導粗胚}
使用更高階的超導粗胚可獲得額外產出
產出倍率：{tier-color-name:tier0}: {white:{var:mult0}x} / {tier-color-name:tier1}: {white:{var:mult1}x} / {tier-color-name:tier2}: {white:{var:mult2}x} / {tier-color-name:tier3}: {white:{var:mult3}x} / {tier-color-name:tier4}: {white:{var:mult4}x}
{hr}
{white:{bold:位 3: }}{color_misc:{bold:重力梯度真空提取}}
若此位為開，你需要加入{white:{var:catalyst_amount} {L}}的{white:{var:catalyst}}
{hr}
{white:{bold:位 4: }}{color_misc:{bold:塞爾多尼亞固定化處理}}
若此位為開，{color_note:忽略}所有其餘位並不要輸入任何東西
{hr}
{white:{bold:無任何位: }}{color_misc:{bold:機器過載}}
在罕見的情形下，機器可能過載並不輸出任何控制訊號
為避免機器受損，輸入{color_cold:{var:coolant_amount} {L}}的{color_cold:{var:coolant}}.
{hr}
要使配方成功，必須正確解碼整個控制訊號
輸入任何控制訊號未請求的流體將導致所有輸入消失
{hr}
{aqua:{italic:淨化水的倒數第二步，即第七步，是一個不規則的複雜過程序列，}}
{aqua:{italic:以去除此前步驟中淨化劑的所有殘留物質，包括高能離子、}}
{aqua:{italic:酸、澄清劑和氣體。根據除氣機對水的檢測結果，}}
{aqua:{italic:機器會請求不同的材料以完成以上列出的各個過程。}}