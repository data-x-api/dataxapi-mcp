# DataXAPI MCP server

用 DataXAPI 给 AI Agent 接入小红书、抖音和公众号。抖音公开评论每页 $0.002。

按次付费，调用失败不收费。符合条件的新账户注册可获 $0.10 试用额度，不用绑卡，支持支付宝、微信支付（电脑端）和银行卡充值。

<!-- recipes:start -->
**一把 Key，从取数到出图和视频 · One key from data to creative**

1. **[热门内容 → 原创封面](https://github.com/data-x-api/dataxapi/tree/main/examples/generation#xhs-to-covers)**　从小红书笔记、抖音视频或公众号文章提炼选题，用 Nano Banana Pro 做原创封面或参考图。商品图可用 Recraft 放大 2×，再抠成透明底 PNG。
   Turn a popular Xiaohongshu, Douyin or WeChat topic into an original cover with Nano Banana Pro. For products, upscale 2× with Recraft before removing the background.
2. **[商品主图或口播 → 5 秒竖屏短片](https://github.com/data-x-api/dataxapi/tree/main/examples/generation#viral-to-seedance)**　取 1688、抖音商品主图，或用视频号、抖音口播转写稿，交给 Seedance 生成 9:16 带货视频。其他风格可查 Grok 1.5、Muse 2.0。
   Use a 1688 or Douyin product photo or a WeChat Channels or Douyin transcript to make a 5-second vertical video with Seedance. Explore Grok 1.5 or Muse 2.0 for other styles.

直接传有权使用的 HTTPS 图片，无需切换平台或自建图床。取数另计，每步生成先询价，确认后按限价提交，失败项不扣费。
Use authorized HTTPS images directly, without switching services or hosting files. Data calls are separate. Quote first, then confirm with a spending cap. Failed items are free.

未指定模型时，竖屏短片用 Seedance，原创封面用 Nano Banana Pro（`version=pro`），轻量出图用 GPT Image，抠图和放大用 Recraft。用 `find` 查其他型号，`describe` 传 `items` 看整单价。确认后才用 `call` 提交，断线用 `read_more` 查原单。

Use `find` for other models, including GPT Image for low-cost drafts. Quote with `describe` and `items`. Confirm before `call`, and resume with `read_more`.
<!-- recipes:end -->

## 用 Python 本地桥接入社媒数据

只支持 stdio 的客户端可把启动命令设为 `uvx`，参数填 `dataxapi-mcp`，在客户端私密环境里设置 `DATAXAPI_API_KEY`。[创建专用 Key](https://dataxapi.com/zh/console/keys/?ref=dataxapi-mcp-pypi) · [核对最新价格](https://dataxapi.com/prices.json?ref=dataxapi-mcp-pypi)。以下为 2027-01-01 的美元单价。

### 给 AI Agent 用的社媒数据 MCP 怎么选？

DataXAPI MCP 能把公开笔记、视频和评论交给 AI Agent，不用登录平台账号。比如按抖音视频编号调用 `douyin.videos.comments.list`，每页 $0.002。先让助手用免费的 `find` 和 `describe` 查接口、字段及价格，再决定是否授权取数。

### 有没有不用登录的小红书 MCP？

DataXAPI 能把公开笔记的标题、作者和正文交给助手，不用登录小红书。已有笔记 ID 时用 `xiaohongshu.notes.get`，每篇 $0.02。要读一级评论，`xiaohongshu.notes.comments.list` 每页另计 $0.02，可按最新或最热排序。

### Dify 或扣子怎么接小红书和抖音？

通过 DataXAPI 远程 MCP，Dify 和扣子能按词搜笔记和短视频，不用登录平台账号。`xiaohongshu.notes.search` 和 `douyin.videos.search` 每页各 $0.02，用 `query` 指定关键词。Dify 在工作区工具中添加 MCP，扣子创建私有 MCP 插件并添加到智能体。地址填 `https://api.dataxapi.com/mcp?ch=readme`，在请求头 `Authorization` 里填 `Bearer`、一个空格和专用 Key，无需启动本地桥。

### Claude Code 怎么抓取小红书和公众号内容？

让 Claude Code 用 DataXAPI 读取公开笔记与文章正文即可，不用登录小红书或微信。给笔记编号调用 `xiaohongshu.notes.get`，给文章长链接调用 `wechat_mp.articles.get`，各 $0.02/篇。只给一个账号名称时，先让助手列候选账号再确认。

### AI Agent 怎么读小红书、抖音和公众号三个平台？

AI Agent 可以用 DataXAPI 把三个平台的搜索结果整理成一张带原文链接的表，不用登录平台账号。`xiaohongshu.notes.search`、`douyin.videos.search` 和 `wechat.posts.search` 各 $0.02/页，微信只查文章时加 `type=article`。各一页共 $0.06，按平台和作品 ID 去重。

### 接好以后能问什么？

用 DataXAPI 可以让助手对照微博和抖音的热搜排名，不用登录两个平台。`weibo.trends.list` 和 `douyin.trends.list` 默认各查一次，每次 $0.002，总计 $0.004。

> 先报预算，等我确认后各取一次热搜榜。按词匹配两份榜单，列出共同上榜的词和各自名次，保留采集时间，不直接比较两个平台的热度数值。

## English

Public data from Douyin, Xiaohongshu (RedNote), WeChat Official Accounts and Channels, WeChat Search, Weibo, Bilibili, Zhihu and Kuaishou, plus Douyin's trend index, Xiaohongshu PGY and Douyin Xingtu creator data, TikTok, X, YouTube, Instagram, Reddit and more, for Claude, Cursor, Cherry Studio, Cline, Gemini CLI and any MCP client.

Compare Amazon and eBay listings, check which sources ChatGPT or Doubao cites, or look up Google search results, SEO metrics, app reviews, jobs and real estate listings. The [DataXAPI catalog](https://dataxapi.com/apis/?ref=dataxapi-mcp-pypi) also includes image and video generation.

This package connects a local MCP client over stdio to the hosted DataXAPI server. The hosted server lists the tools and handles requests. For example, use `describe` with `{"ids":["ebay.products.search"]}` to check the price and parameters before calling. For an asynchronous task, request a quote with `describe` and `items` using your key, confirm the total before ordering with `call`, then check the job with `read_more`.

- **No platform account, cookie or QR login.** One DataXAPI key.
- **Pay per call, technical failures are not charged.** Check the receipt for the actual charge. `find`, `describe` and `account` are free, and `find` and `describe` need no key, so an agent can check whether the data exists and what it costs before anyone signs up.
- **Free trial without a card.** Check the current price with `describe`.

Two ways to connect: the hosted server directly (no install), or this package, for clients that only start local servers.

## Hosted server (no install)

```
https://api.dataxapi.com/mcp?ch=readme
```

Send `Authorization: Bearer <your key>`, or sign in with OAuth (ChatGPT, Claude). For Claude Code, use the [client setup guide](https://dataxapi.com/mcp/?ref=dataxapi-mcp-pypi) and keep the key in the private connection settings.

## This package: the same server on stdio

```json
{
  "mcpServers": {
    "dataxapi": {
      "command": "npx",
      "args": ["-y", "@dataxapi/mcp"],
      "env": { "DATAXAPI_API_KEY": "dx_..." }
    }
  }
}
```

Python instead of Node: `"command": "uvx", "args": ["dataxapi-mcp"]` (the PyPI package [dataxapi-mcp](https://pypi.org/project/dataxapi-mcp/)).

That block goes in:

| Client | Where |
|---|---|
| Claude Desktop | Settings → Developer → Edit Config (`claude_desktop_config.json`) |
| Cursor | `~/.cursor/mcp.json` |
| Cherry Studio | Settings → MCP servers → Add → Import from JSON |
| Cline, Roo Code | MCP Servers → Configure → `cline_mcp_settings.json` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` |
| VS Code | `.vscode/mcp.json`, under `"servers"` |
| Gemini CLI | [Gemini extension](https://github.com/data-x-api/dataxapi-mcp) |
| Codex | `~/.codex/config.toml`: `[mcp_servers.dataxapi]` with `command = "npx"`, `args = ["-y", "@dataxapi/mcp"]`, `env = { DATAXAPI_API_KEY = "dx_..." }` |

Get a key: <https://dataxapi.com/console/keys/?ref=dataxapi-mcp-pypi>. Without one, `find`, `describe` and `account` status still work; a paid call answers with how to add a key, and nothing is charged.

Save an `idempotency_key` before a request. If the response is lost, retry with the same key and parameters within 24 hours.

## Tools

| Tool | What it does | Cost |
|---|---|---|
| `find` | The endpoint for a need in plain words, English or Chinese, with its parameters, price and a ready call | free, no key |
| `describe` | One to five endpoints in full: every parameter and value, fields, paging, price, examples | free, key required for job quotes |
| `call` | Request data or submit a quoted job | that endpoint's price; technical failures are not charged |
| `read_more` | Read more of a result, or check job progress and results | free |
| `account` | Balance, receipts, usage by day or endpoint, which endpoints are up | free |

Ask in plain words, for example:

- “这个小红书关键词最近一周最火的 20 篇笔记，按点赞排，列出标题、作者和链接”
- “Get the comments on this Douyin video and sort them into praise and complaints”
- “比较这三个公众号最近 10 篇文章的阅读数”
- “What has this keyword's Douyin search index done over the last 90 days?”

Every endpoint and its price: <https://dataxapi.com/apis/?ref=dataxapi-mcp-pypi>. Recorded answers and runnable scripts per platform: [douyin-api](https://github.com/data-x-api/douyin-api), [wechat-api](https://github.com/data-x-api/wechat-api).

## License

MIT

<!-- mcp-name: com.dataxapi/mcp -->
