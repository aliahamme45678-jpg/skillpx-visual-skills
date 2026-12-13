# 图像处理 · Image processing

[← 全部 27 项 / Gallery](README.md) · [中文](../README.md) · [English](../README.en.md)

[人像换背景](#portrait-background) · [图片修复](#photo-repair) · [图片翻译](#image-translation) · [场景置换](#scene-replacement) · [立体展示图](#garment-volume) · [提取平铺图](#flat-lay) · [换面料](#fabric-swap) · [细节放大](#detail-macro)

素材和成图均由 Agent 原生工具生成。展开指令，在仓库根目录运行，脚本只做离线准备。把输出的 `prompt` 和按顺序列出的参考图一起交给 Agent。反推提示词只需看图分析。

All images here are AI-generated. Run a command from the repository root to prepare the brief offline. Pass the resulting `prompt` and references in order to your agent’s native image tool. For image-to-prompt tasks, follow the inspection instructions instead. The WebP files are compressed for display. Reruns may differ.

<a name="portrait-background"></a>

## 人像换背景 · Portrait background swap

<table>
<tr>
<td width="50%" align="center"><a href="wearer.webp"><img src="wearer.webp" alt="人物 · Wearer"></a><br>人物 · Wearer</td>
<td width="50%" align="center"><a href="portrait-background.webp"><img src="portrait-background.webp" alt="人像换背景 · Portrait background swap"></a><br>人像换背景 · Portrait background swap</td>
</tr>
</table>

从全身棚拍取头肩构图，换成暖色走廊。放大观察头发与背景交界处。

Reframe a studio portrait against a warm, defocused corridor. Check the edges of the curls.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py portrait-background --mode prompt --brief "3:4 头像照。只把人物身后的浅蓝棚景替换成暖调的虚焦琥珀色玻璃廊道，保留原来光向和卷发细节。裁成头肩近景，保留完整头顶及浅色圆领。" --ref examples/wearer.webp
```

</details>

[工作流 / Skill](../image-processing/portrait-background/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="photo-repair"></a>

## 图片修复 · Photo restoration

<table>
<tr>
<td width="50%" align="center"><a href="harbor.webp"><img src="harbor.webp" alt="模拟旧照 · Simulated print"></a><br>模拟旧照 · Simulated print</td>
<td width="50%" align="center"><a href="photo-repair.webp"><img src="photo-repair.webp" alt="图片修复 · Photo restoration"></a><br>图片修复 · Photo restoration</td>
</tr>
</table>

输入是一张模拟破损的生成图。对照斜向折痕、云层和海平线。修补处是推断，不能用来证明历史细节。

This simulated print has an artificial crease. Compare the clouds and horizon. Repaired areas are inferred.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py photo-repair --mode prompt --brief "修复这张 1:1 黑白照片。去掉从左上到右下的斜折痕，清理天空的白点与划痕。保留灯塔、系泊的小船、绳索、海岸线、云层光照和胶片颗粒，不上色。" --ref examples/harbor.webp
```

</details>

[工作流 / Skill](../image-processing/photo-repair/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="image-translation"></a>

## 图片翻译 · In-image translation

<table>
<tr>
<td width="50%" align="center"><a href="poster-design.webp"><img src="poster-design.webp" alt="原海报 · Poster"></a><br>原海报 · Poster</td>
<td width="50%" align="center"><a href="image-translation.webp"><img src="image-translation.webp" alt="图片翻译 · In-image translation"></a><br>图片翻译 · In-image translation</td>
</tr>
</table>

主标题「日落声场」本地化为「夕日の音楽会」，保留 SUNSET SESSIONS。检查文字和唱片位置。

The headline changes from 日落声场 to 夕日の音楽会. The subtitle remains SUNSET SESSIONS.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py image-translation --mode prompt --brief "保留原海报 3:4 版式，仅把橙色标题「日落声场」替换为日文「夕日の音楽会」。小字「SUNSET SESSIONS」保持原样，不加别的字。保持唱片与太阳的相对位置和粗纹纸色。" --ref examples/poster-design.webp --ratio 3:4
```

</details>

[工作流 / Skill](../image-processing/image-translation/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="scene-replacement"></a>

## 场景置换 · Object relocation

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="scene-replacement.webp"><img src="scene-replacement.webp" alt="场景置换 · Object relocation"></a><br>场景置换 · Object relocation</td>
</tr>
</table>

把桌面场景移到湖边。看机身底部与桌面的接触阴影，以及挂绳内外的背景。

Move the speaker to a lakeside table. Check the contact shadow and the view through the loop.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py scene-replacement --mode prompt --brief "4:3 户外露营照片。保留整台音箱和挂绳，换掉书、本子、绿植和室内桌面。让音箱放在山间露营地一张木条折叠桌上，黄昏湖面与松林倒影虚化，向左上方的暖光照亮音箱，桌上只有音箱。" --ref examples/source.png
```

</details>

[工作流 / Skill](../image-processing/scene-replacement/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="garment-volume"></a>

## 立体展示图 · Ghost mannequin

<table>
<tr>
<td width="50%" align="center"><a href="flat-lay.webp"><img src="flat-lay.webp" alt="平铺图 · Garment"></a><br>平铺图 · Garment</td>
<td width="50%" align="center"><a href="garment-volume.webp"><img src="garment-volume.webp" alt="立体展示图 · Ghost mannequin"></a><br>立体展示图 · Ghost mannequin</td>
</tr>
</table>

平铺图变成立体展示图。肩部与袖管撑起，保留两个前袋，衣服内部结构仅作示意。

Give a flat garment volume at the shoulders and sleeves. The interior is illustrative.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py garment-volume --mode prompt --brief "3:4 立体服装正面照，红色夹克像穿在无形人台上，肩部撑起，胸腔饱满，袖子有自然弧度，内领可见。保持棕色翻领、拉链、两只贴袋和衣长。浅灰无缝背景，不要人、支架和衣架。" --ref examples/flat-lay.webp
```

</details>

[工作流 / Skill](../image-processing/garment-volume/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="flat-lay"></a>

## 提取平铺图 · Garment flat lay

<table>
<tr>
<td width="50%" align="center"><a href="look.webp"><img src="look.webp" alt="穿搭 · Outfit"></a><br>穿搭 · Outfit</td>
<td width="50%" align="center"><a href="flat-lay.webp"><img src="flat-lay.webp" alt="提取平铺图 · Garment flat lay"></a><br>提取平铺图 · Garment flat lay</td>
</tr>
</table>

模特身上的红夹克单独平铺。翻领、拉链和双贴袋沿用原版，原图没露出的内领由模型推断。

Isolate the jacket from the model. Check the collar, zipper and patch pockets. The inner neck facing is inferred.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py flat-lay --mode prompt --brief "3:4 正面俯拍。只提取短发女模特身上的红色工装外套，整齐平铺在暖白底上，袖子自然向外。拉链拉至领口，保留棕色灯芯绒翻领、银色拉链和两个下贴袋。去掉人物、裤装、衣架和文字。" --ref examples/look.webp
```

</details>

[工作流 / Skill](../image-processing/flat-lay/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="fabric-swap"></a>

## 换面料 · Fabric substitution

<table>
<tr>
<td width="33%" align="center"><a href="flat-lay.webp"><img src="flat-lay.webp" alt="平铺图 · Garment"></a><br>平铺图 · Garment</td>
<td width="33%" align="center"><a href="tote.webp"><img src="tote.webp" alt="布样 · Swatch"></a><br>布样 · Swatch</td>
<td width="33%" align="center"><a href="fabric-swap.webp"><img src="fabric-swap.webp" alt="换面料 · Fabric substitution"></a><br>换面料 · Fabric substitution</td>
</tr>
</table>

只借用包身的蓝白格纹。看折痕处方格如何转向，以及领子和拉链是否保留。

Use the tote as a gingham swatch. Follow the checks through each fold and compare the collar and zipper.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py fabric-swap --mode prompt --brief "3:4 保持第一张外套的平铺版型，将红色衣身、双贴袋和两袖换成第二张包身的蓝白格棉布，约 20 小格横跨胸宽。不要移入手提包、手柄或提带。保留原棕色领子和银拉链。" --ref examples/flat-lay.webp --ref examples/tote.webp
```

</details>

[工作流 / Skill](../image-processing/fabric-swap/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="detail-macro"></a>

## 细节放大 · Detail enlargement

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="detail-macro.webp"><img src="detail-macro.webp" alt="细节放大 · Detail enlargement"></a><br>细节放大 · Detail enlargement</td>
</tr>
</table>

聚焦旋钮刻度、拉丝和边缘滚花。微距纹理为生成式重绘，不适合作为加工精度的证明。

Frame the dial and its knurled rim. The reconstructed texture cannot establish manufacturing tolerances.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py detail-macro --mode prompt --brief "1:1 方形超近景。聚焦音箱银色调节旋钮的同心拉丝、黑刻度和侧边滚花，让旋钮几乎铺满画面。橙色塑料外壳作为底色，保持黑色刻度朝上。无字，无新增按键。" --ref examples/source.png
```

</details>

[工作流 / Skill](../image-processing/detail-macro/SKILL.md) · [返回总览 / Gallery](README.md)
