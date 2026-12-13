---
name: flat-lay
description: "提取平铺图。Garment flat lay. Use for 平铺提取, 提取平铺图, 衣服平铺, flat lay, extract garment."
license: MIT
---

# 提取平铺图 · Garment flat lay

指出要从穿搭图中提取的单件，记录外轮廓不能确认的部位。优先补充无遮挡参考。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 提取平铺图 | Garment flat lay | 平铺提取 | 衣服平铺 | flat lay | extract garment | 提取 & 平铺 | 单品提取 | 平铺 & 提取 | flat-lay
- Preserve: Keep the selected garment's visible cut, asymmetry, print placement, seam paths and hardware intact.
- Direction: Lay out only the selected garment on a neutral seamless plane, seen straight from above. Relax fabric tension, unfold sleeves naturally and keep a faint edge shadow. Exclude the wearer, hanger and unrelated layers.

## 冲突处理

若被外套或手臂遮挡，不能把猜测的袋口和后片当成商品事实。重建部分标为示意，关键缺口先索取参考。

## 交付检查

检查人物残留、重复袖口和镜像文字。与原图对齐图案锚点后再校正铺放角度。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py flat-lay --mode prompt --brief "从这身穿搭中提取内搭条纹衫的平铺图，不保留外套。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
