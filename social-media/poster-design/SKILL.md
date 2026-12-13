---
name: poster-design
description: "海报设计。Poster art direction. Use for 活动海报, 宣传海报, 促销海报, poster."
license: MIT
---

# 海报设计 · Poster art direction

整理标题、时间、地点和动作，缺信息就留空。根据投放介质选择竖幅或横幅，先决定阅读顺序。

以描述开始。用户给图时，先明确要沿用的部分。

## Scene

- Input: create
- Frame: 3:4
- Match: 海报设计 | Poster art direction | 活动海报 | 宣传海报 | 促销海报 | poster | 海报 | 招贴 | poster art
- Preserve: Keep all approved event information unchanged. Reserve clear space around dates, logos and any later ticketing overlay.
- Direction: Use an asymmetric grid with one bold silhouette, a smaller aligned information block and a restrained accent for the action. Repeat one motif at two scales. Keep the background quiet behind type.

## 冲突处理

宣传信息多时分配字号和边距，不加更多装饰。二维码、细则和印刷出血在排版阶段处理。

## 交付检查

远看能辨认主活动，近看能找到日期和地点。逐字核对数字，二维码用原文件实贴。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，可选参考图。

```bash
python scripts/visual.py poster-design --mode prompt --brief "做一张夜间陶艺市集海报，用陶罐侧影和靛蓝纸纹。"
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
