# 自媒体创作 · Social media

[← 全部 27 项 / Gallery](README.md) · [中文](../README.md) · [English](../README.en.md)

[小红书封面](#rednote-cover) · [海报设计](#poster-design) · [公众号配图](#wechat-editorial)

素材和成图均由 Agent 原生工具生成。展开指令，在仓库根目录运行，脚本只做离线准备。把输出的 `prompt` 和按顺序列出的参考图一起交给 Agent。反推提示词只需看图分析。

All images here are AI-generated. Run a command from the repository root to prepare the brief offline. Pass the resulting `prompt` and references in order to your agent’s native image tool. For image-to-prompt tasks, follow the inspection instructions instead. The WebP files are compressed for display. Reruns may differ.

<a name="rednote-cover"></a>

## 小红书封面 · Xiaohongshu cover

<table>
<tr>
<td width="100%" align="center"><a href="rednote-cover.webp"><img src="rednote-cover.webp" alt="小红书封面 · Xiaohongshu cover" width="390"></a><br>小红书封面 · Xiaohongshu cover</td>
</tr>
</table>

一张竖版封面只讲窗光。缩到手机信息流宽度时，先看标题是否一眼能读完。

Use one subject to teach window lighting. Check the two-line headline at feed size.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py rednote-cover --mode prompt --brief "小红书竖版封面 3:4，主题是用窗光拍好静物。只印标题两行，第一行「一扇窗」，第二行「拍出好光」。深蓝粗体，第二行下方一条手画橙色粗线。左上留给标题，右下是奶油色桌上放着一只琥珀色玻璃杯，一束硬窗光投下通透的蜂蜜色光斑。真实的杂志静物摄影，背景简洁。"
```

</details>

[工作流 / Skill](../social-media/rednote-cover/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="poster-design"></a>

## 海报设计 · Poster art direction

<table>
<tr>
<td width="100%" align="center"><a href="poster-design.webp"><img src="poster-design.webp" alt="海报设计 · Poster art direction" width="390"></a><br>海报设计 · Poster art direction</td>
</tr>
</table>

把落日和唱片放在同一条地平线上，让刻纹延伸成海面波纹。两行标题与画面一同生成。

A record meets the sunset at the horizon. The grooves become ripples on the sea. Both lines of type were generated in the image.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py poster-design --mode prompt --brief "竖版 3:4 音乐节概念海报。只印两行字，主标题「日落声场」，小字「SUNSET SESSIONS」。在温白粗纹纸上，用朱橙色落日和深靛蓝黑胶唱片共用一条地平线，密集的唱片刻纹过渡成水面波纹。大胆的现代中文黑体，像独立唱片厂牌的限色丝网印刷品。不要其他文字、标志、边框或实景样机。"
```

</details>

[工作流 / Skill](../social-media/poster-design/SKILL.md) · [返回总览 / Gallery](README.md)

<a name="wechat-editorial"></a>

## 公众号配图 · WeChat editorial illustration

<table>
<tr>
<td width="100%" align="center"><a href="wechat-editorial.webp"><img src="wechat-editorial.webp" alt="公众号配图 · WeChat editorial illustration" width="780"></a><br>公众号配图 · WeChat editorial illustration</td>
</tr>
</table>

把「周末放下手机」变成一个具体动作。中间保留手和手机，文章标题另排。

Make switching off tangible. Keep the phone and hand near the center for a sharing crop. Add the article title separately.

成图中手机斜向抽屉，屏幕仍可见。 / The phone is angled into the drawer with its screen still visible.

<details>
<summary>生成指令 / Prepare the prompt</summary>

```bash
python scripts/visual.py wechat-editorial --mode prompt --brief "16:9 横向无字公众号文章首图，主题是周末放下手机。画面中央一只穿橘色毛衫的手把深蓝手机屏幕朝下放进半开的木抽屉，窗外是大片海蓝与飞鸟，窗台放一杯冒着热气的咖啡。现代平面杂志插画，大面积留白和柔和版画颗粒。"
```

</details>

[工作流 / Skill](../social-media/wechat-editorial/SKILL.md) · [返回总览 / Gallery](README.md)
