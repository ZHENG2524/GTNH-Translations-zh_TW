---
navigation:
  title: 坩堝過載削弱
  parent: magic.md
  icon: Thaumcraft:blockMetalDevice
categories:
    - Magic Changes
date: 2026-06-10
---

# 過量坩堝削弱

神秘時代的 <ItemLink id="Thaumcraft:blockMetalDevice"/> <ItemImage id="Thaumcraft:blockMetalDevice"/> 現在在 <Color id="RED">越是過量填充</Color> 時，會以更快速度 <Color id="RED">分解源質</Color>。

從總源質達到 <Color id="BLUE">200</Color> 開始，它不再是固定速度衰減，而是會按 <Color id="RED">總源質量的一定百分比</Color> 進行分解，並且會優先拆解複合要素。這個比例會隨內容量緩慢升高，在總源質達到 <Color id="BLUE">1000</Color> 時變為每秒 <Color id="RED">4.2%</Color>，相當於原本 <Color id="BLUE">100</Color> 這一軟上限的 10 倍。

<FunctionGraph xMax="1200" width="380" title="每秒分解的源質量" xLabel="坩堝內源質量" yLabel="每秒分解的源質量">
  <Function expr="0.2" color="#4488FF" label="未溢位衰減（0.2 / s）" domain="0..100"/>
  <Function expr="4.2" color="#44FF44" label="原版溢位衰減（4.2 / s）" domain="100..200"/>
  <Function expr="4.2 + 0.000042x^2" color="#FFFF22" label="遞增溢位衰減（4.2 + 0.000042x^2 / s）" domain="200..1000"/>
  <Function expr="4.2 + 0.042x" color="#FF2222" label="最大溢位衰減（4.2 + 0.042x / s）" domain="1000..1200"/>
</FunctionGraph>