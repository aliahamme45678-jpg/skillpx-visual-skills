---
name: product-recolor
description: "商品换色。Selective recoloring. Use for 替换颜色, 换色, 改成红色, 改颜色, recolor, colour change."
license: MIT
---

# 商品换色 · Selective recoloring

圈定要改色的部件、色样和禁改区域。多色 SKU 用同一原图逐色生成，每次只指定一个目标色。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 商品换色 | Selective recoloring | 替换颜色 | 换色 | 改颜色 | recolor | colour change | 改色 | 换个颜色 | 换成 & 保持原色 | 换成 & 保留原色 | 换成 & 主体 & 颜色 | change & color | recolour | 改成 & 颜色 | 变色 & 商品 | 改成 & 保持原色 | 改成 & 保留原色
- Preserve: Lock unselected parts, stitching, logos, skin, material texture, luminance gradients and camera framing.
- Direction: Map the target hue onto the selected surface only. Keep highlights close to the source light color and let shadow density follow the original folds. Preserve local thread contrast and avoid spill at mixed edges.

## 冲突处理

色值和光照冲突时用中间调对照色样。不要把整个物体涂成同一 RGB 值。打样色需另行校色。

## 交付检查

对比拉链、包边和背景的前后颜色。若串色，恢复原图的非目标区并收紧边缘。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py product-recolor --mode prompt --brief "把帆布包主体换成松针绿，提手、铜扣和缝线保持原色。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
