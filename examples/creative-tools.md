# 智能设计 · Creative tools

[← 全部 27 项 / Gallery](README.md) · [中文](../README.md) · [English](../README.en.md)

[Logo 设计](#logo-design) · [头像设计](#avatar-design) · [反推提示词](#prompt-reconstruction)

素材和成图均由 Agent 原生工具生成。展开指令，在仓库根目录运行，脚本只做离线准备。把输出的 `prompt` 和按顺序列出的参考图一起交给 Agent。反推提示词只需看图分析。

All images here are AI-generated. Run a command from the repository root to prepare the brief offline. Pass the resulting `prompt` and references in order to your agent’s native image tool. For image-to-prompt tasks, follow the inspection instructions instead. The WebP files are compressed for display. Reruns may differ.

<a name="logo-design"></a>

## Logo 设计 · Logo concept

<table>
<tr>
<td width="100%" align="center"><a href="logo-design.webp"><img src="logo-design.webp" alt="Logo 设计 · Logo concept" width="390"></a><br>Logo 设计 · Logo concept</td>
</tr>
</table>

让黑胶唱片、海浪和落日共用一个黑白轮廓。这是一张概念位图，正式使用前还需矢量化和查重。

Combine a record, a wave and a sunset in one silhouette. This raster concept still needs vector work and a similarity check.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py logo-design --mode prompt --brief "方形白底，原创独立音乐工作室的纯黑图形标志。用一个紧凑的黑胶唱片圆形，在下半部用一道宽阔的白色负形海浪切出落日轮廓，圆心留一个小白孔，黑白轮廓利落，四周留足边距。只交一款，无字无渐变无样机。"
```

</details>

[工作流 / Skill](../creative-tools/logo-design/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="avatar-design"></a>

## 头像设计 · Original avatar

<table>
<tr>
<td width="100%" align="center"><a href="avatar-design.webp"><img src="avatar-design.webp" alt="头像设计 · Original avatar" width="390"></a><br>头像设计 · Original avatar</td>
</tr>
</table>

把橙色耳机作为头像的识别点。交付前检查圆形裁切，耳罩不要被切掉。

Use orange headphones as the identifying feature. Check the earcups inside a circular crop.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py avatar-design --mode prompt --brief "正方形 1:1。原创电台头像，一只圆脸棕色水獭微笑着戴醒目的大橙色耳机，奶油色口鼻和两粒黑亮眼睛。正面头肩像，暖色手绘丝网版画风，深靛蓝背景，主体和耳机完全收在居中的圆形安全区内。禁止文字和边框。"
```

</details>

[工作流 / Skill](../creative-tools/avatar-design/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="prompt-reconstruction"></a>

## 反推提示词 · Image to prompt

<table>
<tr>
<td width="100%" align="center"><a href="poster-design.webp"><img src="poster-design.webp" alt="原海报 · Poster" width="390"></a><br>原海报 · Poster</td>
</tr>
</table>

观察上方海报，写出可复用的近似提示词。此项只分析图片，不发起生图。

Inspect the poster and return a usable approximation. This workflow produces text only.

**反推结果 / Reconstructed prompt**

> 在温白粗纹纸上做一张 3:4 竖版音乐海报。顶部左对齐两行朱橙粗体「日落声场」与「SUNSET SESSIONS」。左侧大橙色半圆落日与深靛蓝黑胶唱片相叠，右下方重复一组小图。用一条水平线连接两者，唱片刻纹在下方化为橙蓝相间的海面倒影。保留油墨斑点与纸面留白。不要其他文字、边框或实景样机。

> Design a 3:4 music poster on warm, grainy paper. Set 日落声场 and SUNSET SESSIONS in heavy orange type at the upper left. Overlap an orange sunset with an indigo record at left and repeat the pair at a smaller scale on the right. Draw a shared horizon and turn the grooves into orange and blue reflections. Leave flecks of paper visible through the ink. No extra text, frames or mockups.

图上能看出的是颜色、排版与颗粒感。无法由成图确定原始指令、字体名称、模型或随机种子。

The layout, colors and grain are visible. The exact prompt, typeface, model and seed cannot be recovered from the image alone.

<details>
<summary>分析指令 / Inspection command</summary>

```bash
python scripts/visual.py prompt-reconstruction --mode prompt --brief "观察这张海报，给出还原构图、版画质感、图形关系和原文字样的提示词，未知参数单列，不出图。" --ref examples/poster-design.webp
```

</details>

[工作流 / Skill](../creative-tools/prompt-reconstruction/SKILL.md) · [返回总览 / Gallery](README.md)
