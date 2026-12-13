# 电商设计 · E-commerce

[← 全部 27 项 / Gallery](README.md) · [中文](../README.md) · [English](../README.en.md)

[商品套图](#catalog-series) · [商品详情配图](#detail-panel) · [卖货图文](#shopping-story) · [高级主图背景](#hero-stage) · [白底商品图](#white-sweep) · [商品图精修](#surface-retouch) · [商品换色](#product-recolor) · [图像优化](#image-polish) · [A+ 模块图](#aplus-panel)

素材和成图均由 Agent 原生工具生成。展开指令，在仓库根目录运行，脚本只做离线准备。把输出的 `prompt` 和按顺序列出的参考图一起交给 Agent。反推提示词只需看图分析。

All images here are AI-generated. Run a command from the repository root to prepare the brief offline. Pass the resulting `prompt` and references in order to your agent’s native image tool. For image-to-prompt tasks, follow the inspection instructions instead. The WebP files are compressed for display. Reruns may differ.

<a name="catalog-series"></a>

## 商品套图 · Product photo series

<table>
<tr>
<td width="33%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="33%" align="center"><a href="catalog-series.webp"><img src="catalog-series.webp" alt="操作 · In use"></a><br>操作 · In use</td>
<td width="33%" align="center"><a href="detail-macro.webp"><img src="detail-macro.webp" alt="特写 · Macro"></a><br>特写 · Macro</td>
</tr>
</table>

原图交代外形，第二张演示转动旋钮，第三张取自细节放大工作流。三张都沿用同一音箱。

The first shot establishes the product, the second shows the dial in use and the third uses the macro workflow.

使用下方命令生成第二张，第三张参见[细节放大 / Macro](image-processing.md#detail-macro)。跳过默认展台描述，沿用木桌。 / For shot two, omit the default plinth instruction to retain the desk.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py catalog-series --mode prompt --brief "系列第二张，1:1。沿用原图整台音箱、木桌、书、绿植与左上光，机位稍拉远。拍一只成年人的右手从右上伸过来，用指尖轻转银色旋钮，展示大小与操作。左侧完整网罩仍清晰。只出一幅，不做拼图，不排字。" --ref examples/source.png
```

</details>

[工作流 / Skill](../ecommerce/catalog-series/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="detail-panel"></a>

## 商品详情配图 · Feature close-up

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="detail-panel.webp"><img src="detail-panel.webp" alt="商品详情配图 · Feature close-up"></a><br>商品详情配图 · Feature close-up</td>
</tr>
</table>

把挂绳和连接点放进同一张图里。上方可以配一句「随手一提，带走音乐」。

Show the loop and its attachment in one close-up. Suggested caption — “Grab the loop and go.”

挂绳接口在原图中被遮挡，细节由模型补全。 / The hidden attachment is inferred.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py detail-panel --mode prompt --brief "做一张竖版 3:4 细节页配图。画面从音箱右上角侧看，近距离展示挂绳如何从外壳侧面伸出。整圈黑灰色编织绳和连接处要完整清晰，左缘露出部分橙色壳体和银色旋钮作为定位，背景为浅灰。不上字。" --ref examples/source.png
```

</details>

[工作流 / Skill](../ecommerce/detail-panel/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="shopping-story"></a>

## 卖货图文 · Shoppable editorial

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="shopping-story.webp"><img src="shopping-story.webp" alt="卖货图文 · Shoppable editorial"></a><br>卖货图文 · Shoppable editorial</td>
</tr>
</table>

配文「骑到河边，停下来听完一首歌。」用手和帆布包交代便携场景，真实尺寸以商品规格为准。

“A riverside break, just long enough for a song.” The hand and tote suggest portability. Check product dimensions separately.

河边场景优先，删除默认的窗边提示。 / Omit “near a window” for the outdoor setting.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py shopping-story --mode prompt --brief "3:4 生活方式照片。清晨骑行者在河边长椅旁停下，一只成年人的手把橙色小音箱放进敞口的本色帆布托特包，仍能看清网罩和银色旋钮，挂绳垂在外侧。斜阳、轻微胶片颗粒，远处单车虚化。画面无字。" --ref examples/source.png
```

</details>

[工作流 / Skill](../ecommerce/shopping-story/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="hero-stage"></a>

## 高级主图背景 · Editorial product backdrop

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="hero-stage.webp"><img src="hero-stage.webp" alt="高级主图背景 · Editorial product backdrop"></a><br>高级主图背景 · Editorial product backdrop</td>
</tr>
</table>

把木桌换成火山岩，沿用左上方的光。网罩孔纹略有变化，精确展示时应保留原始商品图层。

Move the speaker onto volcanic rock under a warm key light. Keep the original product layer for pixel-accurate grille detail.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py hero-stage --mode prompt --brief "方形 1:1 产品广告。只换布景，保留橙色音箱、银色圆孔网罩、旋钮刻度、黑色指示孔与右侧编织挂绳。沿用原机位，稍拉远让挂绳也留足边距。让音箱立在深色粗粝火山岩台面，远处是从深酒红过渡到焦糖橙的落日色背景，左上斜射光在背景形成一道宽而柔的光弧，右侧阴影扎实。不要文字、道具和其他产品。" --ref "examples/source.png"
```

</details>

[工作流 / Skill](../ecommerce/hero-stage/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="white-sweep"></a>

## 白底商品图 · White background cutout

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="white-sweep.webp"><img src="white-sweep.webp" alt="白底商品图 · White background cutout"></a><br>白底商品图 · White background cutout</td>
</tr>
</table>

看挂绳中间的背景和橙色边缘。四角有近白像素，平台要求纯白时需要蒙版校正。

Inspect the loop and orange edges. The corners include near-white pixels. Use a mask for listings that require pure white.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py white-sweep --mode prompt --brief "白底商品图，1:1，保留整台橙色音箱及右侧编织挂绳，银色网罩、旋钮刻度、黑色指示孔不变。四周留白，挂绳中间露出白底。去掉桌面、书本、植物和投影。" --ref "examples/source.png"
```

</details>

[工作流 / Skill](../ecommerce/white-sweep/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="surface-retouch"></a>

## 商品图精修 · Product retouching

<table>
<tr>
<td width="50%" align="center"><a href="camera.webp"><img src="camera.webp" alt="原图 · Camera"></a><br>原图 · Camera</td>
<td width="50%" align="center"><a href="surface-retouch.webp"><img src="surface-retouch.webp" alt="商品图精修 · Product retouching"></a><br>商品图精修 · Product retouching</td>
</tr>
</table>

清掉握柄白点和机身指纹，保留偏色与原有磨痕。下方的图像优化用同一张原图做校色。

Remove dust and the fingerprint while retaining the original lighting and wear. Compare the color correction below.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py surface-retouch --mode prompt --brief "方形局部精修。只清除左侧黑色握柄上的白色灰尘和机身右侧的指纹，保持拉丝纹理、原有磨痕、取景窗、镜筒和手柄纹路。沿用原照偏黄绿的光线、暗调及构图，勿校色。" --ref examples/camera.webp
```

</details>

[工作流 / Skill](../ecommerce/surface-retouch/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="product-recolor"></a>

## 商品换色 · Selective recoloring

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="product-recolor.webp"><img src="product-recolor.webp" alt="商品换色 · Selective recoloring"></a><br>商品换色 · Selective recoloring</td>
</tr>
</table>

只让外壳变成钴蓝。对照银色旋钮、黑绳和木桌是否串色。

Recolor only the housing. Look for blue spill on the dial, loop and desk.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py product-recolor --mode prompt --brief "方形 1:1，保持原图机位、构图和桌面环境。只将橙色音箱塑料外壳换为饱和的钴蓝色，保留磨砂颗粒和明暗。银色网罩、银色旋钮与黑色刻度、指示孔、挂绳和背景都不要染蓝。" --ref "examples/source.png"
```

</details>

[工作流 / Skill](../ecommerce/product-recolor/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="image-polish"></a>

## 图像优化 · Photo balancing

<table>
<tr>
<td width="50%" align="center"><a href="camera.webp"><img src="camera.webp" alt="原图 · Camera"></a><br>原图 · Camera</td>
<td width="50%" align="center"><a href="image-polish.webp"><img src="image-polish.webp" alt="图像优化 · Photo balancing"></a><br>图像优化 · Photo balancing</td>
</tr>
</table>

校正黄绿色偏色，提亮金属机身。特意保留指纹和灰尘，便于对照局部精修。

Neutralize the yellow-green cast and lift the midtones. The fingerprint and dust remain visible.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py image-polish --mode prompt --brief "1:1 原机位。修正荧光灯造成的整体黄绿色偏色，让相机机身回到中性银灰，适当提亮中间调，压住反光并保留黑色握柄层次。保持桌面、取景窗与镜筒，别把相机磨新。" --ref examples/camera.webp
```

</details>

[工作流 / Skill](../ecommerce/image-polish/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="aplus-panel"></a>

## A+ 模块图 · A+ content panel

<table>
<tr>
<td width="50%" align="center"><a href="source.png"><img src="source.png" alt="原图 · Speaker"></a><br>原图 · Speaker</td>
<td width="50%" align="center"><a href="aplus-panel.webp"><img src="aplus-panel.webp" alt="A+ 模块图 · A+ content panel"></a><br>A+ 模块图 · A+ content panel</td>
</tr>
</table>

给左侧留出排字区。建议文案「转动旋钮，听见今天。」上架前按店铺实际模块裁切预览。

Leave room for a headline on the left. Try “Turn the dial. Tune into today.” Preview the crop in the actual store module.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py aplus-panel --mode prompt --brief "16:9 横幅。右侧完整陈列橙色音箱，保留右端挂绳，突出金属旋钮。极简冰蓝色低矮台面与同色弧形背景，左侧约四成留空供后期排字。斜向窗光和干净的投影。整张图不印任何字。" --ref examples/source.png
```

</details>

[工作流 / Skill](../ecommerce/aplus-panel/SKILL.md) · [返回总览 / Gallery](README.md)
