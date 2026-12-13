---
name: accessory-styling
description: "配饰上身。Accessory placement. Use for 佩戴效果, 配饰佩戴, 戴上首饰, 配饰上身, accessory styling."
license: MIT
---

# 配饰上身 · Accessory placement

第一张给出佩戴部位，第二张提供配饰。确认左右侧、数量、固定点和真实尺寸参照。

两张参考按下述顺序传入。若只有一张图，先说明另一项用什么文字替代。

## Scene

- Input: pair
- Frame: 3:4
- Match: 配饰上身 | Accessory placement | 佩戴效果 | 配饰佩戴 | 戴上首饰 | accessory styling | 戴上 | 戴在 | 配饰试戴 | 首饰上身 | bracelet & wrist | wear the necklace
- Preserve: Preserve the wearer, accessory design, clasp type, stone count, handedness and finish. Keep the user's stated scale.
- Direction: Seat the accessory at the correct anatomical anchor. Follow the curve of the wrist, ear or neckline. Add a thin contact shadow and match local reflections. Let foreground hair or fabric occlude the proper edge.

## 冲突处理

缺比例尺时只给近似效果，不能承诺实际毫米大小。单件不自动复制成一对。

## 交付检查

检查链条连续性、扣件朝向和遮挡关系。配饰悬空时调整接触线，不把整件放大。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py accessory-styling --mode prompt --brief "把第二张银色腕表戴在第一张人物的左腕，保留表盘刻度。" --ref first.png --ref second.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
