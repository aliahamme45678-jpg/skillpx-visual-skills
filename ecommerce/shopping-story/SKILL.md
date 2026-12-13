---
name: shopping-story
description: "卖货图文。Shoppable editorial. Use for 带货图文, 种草图, 卖货笔记, shopping post, shoppable."
license: MIT
---

# 卖货图文 · Shoppable editorial

确认受众、使用动作和一个已知好处。交付一张生活化配图，另写一条能与画面对照的短文案。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 3:4
- Match: 卖货图文 | Shoppable editorial | 带货图文 | 种草图 | 卖货笔记 | shopping post | shoppable | 图文带货 | 种草笔记 | 卖点文案 | 带货 & 配图 | product & caption | shoppable post
- Preserve: Respect the exact product scale, packaging text, included accessories and the way a person can actually hold it.
- Direction: Catch one believable moment of use near a window. Let a hand or familiar object establish scale, with a single secondary prop. Keep the label readable and the gesture unforced. Separate the short caption from the photo.

## 冲突处理

客户想要“真实买家评价”但没有原文时，只写场景和可见特征。不要虚构销量、疗效和第一人称体验。

## 交付检查

缩成信息流小图，确认手势不遮主体且文字与实物相符。弱化多余道具，不改商品比例。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py shopping-story --mode prompt --brief "为通勤饭盒做带货图文，展示在办公桌上打开搭扣的瞬间。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
