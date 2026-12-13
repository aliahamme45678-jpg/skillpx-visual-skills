---
name: white-sweep
description: "白底商品图。White background cutout. Use for 白底, 抠白, 纯白背景, white background, white sweep."
license: MIT
---

# 白底商品图 · White background cutout

确认平台是否允许接触阴影，找出透明、金属与白色边缘。严格纯白要求优先采用抠图合成。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 白底商品图 | White background cutout | 白底 | 抠白 | 纯白背景 | white background | white sweep | 白色背景 | 白背景 | 抠成白色 | pure white | white backdrop | 背景 & 纯白 | 背景 & 改成白色
- Preserve: Keep every contour, hole, translucent edge, cable, printed character and product color intact. Remove only the surrounding set.
- Direction: Place the entire item inside a generous square crop. Aim for a seamless RGB 255 255 255 field. Separate white edges with tonal detail inside the silhouette. No horizon, vignette, decorative props or cast shadow unless specifically requested.

## 冲突处理

纯白和长阴影不能同时覆盖同一区域。严格白底先去阴影，透明材质保留内部高光。要求像素不变时只替换蒙版外部。

## 交付检查

在深浅两种底上检查毛边，再采样四角和孔洞。达不到纯白就校正背景层，不重复生成整个商品。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py white-sweep --mode prompt --brief "把这张耳机照片做成白底商品图，保留耳罩网孔和连接线。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
