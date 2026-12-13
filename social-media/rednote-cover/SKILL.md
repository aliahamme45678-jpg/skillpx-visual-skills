---
name: rednote-cover
description: "小红书封面。Xiaohongshu cover. Use for 小红书, rednote, xiaohongshu."
license: MIT
---

# 小红书封面 · Xiaohongshu cover

从主题提取一个具体问题或结果。先拟一句短标题，若用户有原文就原样使用，确定两行断句和一个强调词。

以描述开始。用户给图时，先明确要沿用的部分。

## Scene

- Input: create
- Frame: 3:4
- Match: 小红书封面 | Xiaohongshu cover | 小红书 | rednote | xiaohongshu | 笔记封面 | 小红书封面图 | red note cover
- Preserve: Preserve the approved headline, subject identity and the uncluttered margins needed for a small feed thumbnail.
- Direction: Compose a vertical cover with a single visual hook below the headline. Use one strong light-dark contrast and a single accent sampled from the subject. Leave clear breathing room around the top and bottom controls.

## 冲突处理

标题过长时保留完整文案另行排字。不要为压缩版面改写数字或用虚构效果吸引点击。

## 交付检查

缩成手机双列卡片看一眼，检查是否读得到主题。若字形出错，只改排字层。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，可选参考图。

```bash
python scripts/visual.py rednote-cover --mode prompt --brief "做一张小红书封面，主题是窗边咖啡角，标题留白。"
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
