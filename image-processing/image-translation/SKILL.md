---
name: image-translation
description: "图片翻译。In-image translation. Use for 翻译图片, 图中文字, 包装翻译, 图片本地化, translate image, localize packaging."
license: MIT
---

# 图片翻译 · In-image translation

逐区提取可读原文，标记读不准的字。按目标语种给出原文与译文对照，再把确认后的替换表交给图像步骤。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 图片翻译 | In-image translation | 翻译图片 | 图中文字 | 包装翻译 | 图片本地化 | translate image | localize packaging | 翻译成 | 图片 & 译成 | 翻译 & 包装 | 图片 & 翻译 | translate the label | translate text
- Preserve: Lock artwork, branding, icons, quantities, units and reading order. Only approved text regions may change.
- Direction: Fit each supplied translation to its original baseline, curvature and perspective. Respect diacritics and writing direction. Match paper grain under erased lettering. Keep leading consistent within a block.

## 冲突处理

译文过长先换行或调整字距，不能截掉条件。密集说明和条码保留可编辑文本层。不同语言分别从原图出图。

## 交付检查

逐区 OCR 后与译文表复核，尤其小数点和单位。文字不准确时改用留白底图加人工排字。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py image-translation --mode prompt --brief "将图片中的包装标题翻译成法语，净含量和商标保持不变。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
