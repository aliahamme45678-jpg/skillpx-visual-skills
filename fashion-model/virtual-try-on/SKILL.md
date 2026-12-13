---
name: virtual-try-on
description: "服装试穿。Virtual try-on. Use for 换装, 试穿, 模特上身, virtual try-on, try on."
license: MIT
---

# 服装试穿 · Virtual try-on

第一张指定穿着者和姿势，第二张指定目标服装。记录领口、门襟、袖长、衣摆和图案尺度。

两张参考按下述顺序传入。若只有一张图，先说明另一项用什么文字替代。

## Scene

- Input: pair
- Frame: 3:4
- Match: 服装试穿 | Virtual try-on | 换装 | 试穿 | 模特上身 | try on | 试衣 | 穿上 | 把 & 穿在 | try-on | dress the wearer
- Preserve: Retain the authorized wearer's proportions, pose and visible identity. Use the garment reference for cut, closures, textile and trim.
- Direction: Dress the wearer in the referenced garment. Let shoulder seams sit at the correct joint, tension follow bent elbows and the hem respond to gravity. Keep hands in front of cloth where appropriate.

## 冲突处理

参考冲突时人物图决定身体，服饰图决定衣服。放不下的图案不能随意缩放，试穿视觉稿不推断尺码。

## 交付检查

比对纽扣数量、衣摆长度和图案走向。检查腋下与手指附近的布料是否穿插。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py virtual-try-on --mode prompt --brief "用第一张人物照试穿第二张藏蓝衬衫，保留卷袖高度。" --ref first.png --ref second.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
