---
name: aplus-panel
description: "A+ 模块图。A+ content panel. Use for a+模块, a+ 模块, 亚马逊a+, aplus, amazon a+."
license: MIT
---

# A+ 模块图 · A+ content panel

取得店铺模块实际裁切尺寸、文字区和移动端安全区。选一个功能证据放在主图内，文案另交付。

真实编辑需要原图。没有原图时，仅在用户明确要概念稿的情况下用文字生成。

## Scene

- Input: edit
- Frame: 16:9
- Match: A+ 模块图 | A+ content panel | a+模块 | a+ 模块 | 亚马逊a+ | aplus | amazon a+ | a+ & 设计 | a+ & 页面 | a+ & 版式 | a+ content
- Preserve: Preserve real product features, part count, configuration and relative dimensions. Keep the approved copy area unobstructed.
- Direction: Compose a wide merchandising panel with the product in the right middle third, a clean left copy field and a quiet center seam. Keep the product and its key feature inside the mobile crop. Use one directional lighting setup.

## 冲突处理

平台尺寸与模型可用比例不同时先出宽幅母版再裁切。没有依据不生成认证章、对比排名或竞品标识。

## 交付检查

按目标宽度和手机裁切框各预览一次。主体被切就调整边距，文字只在最终版式中排入。

## 使用

从仓库根目录预览。把示例描述换成用户已确认的需求，将示例文件名替换为实际素材。

```bash
python scripts/visual.py aplus-panel --mode prompt --brief "为收纳架做 A+ 模块图，留左侧标题区，右边展示可调隔板。" --ref source.png
```

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
