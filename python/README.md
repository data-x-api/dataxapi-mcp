# DataXAPI MCP server

Public data from Douyin, Xiaohongshu (RedNote), WeChat Official Accounts and Channels, WeChat Search, Weibo, Bilibili, Zhihu and Kuaishou, plus Douyin's trend index, Xiaohongshu PGY and Douyin Xingtu creator data, TikTok, X, YouTube, Instagram, Reddit and more, for Claude, Cursor, Cherry Studio, Cline, Gemini CLI and any MCP client.

Compare Amazon and eBay listings, check which sources ChatGPT or Doubao cites, or look up Google search results, SEO metrics, app reviews, jobs and real estate listings. The [DataXAPI catalog](https://dataxapi.com/apis/?ref=dataxapi-mcp-pypi) also includes image and video generation.

This package connects a local MCP client over stdio to the hosted DataXAPI server. The hosted server lists the tools and handles requests. For example, use `describe` with `{"ids":["ebay.products.search"]}` to check the price and parameters before calling. For an asynchronous task, request a quote with `describe` and `items` using your key, confirm the total before ordering with `call`, then check the job with `read_more`.

- **No platform account, cookie or QR login.** One DataXAPI key.
- **Pay per call, errors are not charged.** Every result states what it cost and the balance left. `find`, `describe` and `account` are free, and `find` and `describe` need no key, so an agent can check whether the data exists and what it costs before anyone signs up.
- **Free trial without a card.** Check the current price with `describe`.

Two ways to connect: the hosted server directly (no install), or this package, for clients that only start local servers.

中文说明在下面：[中文](#中文)

## Hosted server (no install)

```
https://api.dataxapi.com/mcp?ch=readme
```

Send `Authorization: Bearer <your key>`, or sign in with OAuth (ChatGPT, Claude). Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi "https://api.dataxapi.com/mcp?ch=readme" --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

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
| Gemini CLI | `gemini extensions install https://github.com/data-x-api/dataxapi-mcp` |
| Codex | `~/.codex/config.toml`: `[mcp_servers.dataxapi]` with `command = "npx"`, `args = ["-y", "@dataxapi/mcp"]`, `env = { DATAXAPI_API_KEY = "dx_..." }` |

Get a key: <https://dataxapi.com/console/keys/?ref=dataxapi-mcp-pypi>. Without one, `find`, `describe` and `account` status still work; a paid call answers with how to add a key, and nothing is charged.

A `call` without an `idempotency_key` gets one, so an answer lost on the way can be fetched again without paying twice.

## Tools

| Tool | What it does | Cost |
|---|---|---|
| `find` | The endpoint for a need in plain words, English or Chinese, with its parameters, price and a ready call | free, no key |
| `describe` | One to five endpoints in full: every parameter and value, fields, paging, price, examples | free, no key |
| `call` | Request data or submit a quoted job | that endpoint's price; errors are not charged |
| `read_more` | Read more of a result, or check job progress and results | free |
| `account` | Balance, receipts, usage by day or endpoint, which endpoints are up | free |

Ask in plain words, for example:

- “这个小红书关键词最近一周最火的 20 篇笔记，按点赞排，列出标题、作者和链接”
- “Get the comments on this Douyin video and sort them into praise and complaints”
- “比较这三个公众号最近 10 篇文章的阅读数”
- “What has this keyword's Douyin search index done over the last 90 days?”

Every endpoint and its price: <https://dataxapi.com/apis/?ref=dataxapi-mcp-pypi>. Recorded answers and runnable scripts per platform: [douyin-api](https://github.com/data-x-api/douyin-api), [wechat-api](https://github.com/data-x-api/wechat-api).

## 中文

在 Claude、Cursor、Cherry Studio、Cline、Gemini CLI 等任何 MCP 客户端里，取抖音（含巨量算数、星图）、小红书（含蒲公英）、公众号、视频号、微信搜一搜、微博、B站、知乎、快手，以及 TikTok、X、YouTube 等平台的公开数据。

也可以查淘宝、京东、1688、Amazon 和 eBay 的商品价格，核对 ChatGPT、豆包等 AI 回答和引用，取搜索结果、SEO 指标、应用评价、招聘和房产信息，或提交生图、生视频任务。

本地桥用 stdio 连接客户端，工具和结果由 DataXAPI 远程服务提供。比如查 eBay 商品，先用 `describe` 查看 `ebay.products.search` 的参数和价格。异步任务要带 Key 用 `describe` 的 `items` 询价，确认总价后用 `call` 下单，再用 `read_more` 查进度和结果。

- **不用平台账号、不用 Cookie、不用扫码**，一把 DataXAPI Key。
- **按次付费，出错不收费。**每次结果写明扣了多少、还剩多少。`find`、`describe`、`account` 免费，前两个不用 Key。
- **免费试用，不用绑卡。**可先用 `describe` 核对当次价格。

能直接连远程地址的客户端，用 `https://api.dataxapi.com/mcp?ch=readme` 加 `Authorization: Bearer <你的 Key>` 就行，不用装任何东西。只能启动本地服务的客户端，把上面那段 `mcpServers` 配置贴进去（Node 用 `npx -y @dataxapi/mcp`，Python 用 `uvx dataxapi-mcp`）。

拿 Key：<https://dataxapi.com/zh/console/keys/?ref=dataxapi-mcp-pypi>。全部接口和价格：<https://dataxapi.com/zh/apis/?ref=dataxapi-mcp-pypi>。

## Develop

```bash
npm install
npm test   # starts the package over stdio against the hosted server with no key; spends nothing
```

## License

MIT

<!-- mcp-name: com.dataxapi/mcp -->
