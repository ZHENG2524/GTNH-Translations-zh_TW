{light_purple:並非維度！}
將元始物質轉化為反物質
使用螺絲刀禁用渲染
被動消耗 {var:base_consumption} + ({dark_aqua:反物質} * 1000)^(1.5 - {green:{bold:{underline:M}}}) {EU/t}
當內部為空時，消耗每刻衰減1%
每週期主動消耗 ({dark_aqua:反物質} * {var:active_base_mult})^(1.5 - {dark_purple:{bold:{underline:G}}}) {EU}以生產反物質
{hr}
工作週期：1秒
每週期記錄16個反物質倉中最低的反物質量
所有存量高於該最低量的倉室將會{red:失去差值的一半！}
若在一個週期內能量或元始物質耗盡，將{red:銷毀10%的反物質}
每個倉室每週期的基礎反物質產量為 (1/16) * ({dark_aqua:反物質}^(0.5 + {gold:{bold:{underline:C}}}))
每個倉室的實際產量為基礎產量乘以一個隨機數
該隨機數服從平均值為0.2 + {aqua:{bold:{underline:A}}}，方差為1的正態分佈
反物質的總產出可能為負！
{hr}
可提供穩定液以提升反物質生成效率
每一類穩定化同時只能使用一種流體
{green:{bold:{underline:M}}}{green:磁性穩定化} (每次執行消耗{dark_aqua:反物質量}^0.5 {L}的流體)
1. {fluid:molten.tengampurified} = {green:0.1}
2. {fluid:temporalfluid} = {green:0.2}
3. {fluid:molten.magmatter} = {green:0.3}
{dark_purple:{bold:{underline:G}}}{dark_purple:重力穩定化} (每次執行消耗{dark_aqua:反物質量}^0.5 {L}流體)
1. {fluid:molten.spacetime} = {dark_purple:0.05}
2. {fluid:spatialfluid} = {dark_purple:0.10}
3. {fluid:molten.eternity} = {dark_purple:0.15}
{gold:{bold:{underline:C}}}{gold:遏制穩定化} (每次執行消耗{dark_aqua:反物質量}^(2/7) {L}流體)
1. {fluid:molten.shirabon} = {gold:0.05}
2. {fluid:molten.magnetohydrodynamicallyconstrainedstarmatter} = {gold:0.10}
{aqua:{bold:{underline:A}}}{aqua:活化穩定化} (每次執行消耗{dark_aqua:反物質量}^(1/3) {L}流體)
1. {fluid:naquadah based liquid fuel mkv (depleted)} = {aqua:0.05}
2. {fluid:naquadah based liquid fuel mkvi (depleted)} = {aqua:0.10}