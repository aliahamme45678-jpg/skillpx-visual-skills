# SkillPX Visual Skills

**5 categories · 27 visual workflows · MIT**　[中文](README.md)　[API docs](https://api.skillpx.com/)　[Web studio](https://skillpx.com/image)　[Skill router](SKILL.md)

Give Cursor, Claude Code, Codex or Antigravity a short brief and, for an edit, the original image. Each workflow defines what to preserve, how to frame the shot and what to check before delivery.

| Category | Count | Workflows |
| --- | ---: | --- |
| E-commerce | 9 | [Product photo series](ecommerce/catalog-series/SKILL.md) · [Feature close-up](ecommerce/detail-panel/SKILL.md) · [Shoppable editorial](ecommerce/shopping-story/SKILL.md) · [Editorial product backdrop](ecommerce/hero-stage/SKILL.md) · [White background cutout](ecommerce/white-sweep/SKILL.md) · [Product retouching](ecommerce/surface-retouch/SKILL.md) · [Selective recoloring](ecommerce/product-recolor/SKILL.md) · [Photo balancing](ecommerce/image-polish/SKILL.md) · [A+ content panel](ecommerce/aplus-panel/SKILL.md) |
| Social media | 3 | [Xiaohongshu cover](social-media/rednote-cover/SKILL.md) · [Poster art direction](social-media/poster-design/SKILL.md) · [WeChat editorial illustration](social-media/wechat-editorial/SKILL.md) |
| Fashion & styling | 4 | [Model recasting](fashion-model/model-casting/SKILL.md) · [Virtual try-on](fashion-model/virtual-try-on/SKILL.md) · [Fashion location compositing](fashion-model/fashion-location/SKILL.md) · [Accessory placement](fashion-model/accessory-styling/SKILL.md) |
| Image processing | 8 | [Portrait background swap](image-processing/portrait-background/SKILL.md) · [Photo restoration](image-processing/photo-repair/SKILL.md) · [In-image translation](image-processing/image-translation/SKILL.md) · [Object relocation](image-processing/scene-replacement/SKILL.md) · [Ghost mannequin](image-processing/garment-volume/SKILL.md) · [Garment flat lay](image-processing/flat-lay/SKILL.md) · [Fabric substitution](image-processing/fabric-swap/SKILL.md) · [Detail enlargement](image-processing/detail-macro/SKILL.md) |
| Creative tools | 3 | [Logo concept](creative-tools/logo-design/SKILL.md) · [Original avatar](creative-tools/avatar-design/SKILL.md) · [Image to prompt](creative-tools/prompt-reconstruction/SKILL.md) |

## 30-second setup

Run one command from your project root. For Cursor, Codex or Antigravity, use the project skills directory.

```bash
git clone https://github.com/aliahamme45678-jpg/skillpx-visual-skills.git .agents/skills/skillpx-visual-skills
```

For Claude Code, use its project directory.

```bash
git clone https://github.com/aliahamme45678-jpg/skillpx-visual-skills.git .claude/skills/skillpx-visual-skills
```

Reopen the project or start a new session. Keep the folder intact so the router can read the selected workflow. If discovery is disabled, name `skillpx-visual-skills` in your request or point the agent at [SKILL.md](SKILL.md). See the setup guides for [Cursor](https://cursor.com/docs/context/skills), [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://developers.openai.com/codex/skills/) and [Antigravity](https://antigravity.google/docs/skills).

> Put these silver headphones on a white background. Preserve the grille, lettering and cable. Show me the prompt first.

> Build a three-shot listing set for this shirt. Start with a front view for approval. Keep the lighting fixed and vary only the gesture or crop.

> Reconstruct a prompt from this photo. Separate observations from guesses. No image generation.

## Direct a series

For a product listing, use the first approved frame to establish the camera, lighting, package and color. Show the action in the second shot and a single detail in the third. If lettering drifts, correct that layer. Keep the original artwork for pixel-exact logos, barcodes and numbers. Review every output before publishing.

Prompt reconstruction relies on your agent's vision capability. It returns text first. Only render an approved reconstruction if requested. For in-image translation, review the replacement copy before sending the edit.

## Choose an execution path

From the cloned folder, run the shared script with Python 3.10 or newer. It uses only the standard library. Previews and prompt plans need no key.

### A · SkillPX API or remote MCP

Get a [developer key](https://skillpx.com/developer) and expose it to the process as `SKILLPX_API_KEY`. The default base URL is `https://api.skillpx.com/v1`. These commands only prepare previews.

```bash
python scripts/visual.py --list
python scripts/visual.py --brief "A Xiaohongshu cover for a weekend ceramics class"
python scripts/visual.py white-sweep --ref product.png --brief "Keep the printed label and replace only the backdrop"
python scripts/visual.py virtual-try-on --ref wearer.jpg --ref shirt.png --brief "Keep the first pose and use the second shirt"
python scripts/visual.py poster-design --model nano-banana-3 --tier 8K --ratio 1:1 --brief "Square botanical woodcut with room for a title"
```

Append `--run` to one reviewed command to submit one potentially billable request. Text requests use `POST /v1/images/generations`. References select `POST /v1/images/edits`. Use local PNG, JPEG or WebP files via multipart, or public HTTPS URLs via JSON. Keep each local file within 15 MiB and the entire upload within 64 MiB. Supply up to six authorized references in order.

| Example tier | One successful output | Ten |
| --- | ---: | ---: |
| Image 2.6 · 1K | ¥0.03 | ¥0.30 |
| Nano Banana 3 · 8K | ¥0.14 | ¥1.40 |

At publication, all 12 models in the [live catalog](https://api.skillpx.com/api/v1/developer/models) support both generation and reference editing. Check the catalog for current prices. Confirmed failures cost zero. The script sets a 180-second timeout, disables automatic retries and derives an `Idempotency-Key` from the request. After a timeout or HTTP 409, check [usage](https://skillpx.com/developer?view=usage) before resubmitting. Use a distinct `--idempotency-key` for a deliberately new variation. Save returned images promptly.

**Remote MCP** uses a separate [MCP key](https://skillpx.com/mcp) and the Streamable HTTP endpoint `https://api.skillpx.com/mcp`. Set `SKILLPX_MCP_KEY` in the environment your client inherits. This example is for Cursor. [Other clients](https://api.skillpx.com/en/mcp-image-server/)

```json
{
  "mcpServers": {
    "skillpx": {
      "url": "https://api.skillpx.com/mcp",
      "headers": {"Authorization": "Bearer ${env:SKILLPX_MCP_KEY}"}
    }
  }
}
```

```bash
python scripts/visual.py avatar-design --mode mcp --brief "Original mechanical bird avatar with room for a circular crop"
```

The script prepares a tool call. Pass its `arguments` to the connected client's `generate_image` tool. Use an authorized public HTTPS reference URL for MCP. The HTTP API can upload a private file directly.

### B · Native agent tools or another Images API

```bash
python scripts/visual.py logo-design --mode prompt --brief "One-color bookshop symbol combining a folded page and a crescent"
python scripts/visual.py poster-design --base-url https://provider.example/v1 --model your-model --size 1024x1024 --brief "Spring craft market"
```

`--mode prompt` returns a structured brief, frame and review criteria. Supply the original references alongside it when using your agent's image tool. For concept art with missing inputs, explicitly allow `--concept`. Treat the result as an illustration.

For a custom provider, replace the example base URL and model ID. Set a separate `OPENAI_API_KEY`. The script never forwards your SkillPX credential automatically. Supported sizes, edit formats and idempotency depend on the provider. URL results are printed. For Base64 responses, use `--output` to pick a new file or keep the original bytes in the generated .bin file.

[MIT license](LICENSE) · Run offline tests with `python -m unittest discover -s tests`.
