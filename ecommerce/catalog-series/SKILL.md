---
name: catalog-series
description: "商品套图。Product photo series. Use for 套图, 系列主图, 商品组图, listing set, product series."
license: MIT
---

# 商品套图 · Product photo series

先列出每个交付位要回答的问题。选一张商品正面作外形基准，确认主图后再做用途和局部，每次只交付一个机位。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 1:1
- Match: 商品套图 | Product photo series | 套图 | 系列主图 | 商品组图 | listing set | product series | 一套 & 上架图 | 多张 & 主图 | 一组 & 商品图 | 组套图 | 成套图片 | matching shots | product shots & series | product listing set
- Preserve: Keep the same SKU, part count, label placement, lens height, light direction and neutral white point across the set.
- Direction: Photograph one frame from the approved shot list. Start with the whole object on a matte plinth, a large soft key high left and one narrow reflection on the far side. For the next view, change just the action or the crop. No contact sheet.

## 冲突处理

一条需求里同时出现主图、使用图和细节图时，先拆成独立任务。没有背面证据就选可见侧，不补画接口。

## 交付检查

把各图缩成同宽并排，比较瓶肩、商标和阴影方向。只重做偏离样稿的那张。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py catalog-series --mode prompt --brief "给同一款磨砂保温杯做一套三张上架图，先做正面主图。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
