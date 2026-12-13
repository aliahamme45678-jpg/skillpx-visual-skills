---
name: wechat-editorial
description: "公众号配图。WeChat editorial illustration. Use for 公众号, 微信文章, 微信封面, wechat."
license: MIT
---

# 公众号配图 · WeChat editorial illustration

确认是文章首图还是正文插画。用一个动作概括该段观点，系列内约定相同线宽、颜色和光向。

以描述开始。用户给图时，先明确要沿用的部分。

## Scene

- Input: create
- Frame: 16:9
- Match: 公众号配图 | WeChat editorial illustration | 公众号 | 微信文章 | 微信封面 | wechat | 推文配图 | 文章插图 | wechat header
- Preserve: Keep the editorial subject unmistakable even after a center crop. Retain approved brand colors and a consistent drawing technique.
- Direction: Build a wide illustration around a clear visual metaphor. Place the decisive gesture near the center, extend low-detail scenery towards both edges, and leave room for the article title outside the drawing.

## 冲突处理

正文默认 16:9。需要 2.35:1 首图时用 16:9 母版，核心元素留在中间约 75% 高度再裁，不拉伸源图。

## 交付检查

同时看横幅与分享缩略图。若隐喻需要解释才能看懂，换成文中具体场景。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，可选参考图。

```bash
python scripts/visual.py wechat-editorial --mode prompt --brief "给一篇讲团队协作的公众号文章画首图，几双手拼好一张地图。"
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
