---
name: model-casting
description: "模特替换。Model recasting. Use for 换模特, 替换模特, 模特换人, recast, replace the model."
license: MIT
---

# 模特替换 · Model recasting

核对人物素材使用许可。指定源图负责服装和姿势，选择授权人物参考或描述一个原创成年模特。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 模特替换 | Model recasting | 换模特 | 替换模特 | 模特换人 | recast | replace the model | 换人不换衣 | 换个模特 | replace model | change model
- Preserve: Keep the hero garment, pose, crop, fabric tension, folds, print repeat and studio perspective recognizable.
- Direction: Recast the wearer as described. Match the face, neck and hands to the same lighting and skin tone. Keep the original collar contact and the shadow cast by hair across the shoulders.

## 冲突处理

只换模特时不连带改衣服。若新姿态会改变被遮住的服装结构，先保留原姿态，另列可选姿态稿。

## 交付检查

对照领口、耳际、发丝与手部衔接。发现错位先修遮挡顺序，保留通过的服装层。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py model-casting --mode prompt --brief "替换模特为原创成年短发模特，保留格纹大衣和交叉手势。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
