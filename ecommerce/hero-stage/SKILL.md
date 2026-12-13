---
name: hero-stage
description: "高级主图背景。Editorial product backdrop. Use for 主图裂变, 主图背景, 高端棚拍, hero background, hero stage."
license: MIT
---

# 高级主图背景 · Editorial product backdrop

挑一个产品已有的材质或色相做布景依据，先定镜头高度、台面和光源，再选一种陪衬材质。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 高级主图背景 | Editorial product backdrop | 主图裂变 | 主图背景 | 高端棚拍 | hero background | hero stage | 高级背景 | 棚拍背景 | 主视觉背景 | product backdrop | studio backdrop | hero shot
- Preserve: Hold the product geometry, brand marks, finish and color fixed. Preserve the existing camera axis and specular highlights.
- Direction: Build a seamless set with one tactile surface and a distant tonal sweep. Echo a single hue from the product at lower saturation. Match the light in the source, create a soft contact shadow, and use a dark flag to define the far contour.

## 冲突处理

“高级感”和纯白合规主图同时出现时，白底版走 white-sweep，氛围版单独交付。不要把额外道具画成赠品。

## 交付检查

检查悬浮、反光穿帮和地平线切过标志。先修接触点和光向，再考虑换材质。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py hero-stage --mode prompt --brief "把黑色香水瓶放在浅灰石灰岩台面上，做克制的主图背景。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
