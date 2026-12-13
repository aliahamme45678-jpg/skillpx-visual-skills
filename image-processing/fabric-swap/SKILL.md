---
name: fabric-swap
description: "换面料。Fabric substitution. Use for 材质替换, 替换面料, 换面料, fabric swap, change fabric."
license: MIT
---

# 换面料 · Fabric substitution

第一张为服装版型，第二张为面料样本。确认经纬方向、纹样重复间距、目标光泽和允许的垂坠变化。

两张参考按下述顺序传入。若只有一张图，先说明另一项用什么文字替代。

## Scene

- Input: pair
- Frame: 3:4
- Match: 换面料 | Fabric substitution | 材质替换 | 替换面料 | fabric swap | change fabric | 换成 & 面料 | 换布料 | 替换布料 | 面料迁移 | replace fabric | swap fabric
- Preserve: Retain garment construction, seams, pose and non-fabric trims. Apply the swatch only to the requested panels.
- Direction: Follow each panel's grain direction. Compress the motif around folds, let seams interrupt the repeat, and vary highlight width with fiber finish. Adjust weight and drape within the approved silhouette.

## 冲突处理

若厚料无法自然保留薄纱褶皱，优先保版型并说明局限。只换颜色交给 product-recolor。

## 交付检查

对照布样检查纹样尺度、门襟接缝和扣件边缘。纹理漂浮时按裁片重新对齐，勿覆盖皮肤。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py fabric-swap --mode prompt --brief "把第一张半裙换成第二张亚麻面料，保留腰头和金属拉链。" --ref first.png --ref second.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
