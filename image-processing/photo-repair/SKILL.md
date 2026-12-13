---
name: photo-repair
description: "图片修复。Photo restoration. Use for 老照片, 修复照片, 去划痕, 照片修复, photo restoration, restore photo."
license: MIT
---

# 图片修复 · Photo restoration

先列出可定位的折痕、污渍和破损，区分历史颗粒与数字噪点。以无损副本为输入。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 图片修复 | Photo restoration | 老照片 | 修复照片 | 去划痕 | 照片修复 | restore photo | 修复 & 照片 | 破损修复 | 修图还原 | restore this photo | repair a photo
- Preserve: Keep identities, expressions, frame edges, period details and the original monochrome or color treatment.
- Direction: Repair only damaged regions. Continue nearby contours across scratches and rebuild grain from the adjacent undamaged area. Keep natural softness in distant faces. Do not extrapolate writing from fragments.

## 冲突处理

人脸或关键文字大面积缺失时标注无法确认的部分。未经要求不补色，不用虚构内容冒充原始记录。

## 交付检查

放大检查五官间距和重复纹理，保留前后对照。补丁过干净时匹配原片颗粒。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py photo-repair --mode prompt --brief "修复老照片左侧折痕，保留黑白色调与纸张边缘。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
