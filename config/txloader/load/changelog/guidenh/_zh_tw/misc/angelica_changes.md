---
navigation:
  title: Angelica 變更
  parent: misc.md
  icon: eternalsingularity:combined_singularity:14
categories:
    - Miscellaneous Changes
author: Skorched
date: 2026-05-30
---

# Angelica 改動

如果你還不知道，<Color id="GREEN">Angelica</Color> 就是 GTNH 裡替代 Optifine 的方案。它整體改善了渲染表現，並且原生支援光影相容！

這個模組本身並不新，但 2.9 裡還是有一些變化。這裡還沒算上大量常規渲染最佳化和問題修復。

## Compact CTM 支援

這一條是寫給做貼圖的人看的！你可能知道，也可能不知道：以前光是想把玻璃做得好看，就要準備 <Color id="RED">47</Color> 張獨立貼圖！

現在 Angelica 內建支援了 <Color id="GREEN">Compact CTM</Color>。也就是說，每個方塊現在只需要做 5 個檔案，工作量直接減少到原來的 1/9 左右，檔案佔用也接近縮到 1/10，而視覺效果完全不打折。

## 高階顏色追蹤

> [!WARNING]
> 這項功能目前還沒有完整實裝進整包，相關工作仍在繼續。不過嘛，沒有一點提前劇透的更新，怎麼算更新呢

後臺已經有不少工作在推進，目標是讓 <Color id="GREEN">高階顏色追蹤</Color> 成為 GTNH 的預設表現。已經在用 Euphoria Patches 一類方案的人對這個概念應該不陌生；總之，$$\text{很快}^{TM}$$，它將會對任意光影提供完整支援（甚至可能不裝光影也行！）

<FloatingImage src="../assets/misc/lava.png" displayWidth="384">
  <ImageAnnotation>
    由岩漿生成的彩色照明
  </ImageAnnotation>
</FloatingImage>