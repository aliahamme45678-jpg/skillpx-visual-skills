# SkillPX Visual Skills

**5 categories · 27 visual workflows · MIT**　[中文](README.md)　[API docs](https://api.skillpx.com/)　[Web studio](https://skillpx.com/image)　[Skill router](SKILL.md)

Give Cursor, Claude Code, Codex or Antigravity a short brief and, for an edit, the original image. Each workflow defines what to preserve, how to frame the shot and what to check before delivery.

[**Browse all 27 examples →**](examples/README.md) · Compare inputs, inspect outputs and copy each command.

<table>
<tr>
<td width="20%" align="center"><a href="examples/ecommerce.md"><img src="examples/preview/shopping-story.webp" alt="Shoppable editorial"><br>E-commerce</a></td>
<td width="20%" align="center"><a href="examples/social-media.md"><img src="examples/preview/rednote-cover.webp" alt="Xiaohongshu cover"><br>Social media</a></td>
<td width="20%" align="center"><a href="examples/fashion-model.md"><img src="examples/preview/virtual-try-on.webp" alt="Virtual try-on"><br>Fashion &amp; styling</a></td>
<td width="20%" align="center"><a href="examples/image-processing.md"><img src="examples/preview/fabric-swap.webp" alt="Fabric substitution"><br>Image processing</a></td>
<td width="20%" align="center"><a href="examples/creative-tools.md"><img src="examples/preview/avatar-design.webp" alt="Original avatar"><br>Creative tools</a></td>
</tr>
</table>

## One speaker, three edits

| [Source · desktop scene](examples/source.png) | [Hero shot](ecommerce/hero-stage/SKILL.md) · volcanic rock at sunset |
| :---: | :---: |
| [![Orange speaker with a braided loop on an oak desk](examples/source.png)](examples/source.png) | [![Orange speaker on volcanic rock with warm directional light](examples/hero-stage.webp)](examples/hero-stage.webp) |
| [White backdrop](ecommerce/white-sweep/SKILL.md) · clear the space inside the loop | [Selective recolor](ecommerce/product-recolor/SKILL.md) · cobalt blue housing |
| [![Speaker isolated on white with its loop intact](examples/white-sweep.webp)](examples/white-sweep.webp) | [![Blue housing, silver grille and dial on the original desk](examples/product-recolor.webp)](examples/product-recolor.webp) |

Each edit starts from the same AI-generated reference. Zoom in and you'll see slight changes to the grille pattern and a few off-white areas in the cutout. For strict product listings, mask the original hardware and check the background color before export.

<details>
<summary>Show the three original commands and the source image prompt</summary>

Run any command from the repository root. Give your agent’s native image tool the resulting `prompt` and [source.png](examples/source.png). The script runs offline. These are the original Chinese briefs. You can write your own in English.

```bash
python -B -X utf8 scripts/visual.py hero-stage --mode prompt --brief "方形 1:1 产品广告。只换布景，保留橙色音箱、银色圆孔网罩、旋钮刻度、黑色指示孔与右侧编织挂绳。沿用原机位，稍拉远让挂绳也留足边距。让音箱立在深色粗粝火山岩台面，远处是从深酒红过渡到焦糖橙的落日色背景，左上斜射光在背景形成一道宽而柔的光弧，右侧阴影扎实。不要文字、道具和其他产品。" --ref "examples/source.png"

python -B -X utf8 scripts/visual.py white-sweep --mode prompt --brief "白底商品图，1:1，保留整台橙色音箱及右侧编织挂绳，银色网罩、旋钮刻度、黑色指示孔不变。四周留白，挂绳中间露出白底。去掉桌面、书本、植物和投影。" --ref "examples/source.png"

python -B -X utf8 scripts/visual.py product-recolor --mode prompt --brief "方形 1:1，保持原图机位、构图和桌面环境。只将橙色音箱塑料外壳换为饱和的钴蓝色，保留磨砂颗粒和明暗。银色网罩、银色旋钮与黑色刻度、指示孔、挂绳和背景都不要染蓝。" --ref "examples/source.png"
```

The original speaker prompt was as follows.

> A square, candid but sharp product reference photo of a single original pocket-size portable loudspeaker standing on a light oak desk in a home studio. One charismatic unbranded industrial design: a squat horizontal rounded rectangular body (about 1.6 times wider than tall) with generous radiused corners, vivid tangerine orange satin injection-molded plastic housing. The front face has a single large circular fine-perforated brushed aluminium speaker grille on the LEFT, and on the RIGHT one much smaller knurled silver knob with one small black index line pointing straight up, with one tiny unlit black dot below. A short charcoal braided fabric loop emerges from the right side. No other controls. Absolutely no text, logos or watermark. See the entire object and loop, centered, together filling about 76% of the image width. Nearly frontal view from just above and slightly to the right, showing a little of top and right side. Soft daylight from upper left, credible contact shadow. Pale warm wall, slightly blurred stacked closed sketchbooks at the back left, hint of a plant in background, no other items touching the product, no hands. Natural, ordinary desktop context, like a designer's prototype shot on a good phone, believable tactility and crisp construction, no illustration, no UI, one photograph.

</details>

### Text to poster · Sunset Sessions

<table>
<tr>
<td width="32%"><a href="examples/poster-design.webp"><img src="examples/poster-design.webp" alt="Sunset Sessions concept poster in orange and indigo"></a></td>
<td><a href="social-media/poster-design/SKILL.md">Poster design</a> · 3:4<br><br>“Put the sunset and a vinyl record on the same horizon. Let the grooves turn into ripples on the water.”<br><br>This text-only brief pairs the speaker’s orange with deep indigo. No reference image was supplied.</td>
</tr>
</table>

<details>
<summary>Show the poster command</summary>

```bash
python -B -X utf8 scripts/visual.py poster-design --mode prompt --brief "竖版 3:4 音乐节概念海报。只印两行字，主标题「日落声场」，小字「SUNSET SESSIONS」。在温白粗纹纸上，用朱橙色落日和深靛蓝黑胶唱片共用一条地平线，密集的唱片刻纹过渡成水面波纹。大胆的现代中文黑体，像独立唱片厂牌的限色丝网印刷品。不要其他文字、标志、边框或实景样机。"
```

Send the resulting `prompt` to your agent’s native image tool.

</details>

All four examples use the agent’s native image tool. No SkillPX API calls were made. Click an image to inspect it at full size.

## All 27 workflows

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
