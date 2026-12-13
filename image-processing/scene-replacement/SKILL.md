---
name: scene-replacement
description: "场景置换。Object relocation. Use for 更换场景, 换场景, 替换环境, 场景置换, change scene, replace scene."
license: MIT
---

# 场景置换 · Object relocation

明确哪些物体随主体保留，哪些属于要替换的环境。找一个有尺度的参照物，确认相机俯角和接触面。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 4:3
- Match: 场景置换 | Object relocation | 更换场景 | 换场景 | 替换环境 | change scene | replace scene | 更换环境 | 换到 & 场景 | 挪到 & 场景 | relocate & object | move this product
- Preserve: Keep the chosen object, its orientation, proportions, openings, logos and all attached parts unchanged.
- Direction: Rebuild the surroundings at the source camera angle. Let surfaces meet the footprint naturally, match the reflected scene on glossy edges and fade detail with distance. Leave a plausible path for the object to be used.

## 冲突处理

主体与新空间的尺度冲突时改环境尺寸。若要求专门的电商布光，改用 hero-stage。

## 交付检查

检查主体倒影、接触阴影和消失点。窗景残影未清除时只修高反射区域。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py scene-replacement --mode prompt --brief "把桌面风扇换场景到浅色木窗台，保留电源线和底座。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
