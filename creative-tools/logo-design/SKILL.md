---
name: logo-design
description: "Logo 设计。Logo concept. Use for 品牌标志, 设计logo, logo设计, 徽标, logomark, logo design."
license: MIT
---

# Logo 设计 · Logo concept

提取品牌名称、使用场景和一个独特意象。先做黑白正形，若需字标，另核对准确拼写和字形许可。

以描述开始。用户给图时，先明确要沿用的部分。

## Scene

- Input: create
- Frame: 1:1
- Match: Logo 设计 | Logo concept | 品牌标志 | 设计logo | logo设计 | 徽标 | logomark | logo design | 设计 & logo | 商标图形 | 品牌图标 | design & logo | create & logo
- Preserve: Keep the approved brand spelling and chosen symbol idea. Use original geometry with a legible positive and negative shape.
- Direction: Draw a compact flat mark on an untextured field. Construct it from one geometric rule with optically balanced gaps. Favor clean edges at small size. No merchandise mockup, bevel, cast shadow or extra lettering.

## 冲突处理

若同时要求复杂插画与小图标，先交可辨认的符号，再规划扩展插画。位图概念稿不当作商标授权或矢量文件。

## 交付检查

缩到 24 px 和单色反白检查负空间。糊成一团就减掉最小切口，再考虑配色。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，可选参考图。

```bash
python scripts/visual.py logo-design --mode prompt --brief "为独立书店设计 Logo，把折页与月牙合成一个黑白图形。"
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
