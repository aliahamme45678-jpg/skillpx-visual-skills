---
name: garment-volume
description: "立体展示图。Ghost mannequin. Use for 隐形人台, 立体服装, 平铺转立体, ghost mannequin, 3d garment."
license: MIT
---

# 立体展示图 · Ghost mannequin

从平铺原图定位肩、胸、腰和下摆，确认是正面还是背面。内领没有依据时保持自然遮挡。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 立体展示图 | Ghost mannequin | 隐形人台 | 立体服装 | 平铺转立体 | 3d garment | 衣服立体 | 平铺 & 立体 | ghost form
- Preserve: Keep construction lines, pattern spacing, fasteners, pocket positions and hem proportions from the flat garment.
- Direction: Show the garment on an invisible form. Shape the shoulders with soft volume, let the sleeves hang naturally, and use broad side light to reveal thickness. Present one centered view without a visible mannequin.

## 冲突处理

只输出服装展示效果，不承诺可旋转 3D 模型。别为强调立体感添加不存在的内衬或口袋。

## 交付检查

将肩宽和衣长相对比例对回平铺图，检查领口前后层次和袖管是否塌陷。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py garment-volume --mode prompt --brief "把平铺针织衫变成立体展示图，保持落肩和袖口罗纹。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
