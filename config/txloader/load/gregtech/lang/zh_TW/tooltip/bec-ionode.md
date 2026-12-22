在{gold:{item:gregtech:gt.blockmachines:15756}}之間傳送物品。
配方邏輯與其他所有多方塊結構相同。
凝聚態物質並非啟動配方的必要條件。
使用{gold:{item:gregtech:gt.blockmachines:15481}}將其與{gold:{item:gregtech:gt.blockmachines:15756}}關聯。
{dark_gray:{hr}}
配方中的每個物品格子都有一個關聯的奈米蜂群等級。
傳送節點若要處理某個物品格子，必須接收到相同或更高等級的奈米蜂群。
多餘的奈米蜂群會線性提升配方的製作速度。
提供的奈米蜂群等級高於請求等級時，處理速度將減慢{italic:2^(提供等級 - 請求等級)}倍。
此多方塊結構的{EU/t}即使在其暫停、停滯或減速時也保持恆定。
每個並行處理的配方都會線性地增加{EU/t}。
此多方塊結構不會超頻。
{dark_gray:{hr}}
最高和最低並行數可在參數中配置，以保證準確的配方時間
可以透過{gold:{lang:GT5U.gui.text.bec-speed-divisor}}參數強制減速，以匹配較慢的自動化。
{dark_gray:{hr}}
{gold:{item:gregtech:gt.blockmachines:15758}}可用於探測傳送節點所請求的奈米蜂群。
{gold:{item:gregtech:gt.blockmachines:15759}}可用於暫時暫停傳送節點。