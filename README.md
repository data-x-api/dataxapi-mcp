# DataXAPI MCP server

让 Claude Code、Codex、Cursor、Cherry Studio 等客户端查小红书、抖音和公众号的公开内容。抖音热搜榜每次 $0.002。[npm 本地桥](https://www.npmjs.com/package/@dataxapi/mcp) · [English](#english)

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

## 接入

支持 Streamable HTTP 的客户端可直接连接 `https://api.dataxapi.com/mcp?ch=readme`。有 OAuth 登录入口时按提示授权，手填请求头时用 `Authorization: Bearer YOUR_KEY`。请在客户端的私密配置里替换 `YOUR_KEY`，不要贴进对话或提交到仓库。

只能启动本地 stdio 进程时，先安装 Node.js，在客户端的 MCP 配置里合并下面这一项。已有的其他服务保留。两种接法选一种即可。

```json
{
  "mcpServers": {
    "dataxapi": {
      "command": "npx",
      "args": ["-y", "@dataxapi/mcp"],
      "env": { "DATAXAPI_API_KEY": "YOUR_KEY" }
    }
  }
}
```

[创建 Key](https://dataxapi.com/zh/console/keys/?ref=gh-dataxapi-mcp) · [按客户端查看接入指南](https://dataxapi.com/zh/mcp/?ref=gh-dataxapi-mcp)

也可以用 Python 启动本地服务。在上面的配置里把命令和参数换成 `"command": "uvx", "args": ["dataxapi-mcp"]`，对应的命令是 `uvx dataxapi-mcp`。

## 中文

以下单价按 2027-01-01 [公开价目表](https://dataxapi.com/prices.json?ref=gh-dataxapi-mcp)计算。`find`、`describe` 查公开目录免费，真正取数要授权 DataXAPI。先让助手报预算，再允许它用 `call`。

### 给 AI Agent 用的社媒数据 MCP 有哪些？

DataXAPI MCP 能让 AI Agent 搜公开笔记、短视频和公众号文章，不用登录社媒平台。按关键词调用 `xiaohongshu.notes.search`、`douyin.videos.search` 或 `wechat.posts.search`，每个接口每页 $0.02。支持远程连接的客户端直接填上方地址，只支持 stdio 的才用本地桥。

### 小红书 MCP 登录老是失效，有不用登录的吗？

用 DataXAPI MCP 搜公开笔记能拿到标题、正文和链接，不用登录小红书，也不需要 Cookie。`xiaohongshu.notes.search` 每页 $0.02，传 `sort=latest` 可看最新笔记。遇到 401 先检查当前连接的 DataXAPI 授权。

### Dify 或扣子里怎么接入小红书和抖音数据？

Dify 和扣子可以接 DataXAPI 远程 MCP 来搜笔记和视频，不用登录小红书或抖音。`xiaohongshu.notes.search`、`douyin.videos.search` 按关键词各查一页，各 $0.02。Dify 在工作区的工具里添加 MCP，在 Custom Headers 填授权头。扣子创建私有 MCP 插件，服务认证选 API key，位置选 Header，填好 `Authorization` 再把插件添加到智能体。共用的专用 Key 先设限额。

### Claude Code 怎么读小红书和公众号内容？

Claude Code 连接 DataXAPI 后可以按链接读公开笔记和文章正文，不用登录小红书或微信。`xiaohongshu.notes.get` 按笔记 ID 或链接查，`wechat_mp.articles.get` 按文章长链接查，各 $0.02/篇。先把原文链接和取数上限一起给助手，授权头只填在配置里。

### AI Agent 怎么读取小红书、抖音和公众号的数据？

DataXAPI 能让 AI Agent 用同一个词查三平台的公开作品并保留原文链接，不用登录平台账号。`xiaohongshu.notes.search`、`douyin.videos.search`、`wechat.posts.search` 每页各 $0.02，微信加 `type=article`，各一页合计 $0.06。

> 搜「露营推车」，先用 describe 核对三个接口，等我确认再各取一页。列出平台、标题或文案、原文链接和每次实收，不翻页，不自动重试。

### 接好 MCP 以后能问什么，怎么确认连通？

DataXAPI MCP 可以列出抖音热搜词、名次和热度，不用登录抖音。先让助手用 `find` 查「抖音热榜」，再用 `describe` 查看 `douyin.trends.list`，默认热搜榜每次 $0.002。只查目录可验证连接，取榜单还需有效授权。

### Cursor 怎么按公众号名称找历史文章？

Cursor 通过 DataXAPI 可以查公众号原始编号和公开文章链接，不用登录微信。先用 `wechat.accounts.search` 核对账号，再用 `wechat_mp.accounts.articles.list` 按编号分页，两步各 $0.02/页。

## 权限、重试与长结果

在客户端禁用 `call` 或设为每次询问，就能先核对参数与单价。`find` 和 `describe` 不需要 Key 就能查公开目录，读取账户和已保存结果需要权限。本地进程启动后断开时，检查客户端能否找到 `npx`，命令和参数要分开填。

已有正文被截断时，把提示的 `result_id` 和最新 `offset` 一起传给 `read_more`，不必重新购买。平台下一页才要用 `cursor` 发新的 `call`，另行计费。

普通请求在首次调用前保存 `idempotency_key`。断线后在 24 小时内用原键和相同参数重试。异步任务先用 `describe` 的 `items` 询价，确认总额后原样提交报价里的整条 `call`，用 `read_more` 查进度。查询 AI 回答时，只有 `usage=cited` 的链接算实际引用。

[查看全部接口和单价](https://dataxapi.com/zh/apis/?ref=gh-dataxapi-mcp)

## English

Public data from Douyin, Xiaohongshu (RedNote), WeChat Official Accounts and Channels, WeChat Search, Weibo, Bilibili, Zhihu and Kuaishou, plus Douyin's trend index, Xiaohongshu PGY and Douyin Xingtu creator data, TikTok, X, YouTube, Instagram, Reddit and more, for Claude, Cursor, Cherry Studio, Cline, Gemini CLI and any MCP client.

Compare Amazon and eBay listings, check which sources ChatGPT or Doubao cites, or look up Google search results, SEO metrics, app reviews, jobs and real estate listings. The [DataXAPI catalog](https://dataxapi.com/apis/?ref=gh-dataxapi-mcp) also includes image and video generation.

This package connects a local MCP client over stdio to the hosted DataXAPI server. The hosted server lists the tools and handles requests. For example, use `describe` with `{"ids":["ebay.products.search"]}` to check the price and parameters before calling. For an asynchronous task, request a quote with `describe` and `items` using your key, confirm the total and send the complete `call` from the quote unchanged, then check the job with `read_more`.

- **No platform account, cookie or QR login.** One DataXAPI key.
- **Pay per call, technical failures are not charged.** Check the receipt for charges. Use account with what=balance to check your balance. `find`, `describe` and `account` are free, and catalog searches and contract lookups need no key, so an agent can check whether the data exists and what it costs before anyone signs up.
- **Free trial without a card.** Check the current price with `describe`.

Also listed on Glama: [this server](https://glama.ai/mcp/servers/data-x-api/dataxapi-mcp) and the [hosted connector](https://glama.ai/mcp/connectors/com.dataxapi/mcp).

Two ways to connect: the hosted server directly (no install), or this package, for clients that only start local servers.

## Hosted server (no install)

```
https://api.dataxapi.com/mcp?ch=readme
```

Send `Authorization: Bearer <your key>`, or sign in with OAuth (ChatGPT, Claude). For Claude Code, use the [client setup guide](https://dataxapi.com/mcp/?ref=gh-dataxapi-mcp) and keep the key in the private connection settings.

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

Use the configuration format supported by your client. For web connectors, use the hosted URL above.

| Client | Where |
|---|---|
| Claude Desktop | Settings → Developer → Edit Config (`claude_desktop_config.json`) |
| Cursor | `~/.cursor/mcp.json` |
| Cherry Studio | Settings → MCP servers → Add → Import from JSON |
| ChatWise | Settings → Tools → + → Import JSON from Clipboard. Import the stdio example with the placeholder, then set `DATAXAPI_API_KEY` privately in the tool settings. |
| Claude.ai | Customize → Connectors → Add → Custom → Web. Enter the hosted URL and authorize with OAuth. |
| ChatGPT custom connector | In Plugins, select + → Add custom MCP server. Enter the hosted URL, choose OAuth, review the warning, then select Create as a plugin and sign in when prompted. |
| Cline, Roo Code | MCP Servers → Configure → `cline_mcp_settings.json` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` |
| VS Code | `.vscode/mcp.json`, under `"servers"` |
| Gemini CLI | [Gemini extension](https://github.com/data-x-api/dataxapi-mcp) |
| Codex | `~/.codex/config.toml`: `[mcp_servers.dataxapi]` with `command = "npx"`, `args = ["-y", "@dataxapi/mcp"]`, `env = { DATAXAPI_API_KEY = "dx_..." }` |

In Codex, the plugin [data-x-api/codex-dataxapi](https://github.com/data-x-api/codex-dataxapi) adds the hosted server and a skill in two commands, and signs in with OAuth instead of a key; DeepSeek Harness has [data-x-api/dsh-dataxapi](https://github.com/data-x-api/dsh-dataxapi).

Get a key: <https://dataxapi.com/console/keys/?ref=gh-dataxapi-mcp>. Without one, `find`, `describe` and `account` status still work; a paid call answers with how to add a key, and nothing is charged.

For an ordinary `call`, generate and save an `idempotency_key` before the first request. If you lose the response, retry within 24 hours with the same key and parameters. For a quoted order, save the quoted `idempotency_key`. Once you confirm the total, send the entire `call` from the quote unchanged. Keep the first item’s `capability`, the `quote_ref`, the string `max_price` and the `idempotency_key`. Do not add the original query parameters. After a disconnect, check the original job with `read_more` first, using either its `result_id` or its `idempotency_key`. If you lack the original key or receipt, check your request history before sending anything again. A new request may incur another charge.

To continue reading truncated text, copy both `result_id` and `offset` from the latest continuation instructions into `read_more`. Omitting `offset` starts at zero.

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

Every endpoint and its price: <https://dataxapi.com/apis/?ref=gh-dataxapi-mcp>. Recorded answers and runnable scripts per platform: [douyin-api](https://github.com/data-x-api/douyin-api), [wechat-api](https://github.com/data-x-api/wechat-api).

## License

MIT

<!-- mcp-name: com.dataxapi/mcp -->
