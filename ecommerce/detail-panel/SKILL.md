---
name: detail-panel
description: "商品详情配图。Feature close-up. Use for 详情页, 卖点图, 功能特写, feature panel, product detail."
license: MIT
---

# 商品详情配图 · Feature close-up

选一个能在源图中定位的卖点。用产品局部截图或用户给出的结构说明确认特写位置。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 商品详情配图 | Feature close-up | 详情页 | 卖点图 | 功能特写 | feature panel | product detail | 详情配图 | 功能图 | 商品卖点 | feature graphic | detail infographic
- Preserve: Preserve the visible mechanism, its true orientation and the material junction around it. Keep measurements exactly as supplied.
- Direction: Frame the feature at the lower right intersection. Use low raking light to show a seam or hinge. Keep the upper third calm for one short caption. Use a soft falloff behind the feature and a crisp edge at the joint.

## 冲突处理

“展示内部结构”和“只有外观照片”冲突时，改用可见的外部动作。没有测试证据不画性能数字或剖面。

## 交付检查

遮住文案仍要看清卖点，放大核对接缝位置。看不清时缩小取景范围，保留轮廓参照。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py detail-panel --mode prompt --brief "为折叠灯做一张详情页配图，突出底座转轴，标题后加。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
