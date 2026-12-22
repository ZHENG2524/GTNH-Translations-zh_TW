---
navigation:
  parent: /ae2_mechanics_index.md
  title: 輸入、輸出與儲存
  icon: appliedenergistics2:item.ItemMultiPart:240
item_ids:
- appliedenergistics2:item.ItemMultiPart:260
- ae2fc:part_fluid_export
- thaumicenergistics:part.base:3
- appliedenergistics2:item.ItemMultiPart:240
- ae2fc:part_fluid_import
- thaumicenergistics:part.base
- appliedenergistics2:item.ItemMultiPart:220
- ae2fc:part_fluid_storage_bus
- thaumicenergistics:part.base:2
---

{/* 此頁面內容大多應該移入物品單獨頁面，需要重構 */}


# 輸入、輸出與儲存

# 「輸入」與「輸出」、「讀取」與「寫入」
在AE系統中，所有的「輸入」與「輸出」字樣針對的物件都是ME網路本身，「輸入」意為輸入進ME網路，「輸出」則是從ME網路中輸出到外界。例如，ME輸出匯流排的作用就是將ME網路的內容物輸出到外界。

「讀取」與「寫入」的概念是以ME網路為主體，讀取是ME網路讀取他人，寫入是ME網路寫入他人，「唯讀」與「只寫」同理。例如，當一個網路中的儲存匯流排被設定為「唯讀」，馬上該ME網路只能讀取該儲存匯流排的目標，不能將內容物放入其中，「只寫」反之。

# 匯流排
AE提供了[線纜](../items_blocks/cables.md)子部件來承擔ME網路與外界的物流互動功能。
## 輸入匯流排與輸出匯流排
<ItemLink id="appliedenergistics2:item.ItemMultiPart:240" showIcon="left" /> 、<ItemLink id="ae2fc:part_fluid_import" showIcon="left" /> 、<ItemLink id="appliedenergistics2:item.ItemMultiPart:260" showIcon="left" /> 和<ItemLink id="ae2fc:part_fluid_export" showIcon="left" />可以在AE儲存與外部容器之間進行物品或流體的互動 。

將它們貼在容器相鄰的線纜上即可在ME網路與外部容器間進行物品與流體的交換。

<GameScene zoom="4" width="300" rotateX="-10" rotateY="0">
    <ImportStructure src="../assets/structures/io_system_import_export.snbt" />
</GameScene>

在GTNH中，ME匯流排可以和GT的輸出、輸入倉室互動，遵守以下規則：
* ME物品匯流排<Color id="Red">只有</Color>貼在GT匯流排正面時才能與之互動物品。
* Me物品匯流排<Color id="Red">只有</Color>貼在GT流體倉正面時才能與之互動物品。
* ME流體匯流排貼在GT流體倉的任意面都能與之互動流體。

## 儲存匯流排
<ItemLink id="appliedenergistics2:item.ItemMultiPart:220" showIcon="left" /> 和<ItemLink id="ae2fc:part_fluid_storage_bus" showIcon="left" />可以將附著的容器中的物品或流體讀取到ME網路中，就像給AE儲存加了個「行動硬碟」。

<GameScene zoom="4" width="300" rotateX="-10" rotateY="0">
    <ImportStructure src="../assets/structures/io_system_storage_bus.snbt" />
</GameScene>

當玩家第一次撿起儲存匯流排時會獲得成就「<Color color="#b300ff">無限潛能</Color>」，這是應用能源2作者對儲存匯流排的評價。儲存匯流排的用途遠不止引入外部儲存這麼簡單，在GTNH中它們更是在自動化中佔有重要地位。

## 其他匯流排
GTNH給AE新增了源質匯流排以支援對神秘時代4的支援。你可以利用AE系統進行神秘時代源質的儲存與自動化。
詳見<ItemLink id="thaumicenergistics:part.base" showIcon="left" /> 、<ItemLink id="thaumicenergistics:part.base:3" showIcon="left" /> 和<ItemLink id="thaumicenergistics:part.base:2" showIcon="left" /> 。
# 儲存優先順序
所有儲存匯流排都可以在UI右上角調整其優先順序。在ME網路中，優先順序值是整數，值越大則物流系統更傾向於將物品或流體存入該處，值越小則物流系統更傾向於優先輸出或使用該處的物品或流體。

下面的例子可以讓你更釐清概念，假設網路中有兩個分別貼有不同優先順序儲存匯流排的箱子，它們都各裝有一個石頭：
* 當你向ME網路輸入石頭，AE會將石頭存入優先順序高的箱子中。
* 當你從ME網路中拿出石頭，AE會先從優先順序低的箱子中提取石頭。
* 當你利用[自動合成](./autocrafting.md)合成需要石頭作為材料的訂單時，AE會先使用優先順序低的箱子中的石頭。

除了儲存匯流排，<ItemLink id="appliedenergistics2:tile.BlockDrive" showIcon="left" />也可以調整優先順序。
# 升級卡
所有的ME匯流排都可以向其中新增[升級卡](./upgrade_card.md)以獲得更多功能調整。將滑鼠移至匯流排UI右上角的卡槽處可以看到該匯流排支援哪些升級卡，不同升級卡自身的描述中也列出了適用它的匯流排類型。