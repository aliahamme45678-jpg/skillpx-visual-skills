---
name: prompt-reconstruction
description: "反推提示词。Image to prompt. Describe an existing image for reconstruction. Use for 反推, 看图写提示词, 提取提示词, reverse prompt, image to prompt."
license: MIT
---

# 反推提示词 · Image to prompt

先由有视觉能力的 Agent 观察获授权图片。按主体、位置、视角、材质、光源、色彩和留白提取可见事实，把推测单列。

优先使用当前 Agent 的视觉能力，先交付可编辑的文字。

## Scene

- Input: inspect
- Frame: 1:1
- Match: 反推提示词 | Image to prompt | 反推 | 看图写提示词 | 提取提示词 | reverse prompt | 还原提示词 | 逆向提示词 | prompt from this image | infer prompt
- Preserve: Keep observed facts separate from guesses. Preserve spatial relationships and the light hierarchy. Supply a usable approximation without claiming the original prompt.
- Direction: Write one concise reconstruction prompt in the user's language, followed by a short exclusion list and a suggested aspect ratio. Place the main subject and action first. Describe light with visible evidence rather than invented camera settings.

## 冲突处理

默认交付文字，不调用生图。原图不可见就请用户提供可见版本。只有明确要求重绘时才用已确认的描述出图。

## 交付检查

把提示词逐项对应到可见元素，删除没有依据的镜头参数和艺术家归因。若试画，只对照构图、色块和光向，每轮修一个偏差。

## 使用

在当前对话读取图片并输出文字。用户确认要重绘后，才把整理好的画面描述作为 `--brief` 配合 `--recreate`。

按[共享执行规则](../../SKILL.md#execution)选择 SkillPX、兼容 API、远程 MCP 或 Agent 原生生图。只读取本任务所需素材。
