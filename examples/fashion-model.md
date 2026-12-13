# 模特穿戴 · Fashion & styling

[← 全部 27 项 / Gallery](README.md) · [中文](../README.md) · [English](../README.en.md)

[模特替换](#model-casting) · [服装试穿](#virtual-try-on) · [场景融合](#fashion-location) · [配饰上身](#accessory-styling)

素材和成图均由 Agent 原生工具生成。展开指令，在仓库根目录运行，脚本只做离线准备。把输出的 `prompt` 和按顺序列出的参考图一起交给 Agent。反推提示词只需看图分析。

All images here are AI-generated. Run a command from the repository root to prepare the brief offline. Pass the resulting `prompt` and references in order to your agent’s native image tool. For image-to-prompt tasks, follow the inspection instructions instead. The WebP files are compressed for display. Reruns may differ.

<a name="model-casting"></a>

## 模特替换 · Model recasting

<table>
<tr>
<td width="50%" align="center"><a href="look.webp"><img src="look.webp" alt="穿搭 · Outfit"></a><br>穿搭 · Outfit</td>
<td width="50%" align="center"><a href="model-casting.webp"><img src="model-casting.webp" alt="模特替换 · Model recasting"></a><br>模特替换 · Model recasting</td>
</tr>
</table>

换一位银发模特。对照手部、颈部与发际线，服装和站姿保持一致。

Recast the wearer while keeping the outfit and pose. Compare the hands, neckline and hairline.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py model-casting --mode prompt --brief "3:4 全身照，将人物换为一位原创的 50 岁欧洲成年女模特，银灰色短卷发，面部自然有细纹。保留红色双贴袋外套、深蓝牛仔裤、白鞋、同一站姿、背景与机位。" --ref examples/look.webp
```

</details>

[工作流 / Skill](../fashion-model/model-casting/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="virtual-try-on"></a>

## 服装试穿 · Virtual try-on

<table>
<tr>
<td width="33%" align="center"><a href="wearer.webp"><img src="wearer.webp" alt="人物 · Wearer"></a><br>人物 · Wearer</td>
<td width="33%" align="center"><a href="flat-lay.webp"><img src="flat-lay.webp" alt="平铺图 · Garment"></a><br>平铺图 · Garment</td>
<td width="33%" align="center"><a href="virtual-try-on.webp"><img src="virtual-try-on.webp" alt="服装试穿 · Virtual try-on"></a><br>服装试穿 · Virtual try-on</td>
</tr>
</table>

沿用人物和浅色裤装，试穿从另一张照片提取的夹克。肩线与衣摆用于预览搭配，无法凭图确定尺码。

Try the extracted jacket on a second model. Inspect the shoulders and hem. This styling preview cannot predict fit.

衣服来自[提取平铺图 / Flat lay](image-processing.md#flat-lay)。

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py virtual-try-on --mode prompt --brief "3:4 全身照。让第一张模特在米白 T 恤外穿上第二张红色工装夹克。银色拉链拉好，棕色领口、长袖与两个贴袋齐全，下摆在胯部。保留第一张的脸、姿势、浅色长裤、黑鞋与背景。" --ref examples/wearer.webp --ref examples/flat-lay.webp
```

</details>

[工作流 / Skill](../fashion-model/virtual-try-on/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="fashion-location"></a>

## 场景融合 · Fashion location compositing

<table>
<tr>
<td width="50%" align="center"><a href="look.webp"><img src="look.webp" alt="穿搭 · Outfit"></a><br>穿搭 · Outfit</td>
<td width="50%" align="center"><a href="fashion-location.webp"><img src="fashion-location.webp" alt="场景融合 · Fashion location compositing"></a><br>场景融合 · Fashion location compositing</td>
</tr>
</table>

把棚拍移到海边。看鞋底与地面的接触点，再看阴影方向。

Move a studio look to the coast. Follow the shadow from the soles across the pavement.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py fashion-location --mode prompt --brief "3:4 全身照。保留人物和整套衣服，换到晴天的海边混凝土步道，远处白色矮墙和清晰蓝海，地面有向右的日光投影。保留鞋底接地，画面无人群无字。" --ref examples/look.webp
```

</details>

[工作流 / Skill](../fashion-model/fashion-location/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="accessory-styling"></a>

## 配饰上身 · Accessory placement

<table>
<tr>
<td width="33%" align="center"><a href="wearer.webp"><img src="wearer.webp" alt="人物 · Wearer"></a><br>人物 · Wearer</td>
<td width="33%" align="center"><a href="tote.webp"><img src="tote.webp" alt="手提包 · Tote"></a><br>手提包 · Tote</td>
<td width="33%" align="center"><a href="accessory-styling.webp"><img src="accessory-styling.webp" alt="配饰上身 · Accessory placement"></a><br>配饰上身 · Accessory placement</td>
</tr>
</table>

让右手握住格纹包的提手。手指遮挡与提手受力决定佩戴效果，大小仅供搭配参考。

Put the tote in her right hand. Look at the finger overlap and handle tension. The scale is illustrative.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py accessory-styling --mode prompt --brief "3:4 全身照。让第一张的人物用右手（画面左侧）自然握住第二张的蓝白格帆布包两条提手。袋身在腿外侧，宽度约等于肩宽，保留深蓝手柄与格纹。不要改变米色穿搭、脸和浅蓝背景。" --ref examples/wearer.webp --ref examples/tote.webp
```

</details>

[工作流 / Skill](../fashion-model/accessory-styling/SKILL.md) · [返回总览 / Gallery](README.md)
