---
name: detail-macro
description: "细节放大。Detail enlargement. Use for 局部放大, 细节特写, 细节放大, macro crop, zoom in."
license: MIT
---

# 细节放大 · Detail enlargement

定位目标区域和最终展示尺寸。若原始像素足够，直接局部裁切。需要重新构图时先裁一张带周边结构的参考。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 细节放大 | Detail enlargement | 局部放大 | 细节特写 | macro crop | zoom in | 放大 & 细节 | 放大 & 局部 | 局部特写 | macro detail | enlarge detail
- Preserve: Match the visible stitch sequence, material pores, pattern scale and edge relationships. Preserve evidence limits of the source.
- Direction: Frame the selected detail tightly with one recognizable landmark near an edge. Keep the working plane in focus and show surface relief with gentle lateral light. Avoid decorative bokeh over the detail.

## 冲突处理

原图看不清的铭文、针数或材质不可凭空补全。需要取证或质检时只交原始裁切，另标生成稿。

## 交付检查

与原图局部并排检查纹路方向、针脚和边缘。若局部变成了新设计，退回裁切版。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py detail-macro --mode prompt --brief "放大袖口的包边细节，让一小段袖缝留在画面里。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
