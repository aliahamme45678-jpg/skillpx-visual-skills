---
name: fashion-location
description: "场景融合。Fashion location compositing. Use for 模特场景, 人景融合, 人像融入, 场景融合, fashion location."
license: MIT
---

# 场景融合 · Fashion location compositing

指定人物原片与目标地点，可补第二张环境。先找地平线、脚底接触面、主光方向和环境色。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 场景融合 | Fashion location compositing | 模特场景 | 人景融合 | 人像融入 | fashion location | 模特 & 融入 | 模特 & 置景 | 人物 & 融入 | place model in | composite fashion
- Preserve: Keep the same model, wardrobe, body proportions and stance. Preserve the original wardrobe color under a plausible white point.
- Direction: Place the figure into the requested location at the correct camera height. Align the foot plane, cast one coherent shadow, add restrained reflected color near the hem and match edge softness to the scene.

## 冲突处理

人物与背景光向相反时，优先选择匹配人物的背景角度，不镜像带字服装。只换单色底改用 portrait-background。

## 交付检查

检查鞋底接地、发丝边缘和视平线。若人物像贴纸，先修脚下阴影和环境反射。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py fashion-location --mode prompt --brief "将穿白色风衣的模特融入阴天街角场景，保持人物和风衣细节。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
