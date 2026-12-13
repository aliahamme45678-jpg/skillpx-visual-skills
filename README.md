# SkillPX Visual Skills

**5 大分类 · 27 个视觉工作流 · MIT**　[English](README.en.md)　[API 文档](https://api.skillpx.com/)　[在线生图](https://skillpx.com/image)　[路由入口](SKILL.md)

给 Cursor、Claude Code、Codex 和 Antigravity 一句需求和一张原图。工作流会先确定要改哪里、哪些细节不能动，再安排构图、光线和交付检查。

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

**远程 MCP** 通过 [MCP 接入页](https://skillpx.com/mcp) 获取独立的 MCP Key，连接 `https://api.skillpx.com/mcp`（Streamable HTTP）。下方是 Cursor 用户配置片段，启动客户端前设置 `SKILLPX_MCP_KEY`。[其他客户端配置](https://api.skillpx.com/en/mcp-image-server/)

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
