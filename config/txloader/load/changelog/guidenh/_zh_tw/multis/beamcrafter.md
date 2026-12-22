---
item_ids:
  - gregtech:gt.blockmachines:3015
navigation:
  title: 束流合成器
  parent: multis.md
  icon: gregtech:gt.blockmachines:3015
categories:
    - New Multiblocks
author: Skorched
date: 2026-05-25
---

# 束流合成器

<GameScene wrap="square" align="right">
  <ImportStructureLib controller="gregtech:gt.blockmachines:3015" />
</GameScene>

<Color id="GREEN">束流合成器</Color> 是一臺 ZPM 級多方塊，它會利用來自其他裝置的粒子束去轟擊輸入中的流體，從而合成出其他產物。

<br clear="all"/>

## 搭建：

束流合成器本身是一個獨立的多方塊，不像束流線那樣由一整串裝置組成。束流線管道用於把生成出來的粒子束匯入 <ItemLink id="gregtech:gt.blockmachines:10503"/><ItemImage id="gregtech:gt.blockmachines:10503"/>。這些管道的長度不會影響機器屬性，也不會影響粒子束本身。

### 需要：

- 1 個 <ItemLink id="gregtech:gt.blockmachines:3015"/><ItemImage id="gregtech:gt.blockmachines:3015"/>
- 224-228 個 <ItemLink id="gtnhlanth:casing.shielded_accelerator"/><ItemImage id="gtnhlanth:casing.shielded_accelerator"/>
- 26 個等級玻璃（任意等級） <ItemImage id="bartworks:BW_GlasBlocks:5"/>
- 16 個 <ItemLink id="gregtech:gt.blockcasings3:10"/><ItemImage id="gregtech:gt.blockcasings3:10"/>
- 2 個 <ItemLink id="gregtech:gt.blockmachines:10503"/><ItemImage id="gregtech:gt.blockmachines:10503"/>
- 1+ 個能源倉（任意對撞機機械方塊） <ItemImage id="gregtech:gt.blockmachines:40"/>
- 0+ 個輸入匯流排（任意對撞機機械方塊） <ItemImage id="gregtech:gt.blockmachines:70"/>
- 0+ 個輸入倉（任意對撞機機械方塊） <ItemImage id="gregtech:gt.blockmachines:50"/>
- 0+ 個輸出匯流排（任意對撞機機械方塊） <ItemImage id="gregtech:gt.blockmachines:80"/>
- 0+ 個輸出倉（任意對撞機機械方塊） <ItemImage id="gregtech:gt.blockmachines:60"/>

## 使用：

當機器檢測到輸入的物品和流體組成了有效配方時，就會開始工作。只有從這一刻起，束流合成器才會開始透過束流線輸入倉接收粒子束。如果粒子束中含有正確的粒子，它們就會被消耗並為配方推進進度。

即使粒子束中斷，配方本身也 __不會__ 取消，但進度會暫停。只要配方處於執行中，機器就會持續耗電，不管當前實際輸入了多少粒子。

機器可以快取粒子，但只有在執行時才行；否則它不會接受粒子輸入。

## 束流路由：

除了束流合成器本體外，這次還新增了 3 臺專門用於束流路由的物流多方塊：<Color id="GREEN">束流反射鏡</Color>、<Color id="RED">束流分流器</Color> 和 <Color id="BLUE">束流穩定器</Color>。

- <Color id="GREEN">束流反射鏡</Color><ItemImage id="gregtech:gt.blockmachines:3016"/> - 可以把束流旋轉 90 度或 180 度
- <Color id="RED">束流分流器</Color> <ItemImage id="gregtech:gt.blockmachines:3017"/> - 可以把混合粒子包組成的束流拆成 4 條可配置的獨立線路
- <Color id="BLUE">束流穩定器</Color> <ItemImage id="gregtech:gt.blockmachines:3018"/> - 充當一個小型快取，把斷續但高流量的束流轉換成穩定、較低流量的連續束流