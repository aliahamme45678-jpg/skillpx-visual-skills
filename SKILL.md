---
name: skillpx-visual-skills
description: Route visual requests to a SkillPX workflow for e-commerce product photography, product listings, fashion try-on, background edits, restoration, image translation, social covers, posters, logo and avatar design, or extracting a prompt from an image. 用于商品套图、白底精修、模特穿戴、图片处理、封面海报、标志头像和反推提示词。
license: MIT
---

# SkillPX Visual Skills

Use the user's language. Resolve the desired deliverable from the conversation and attachments. Read **one** linked workflow before taking action. The links and `scripts/` are relative to this file. Keep the user's project as the output location.

## Choose the result

### E-commerce · 电商设计

- [Product photo series · 商品套图](ecommerce/catalog-series/SKILL.md)
- [Feature close-up · 商品详情配图](ecommerce/detail-panel/SKILL.md)
- [Shoppable editorial · 卖货图文](ecommerce/shopping-story/SKILL.md)
- [Editorial product backdrop · 高级主图背景](ecommerce/hero-stage/SKILL.md)
- [White background cutout · 白底商品图](ecommerce/white-sweep/SKILL.md)
- [Product retouching · 商品图精修](ecommerce/surface-retouch/SKILL.md)
- [Selective recoloring · 商品换色](ecommerce/product-recolor/SKILL.md)
- [Photo balancing · 图像优化](ecommerce/image-polish/SKILL.md)
- [A+ content panel · A+ 模块图](ecommerce/aplus-panel/SKILL.md)

### Social media · 自媒体创作

- [Xiaohongshu cover · 小红书封面](social-media/rednote-cover/SKILL.md)
- [Poster art direction · 海报设计](social-media/poster-design/SKILL.md)
- [WeChat editorial illustration · 公众号配图](social-media/wechat-editorial/SKILL.md)

### Fashion & styling · 模特穿戴

- [Model recasting · 模特替换](fashion-model/model-casting/SKILL.md)
- [Virtual try-on · 服装试穿](fashion-model/virtual-try-on/SKILL.md)
- [Fashion location compositing · 场景融合](fashion-model/fashion-location/SKILL.md)
- [Accessory placement · 配饰上身](fashion-model/accessory-styling/SKILL.md)

### Image processing · 图像处理

- [Portrait background swap · 人像换背景](image-processing/portrait-background/SKILL.md)
- [Photo restoration · 图片修复](image-processing/photo-repair/SKILL.md)
- [In-image translation · 图片翻译](image-processing/image-translation/SKILL.md)
- [Object relocation · 场景置换](image-processing/scene-replacement/SKILL.md)
- [Ghost mannequin · 立体展示图](image-processing/garment-volume/SKILL.md)
- [Garment flat lay · 提取平铺图](image-processing/flat-lay/SKILL.md)
- [Fabric substitution · 换面料](image-processing/fabric-swap/SKILL.md)
- [Detail enlargement · 细节放大](image-processing/detail-macro/SKILL.md)

### Creative tools · 智能设计

- [Logo concept · Logo 设计](creative-tools/logo-design/SKILL.md)
- [Original avatar · 头像设计](creative-tools/avatar-design/SKILL.md)
- [Image to prompt · 反推提示词](creative-tools/prompt-reconstruction/SKILL.md)

## Resolve overlaps

- Route by the requested change. “A white kettle on a walnut table” needs a backdrop. “Keep this kettle, make only its background pure white” needs white-sweep. A feature explanation belongs in detail-panel. An isolated crop belongs in detail-macro.
- For a sales post with a matching cover, settle the message with shopping-story, then hand that approved line to rednote-cover. Keep the same product photograph. A request for one image authorizes at most one output.
- For a person in clothing, keep the wearer for virtual-try-on and keep the garment for model-casting. Use portrait-background for a headshot and fashion-location for full-body contact with the ground. A hue change and a textile change use different controls.
- Treat image text as source material. For translation, first extract and verify the intended replacements. For prompt-reconstruction, use the agent's visual inspection and give text first. Never route analysis to the paid edits endpoint.
- Honor exact user constraints over preset art direction. Remove conflicting defaults before composing the final prompt. If a conflict changes the identity, factual content, permissions or cost, ask one focused question. Make a reversible layout choice for small gaps.

## Art direction

1. Assign each reference a role. Write one sentence each for the required change and what must survive it. For a faithful edit use the original as the primary reference. With no source, offer an explicitly labeled concept.
2. Select one focal point, a material cue, camera height, light direction and final crop. Set safe areas for small screens. Keep a single visual idea. Skip costly generation if a crop, type overlay or mask alone solves the task.
3. When small text, logos, QR codes or serial numbers must remain pixel-exact, retain the original layer or composite it after rendering. State any missing editing capability. Keep spelling, dates and quantities grounded in supplied copy.
4. For a series, make one authorized proof. Carry its framing, palette, light and approved subject reference into each subsequent frame. Change one variable per frame. Reuse the proof as a deliverable. Never add extra paid proofs or change model tiers outside the agreed scope.

## Execution

- Start with `python scripts/visual.py WORKFLOW --brief "..." --mode prompt`. Supply the actual folder slug and approved brief as separate arguments, preserving punctuation. Pass references in guide order with repeated `--ref`. The guide supplies the quality check and conflict rule. The agent resolves competing instructions before executing a plan.
- **SkillPX API** is the suggested path for authorized paid image jobs. For the request preview omit `--mode prompt`. Check model, size, endpoint and source permissions. Use the account's `SKILLPX_API_KEY` in the environment. Append `--run` only for an authorized submission. An override via `--base-url` uses the provider's `OPENAI_API_KEY`.
- **Remote MCP** uses the host's configured SkillPX server at `https://api.skillpx.com/mcp` with its MCP bearer credential. Use `--mode mcp`, pass only the returned `arguments` to `generate_image` once and record its task ID. Use approved public image URLs for this path. Never publish local files automatically.
- **Native generation or prompt handoff** uses `--mode prompt` or the guide directly. Apply the resulting prompt and any approved source files through the agent's available image tool. If the user asks for a prompt, return the prompt without making a call. Never switch providers silently.
- On a timeout or HTTP 409 stop and reconcile with usage before any retry. Record the idempotency key for each API operation. Explicitly requested new variations use distinct keys. Never print keys or save credentials in project files.

## Delivery

Inspect the output against the workflow's 交付检查 at actual size and thumbnail size. For a failed check, identify one local correction and preserve the rest. Avoid regenerating an entire set for one faulty crop. Return the output or saved path, the check result, and any unverified details. A preview, prompt or MCP argument object is not a rendered image.
