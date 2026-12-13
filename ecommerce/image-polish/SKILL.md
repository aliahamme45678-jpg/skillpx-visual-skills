---
name: image-polish
description: "图像优化。Photo balancing. Use for 整体优化, 画质优化, 优化图片, 提升清晰度, image enhancement, photo balance."
license: MIT
---

# 图像优化 · Photo balancing

判断最影响观感的是偏色、曝光、噪点还是缩放。优先选择最小调整，沿用原始画幅或声明裁切。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 图像优化 | Photo balancing | 整体优化 | 画质优化 | 优化图片 | 提升清晰度 | image enhancement | photo balance | 优化 & 照 | 整体 & 优化 | 改善曝光 | 提高清晰度 | 调色降噪 | enhance photo | balance exposure | sharpen photo
- Preserve: Keep the composition, identities, small typography and true texture frequency. Maintain the intended warmth of practical lights.
- Direction: Balance neutral surfaces, roll off clipped-looking highlights and lift only useful shadow detail. Apply restrained edge contrast on the subject while leaving smooth surfaces quiet. Avoid halos and invented microtexture.

## 冲突处理

只需压缩或改尺寸时用本地工具。破损缺块走 photo-repair，局部产品污点走 surface-retouch。

## 交付检查

同时看 100% 与缩略图。亮边或蜡感出现时降低锐化和降噪，别叠加第二轮增强。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py image-polish --mode prompt --brief "优化这张逆光静物照，纠正偏青的桌面并保留暖灯。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
