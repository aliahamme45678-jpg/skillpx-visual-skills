---
name: avatar-design
description: "头像设计。Original avatar. Use for 设计头像, 虚拟头像, 原创头像, avatar design, profile avatar."
license: MIT
---

# 头像设计 · Original avatar

明确使用平台、角色个性和一个识别点。默认原创虚拟角色，传入参考时确认是配色、画风还是获授权的人物。

以描述开始。用户给图时，先明确要沿用的部分。

## Scene

- Input: create
- Frame: 1:1
- Match: 头像设计 | Original avatar | 设计头像 | 虚拟头像 | 原创头像 | avatar design | profile avatar | 头像 | 个人形象图 | create & avatar | design & avatar
- Preserve: Maintain the approved character traits, signature silhouette and palette. Protect the space needed by a circular crop.
- Direction: Frame a single expressive bust with generous edge clearance, a strong value contrast and a restrained background shape. Make the eyes and signature feature readable at icon size. Avoid badges, lettering and tiny ornaments.

## 冲突处理

角色设定与参考照片发生冲突时先分清参考用途。只给画风参考就不复制人物身份。

## 交付检查

在圆形和方形遮罩下分别缩到 48 px。若标志物被截断，缩小角色而非拉伸脸部。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，可选参考图。

```bash
python scripts/visual.py avatar-design --mode prompt --brief "设计一个戴青色护目镜的原创水獭头像，用在圆形社区头像里。"
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
