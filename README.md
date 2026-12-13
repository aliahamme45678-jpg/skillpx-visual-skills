# SkillPX Visual Skills

**5 大分类 · 27 个视觉工作流 · MIT**　[English](README.en.md)　[API 文档](https://api.skillpx.com/)　[在线生图](https://skillpx.com/image)　[路由入口](SKILL.md)

给 Cursor、Claude Code、Codex 和 Antigravity 一句需求和一张原图。工作流会先确定要改哪里、哪些细节不能动，再安排构图、光线和交付检查。

[**查看全部 27 个场景实图 →**](examples/README.md)　可看原图对比、复制指令，点击下图进入分类。

<table>
<tr>
<td width="20%" align="center"><a href="examples/ecommerce.md"><img src="examples/preview/shopping-story.webp" alt="卖货图文"><br>电商设计</a></td>
<td width="20%" align="center"><a href="examples/social-media.md"><img src="examples/preview/rednote-cover.webp" alt="小红书封面"><br>自媒体创作</a></td>
<td width="20%" align="center"><a href="examples/fashion-model.md"><img src="examples/preview/virtual-try-on.webp" alt="服装试穿"><br>模特穿戴</a></td>
<td width="20%" align="center"><a href="examples/image-processing.md"><img src="examples/preview/fabric-swap.webp" alt="换面料"><br>图像处理</a></td>
<td width="20%" align="center"><a href="examples/creative-tools.md"><img src="examples/preview/avatar-design.webp" alt="头像设计"><br>智能设计</a></td>
</tr>
</table>

## 一张音箱图，三种商品图

| [原图 · 桌面上的音箱](examples/source.png) | [主图布景](ecommerce/hero-stage/SKILL.md) · 火山岩与落日 |
| :---: | :---: |
| [![桌上的橙色音箱，右侧带编织挂绳](examples/source.png)](examples/source.png) | [![橙色音箱放在火山岩上，侧光打亮银色网罩](examples/hero-stage.webp)](examples/hero-stage.webp) |
| [白底商品图](ecommerce/white-sweep/SKILL.md) · 清掉挂绳内的背景 | [局部换色](ecommerce/product-recolor/SKILL.md) · 只把外壳换成钴蓝 |
| [![白底上的橙色音箱，挂绳完整](examples/white-sweep.webp)](examples/white-sweep.webp) | [![相同桌面上的蓝色音箱，旋钮和网罩仍为银色](examples/product-recolor.webp)](examples/product-recolor.webp) |

三次编辑都从同一张 AI 生成的音箱原图开始。放大看，网孔排列略有变化，白底也有少量近白像素。商品规格要求严格时，用原图蒙版保留细节并校正底色。

<details>
<summary>查看三条原始生成指令和音箱原图提示词</summary>

从仓库根目录任选一条运行。将输出中的 `prompt` 和 [source.png](examples/source.png) 一起交给 Agent 原生生图工具。脚本只生成提示词，不发网络请求。

```bash
python -B -X utf8 scripts/visual.py hero-stage --mode prompt --brief "方形 1:1 产品广告。只换布景，保留橙色音箱、银色圆孔网罩、旋钮刻度、黑色指示孔与右侧编织挂绳。沿用原机位，稍拉远让挂绳也留足边距。让音箱立在深色粗粝火山岩台面，远处是从深酒红过渡到焦糖橙的落日色背景，左上斜射光在背景形成一道宽而柔的光弧，右侧阴影扎实。不要文字、道具和其他产品。" --ref "examples/source.png"

python -B -X utf8 scripts/visual.py white-sweep --mode prompt --brief "白底商品图，1:1，保留整台橙色音箱及右侧编织挂绳，银色网罩、旋钮刻度、黑色指示孔不变。四周留白，挂绳中间露出白底。去掉桌面、书本、植物和投影。" --ref "examples/source.png"

python -B -X utf8 scripts/visual.py product-recolor --mode prompt --brief "方形 1:1，保持原图机位、构图和桌面环境。只将橙色音箱塑料外壳换为饱和的钴蓝色，保留磨砂颗粒和明暗。银色网罩、银色旋钮与黑色刻度、指示孔、挂绳和背景都不要染蓝。" --ref "examples/source.png"
```

音箱原图使用以下提示词生成。

> A square, candid but sharp product reference photo of a single original pocket-size portable loudspeaker standing on a light oak desk in a home studio. One charismatic unbranded industrial design: a squat horizontal rounded rectangular body (about 1.6 times wider than tall) with generous radiused corners, vivid tangerine orange satin injection-molded plastic housing. The front face has a single large circular fine-perforated brushed aluminium speaker grille on the LEFT, and on the RIGHT one much smaller knurled silver knob with one small black index line pointing straight up, with one tiny unlit black dot below. A short charcoal braided fabric loop emerges from the right side. No other controls. Absolutely no text, logos or watermark. See the entire object and loop, centered, together filling about 76% of the image width. Nearly frontal view from just above and slightly to the right, showing a little of top and right side. Soft daylight from upper left, credible contact shadow. Pale warm wall, slightly blurred stacked closed sketchbooks at the back left, hint of a plant in background, no other items touching the product, no hands. Natural, ordinary desktop context, like a designer's prototype shot on a good phone, believable tactility and crisp construction, no illustration, no UI, one photograph.

</details>

### 从文字到海报 · 日落声场

<table>
<tr>
<td width="32%"><a href="examples/poster-design.webp"><img src="examples/poster-design.webp" alt="日落声场音乐节概念海报"></a></td>
<td><a href="social-media/poster-design/SKILL.md">海报设计</a> · 3:4<br><br>「让落日与黑胶唱片共用一条地平线，让唱片刻纹延伸为水波。」<br><br>只给文字，不传音箱图。画面沿用橙色，用深靛蓝压住下半幅。</td>
</tr>
</table>

<details>
<summary>查看海报生成指令</summary>

```bash
python -B -X utf8 scripts/visual.py poster-design --mode prompt --brief "竖版 3:4 音乐节概念海报。只印两行字，主标题「日落声场」，小字「SUNSET SESSIONS」。在温白粗纹纸上，用朱橙色落日和深靛蓝黑胶唱片共用一条地平线，密集的唱片刻纹过渡成水面波纹。大胆的现代中文黑体，像独立唱片厂牌的限色丝网印刷品。不要其他文字、标志、边框或实景样机。"
```

将输出中的 `prompt` 直接交给 Agent 原生生图工具。

</details>

以上四个工作流示例均由 Agent 原生生图工具生成，未调用 SkillPX API。点击图片可查看大图。

## 27 个工作流

| 分类 | 数量 | 工作流 |
| --- | ---: | --- |
| 电商设计 | 9 | [商品套图](ecommerce/catalog-series/SKILL.md) · [商品详情配图](ecommerce/detail-panel/SKILL.md) · [卖货图文](ecommerce/shopping-story/SKILL.md) · [高级主图背景](ecommerce/hero-stage/SKILL.md) · [白底商品图](ecommerce/white-sweep/SKILL.md) · [商品图精修](ecommerce/surface-retouch/SKILL.md) · [商品换色](ecommerce/product-recolor/SKILL.md) · [图像优化](ecommerce/image-polish/SKILL.md) · [A+ 模块图](ecommerce/aplus-panel/SKILL.md) |
| 自媒体创作 | 3 | [小红书封面](social-media/rednote-cover/SKILL.md) · [海报设计](social-media/poster-design/SKILL.md) · [公众号配图](social-media/wechat-editorial/SKILL.md) |
| 模特穿戴 | 4 | [模特替换](fashion-model/model-casting/SKILL.md) · [服装试穿](fashion-model/virtual-try-on/SKILL.md) · [场景融合](fashion-model/fashion-location/SKILL.md) · [配饰上身](fashion-model/accessory-styling/SKILL.md) |
| 图像处理 | 8 | [人像换背景](image-processing/portrait-background/SKILL.md) · [图片修复](image-processing/photo-repair/SKILL.md) · [图片翻译](image-processing/image-translation/SKILL.md) · [场景置换](image-processing/scene-replacement/SKILL.md) · [立体展示图](image-processing/garment-volume/SKILL.md) · [提取平铺图](image-processing/flat-lay/SKILL.md) · [换面料](image-processing/fabric-swap/SKILL.md) · [细节放大](image-processing/detail-macro/SKILL.md) |
| 智能设计 | 3 | [Logo 设计](creative-tools/logo-design/SKILL.md) · [头像设计](creative-tools/avatar-design/SKILL.md) · [反推提示词](creative-tools/prompt-reconstruction/SKILL.md) |

## 30 秒安装

在你的项目根目录运行一条命令。Cursor、Codex 和 Antigravity 可用项目级目录。

```bash
git clone https://github.com/aliahamme45678-jpg/skillpx-visual-skills.git .agents/skills/skillpx-visual-skills
```

Claude Code 使用以下路径。

```bash
git clone https://github.com/aliahamme45678-jpg/skillpx-visual-skills.git .claude/skills/skillpx-visual-skills
```

重新打开项目或新建会话。保留整个目录，根技能会按语义选择子工作流。若客户端没有自动匹配，直接指定 `skillpx-visual-skills` 或让 Agent 阅读根目录的 [SKILL.md](SKILL.md)。[Cursor](https://cursor.com/docs/context/skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://developers.openai.com/codex/skills/) · [Antigravity](https://antigravity.google/docs/skills)

> 把这张银色耳机做成白底商品图。网孔、品牌字和连接线要原样保留。先给我提示词。

> 给这款衬衫做三张商品套图。先确认正面主图，随后只变动作和取景。不要新增道具。

> 看图反推提示词。分别写出可以确认的光向、构图和你不确定的部分，不出图。

## 从样稿到交付

以商品套图为例，先用一张图锁定机位、主光方向、包装与色彩。确认后让第二张展示使用动作，第三张展示局部。标签出错只修文字区域。要求像素一致的商标、条码和数字，保留原始图层后合成。模型输出要人工验收。

反推提示词由 Agent 的视觉能力完成，默认只输出文字。只有明确要求重绘时，才把审核过的描述交给生图工具。图片翻译也先核对译文，再改图。

## 两种执行方式

下列命令在仓库根目录执行。共享脚本使用 Python 3.10+ 标准库。Windows 若没有 `python` 命令，可用 `py -3`。预览和提取提示词无需密钥。

### A · SkillPX API 或远程 MCP

[获取开发者 Key](https://skillpx.com/developer)，通过环境变量 `SKILLPX_API_KEY` 提供给进程。默认地址为 `https://api.skillpx.com/v1`。以下命令只预览。

```bash
python scripts/visual.py --list
python scripts/visual.py --brief "做小红书封面，周末陶艺课，标题后加"
python scripts/visual.py white-sweep --ref product.png --brief "保留瓶身字样，仅换白底"
python scripts/visual.py virtual-try-on --ref wearer.jpg --ref shirt.png --brief "保留第一张姿势，穿第二张衬衫"
python scripts/visual.py poster-design --model nano-banana-3 --tier 8K --ratio 1:1 --brief "方形植物海报，版画质感，预留标题区"
```

确认预览后，给选定命令追加 `--run` 才会发送一次可能计费的请求。无图走 `POST /v1/images/generations`，有图走 `POST /v1/images/edits`。本地 PNG、JPEG、WebP 走 multipart，公网 HTTPS 链接走 JSON。同一任务最多六张输入，本地单张不超过 15 MiB，整包不超过 64 MiB。只上传获授权素材。

| 代表档位 | 每张成功出图 | 10 张 |
| --- | ---: | ---: |
| Image 2.6 · 1K | ¥0.03 | ¥0.30 |
| Nano Banana 3 · 8K | ¥0.14 | ¥1.40 |

发布时[公开目录](https://api.skillpx.com/api/v1/developer/models)共 12 款，均支持文生图和参考图编辑。价格以实时目录为准，确认失败不扣费。每次请求只出一张，超时参数为 180 秒，不自动重试。相同输入会得到同一个 `Idempotency-Key`。超时或 409 先查[用量记录](https://skillpx.com/developer?view=usage)，有意再生成新版本时另指定 `--idempotency-key`。及时保存返回的图片链接对应的文件。

**远程 MCP** 通过 [MCP 接入页](https://skillpx.com/mcp) 获取独立的 MCP Key，连接 `https://api.skillpx.com/mcp`（Streamable HTTP）。下方是 Cursor 用户配置片段，启动客户端前设置 `SKILLPX_MCP_KEY`。[其他客户端配置](https://api.skillpx.com/docs/mcp/cursor-image-mcp/)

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
python scripts/visual.py avatar-design --mode mcp --brief "原创机械小鸟头像，留出圆形裁切余量"
```

把输出中的 `arguments` 交给客户端调用 `generate_image`。脚本只准备参数。垫图传经授权的公网 HTTPS 链接，本地私有图片可改走 API 上传。

### B · Agent 原生生图或自选接口

```bash
python scripts/visual.py logo-design --mode prompt --brief "独立书店，折页和月牙合成一个单色图形"
python scripts/visual.py poster-design --base-url https://provider.example/v1 --model your-model --size 1024x1024 --brief "春季手作市集"
```

`--mode prompt` 输出结构化视觉指令、画幅和验收项。把原图随指令交给当前 Agent 的生图能力即可。若只有文字构想，需原图的工作流可显式加 `--concept`，结果仅作示意。

自选接口请替换示例地址和模型名，使用独立环境变量 `OPENAI_API_KEY`。脚本不会自动转发 SkillPX 密钥。兼容性取决于服务商支持的 Images 路径、尺寸及传图方式。返回 URL 时直接打印链接，返回 Base64 时可用 `--output` 指定新文件，否则保存为当前目录下的 .bin 原图字节。

[MIT 许可](LICENSE) · 运行离线检查 `python -m unittest discover -s tests`。
