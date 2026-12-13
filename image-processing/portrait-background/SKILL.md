---
name: portrait-background
description: "人像换背景。Portrait background swap. Use for 人像换底, 人像背景, 给人像换背景, portrait background."
license: MIT
---

# 人像换背景 · Portrait background swap

确认保留的头发、眼镜、薄纱和肩部边缘。优先沿用原图光线，选择与肤色有区分的背景明度。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 人像换背景 | Portrait background swap | 人像换底 | 人像背景 | 给人像换背景 | portrait background | 人物换背景 | 人像 & 换背景 | 人物 & 换底 | portrait backdrop | 人像 & 背景换成
- Preserve: Keep facial identity, expression, skin texture, hair volume, clothing and lens perspective unchanged.
- Direction: Replace the background behind the portrait. Maintain fine hair with natural edge transparency, neutralize old color spill and match the existing depth of field. Keep catchlights on the original side.

## 冲突处理

要求保留人物时不改五官。需要人物落地、全身空间透视和环境互动时改用 fashion-location。

## 交付检查

在 200% 视图检查眼镜内侧和耳边碎发。只消除旧背景残色，不把边缘磨成硬线。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py portrait-background --mode prompt --brief "把这张人像背景换成浅暖灰，留下眼镜反光与卷发。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
