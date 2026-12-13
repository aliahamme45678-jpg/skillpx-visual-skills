---
name: surface-retouch
description: "商品图精修。Product retouching. Use for 商品精修, 产品精修, 修掉灰尘, product retouch, dust removal."
license: MIT
---

# 商品图精修 · Product retouching

把可清理的灰尘、临时指纹与真实磨损分别标出。以同材质邻域作为局部修补依据。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 商品图精修 | Product retouching | 商品精修 | 产品精修 | 修掉灰尘 | product retouch | dust removal | 精修 | 去指纹 | 去灰尘 | 去污点 | retouch & product | remove fingerprints
- Preserve: Retain contours, machining lines, serial marks, true wear, joint widths and the natural roughness of each material.
- Direction: Remove only the specified transient blemishes. Rebuild each reflection from the adjacent surface gradient. Keep brushed metal directional, rubber matte and glass highlights narrow. Use the original framing and background.

## 冲突处理

如果划痕属于二手商品真实状况，保留并提醒用户。换场景和修瑕分开做，别用柔焦掩盖瑕疵。

## 交付检查

用原图叠印检查标签与螺丝位置。纹理被抹平时缩小修补范围，从原片重新取样。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py surface-retouch --mode prompt --brief "精修咖啡机商品图，去掉钢面指纹，保留拉丝和刻度。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
