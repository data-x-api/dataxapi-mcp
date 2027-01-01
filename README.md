# DataXAPI MCP server

让 Claude Code、Codex、Cursor、Cherry Studio 等客户端查小红书、抖音和公众号的公开内容。先核对参数与价格，再决定是否调用。[npm 本地桥](https://www.npmjs.com/package/@dataxapi/mcp) · [English](#english)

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

### 怎么确认接好了，又不花钱？

重启客户端，打开新对话，先只让助手查目录。

> 请列出 DataXAPI 的工具。仅用 describe 查看 xiaohongshu.notes.search、douyin.videos.search 和 wechat.posts.search 的参数与单价。不要调用 call，不要读取余额。

工具名应为 `find`、`describe`、`call`、`read_more`、`account`。能看到目录说明连接已建立。查公开目录不需要 Key，不能凭这一步判断付费调用权限。

### AI Agent 怎么读取小红书、抖音和公众号的数据？

给助手同一个词，比如「露营推车」。让它先用 `describe` 核对下面三个接口，等你确认预算再各查一页。公众号文章用 `wechat.posts.search` 并指定 `type=article`。请助手按平台、标题、原文链接整理，保留每次回执。

```json
{"ids":["xiaohongshu.notes.search","douyin.videos.search","wechat.posts.search"]}
```

### 小红书 MCP 登录老是失效怎么办，有不用登录的吗？

查公开笔记无需登录小红书，也不用把浏览器 Cookie 给助手。DataXAPI 的付费查询需要自己的授权。遇到 401 时，确认当前连接用的是 OAuth 还是手填 Key，只更新正在用的那一项。

### 怎么让 Cursor 通过 MCP 读公众号文章？

贴公开文章的长链接，让它先查 `wechat_mp.articles.get` 的参数。如果手里只有公众号名称，先 `wechat.accounts.search` 找到原始编号，再用 `wechat_mp.accounts.articles.list` 查文章链接，各步单独计价。

### Claude Code 怎么抓取小红书和公众号内容？

配置远程连接后，让它先用 `find` 按需求找接口。只有笔记链接时查 `xiaohongshu.notes.get`，有公众号文章链接时查 `wechat_mp.articles.get`。不需要打开微信客户端。

### 只想查价格，怎么避免 AI 直接下单？

在客户端把 `call` 设为每次询问，或者禁用它。`find`、`describe`、`read_more`、`account` 标记为只读，其中已保存的结果和账户信息仍有访问权限要求。`call` 会产生消费，不能把整个连接视为只读。公开内容接口不替你发帖、评论或私信。

### 能看到工具，为什么还提示没有权限？

先检查请求头有没有填在当前服务的 headers 里，或本地进程有没有读到 `DATAXAPI_API_KEY`。若已授权，核对 Key 的可用范围和预算。不要让助手打印 Key。

### 本地服务一启动就断开，怎么查？

确认客户端能找到 `npx`，命令和参数分开填，服务名没有重复。重启后重新列工具。可以直接连 HTTP 的客户端也可只配置上面的远程地址。

### 结果只显示了一半，还要再买一次吗？

已有正文被截断时，把响应提示的 `result_id` 和 `offset` 一起照抄给 `read_more`。每次都用最新提示的偏移量，省略它会从 0 开始读。要平台的下一页才用 `cursor` 发新的 `call`，下一页单独计费。

### 怎么查豆包回答里的引用链接？

用 `describe` 的 `items` 给 `doubao.answers.get` 询价，保存报价给出的 `idempotency_key`。确认总额后，原样发送报价给出的整条 `call`，保留首项的 `capability`、`quote_ref`、字符串 `max_price` 和 `idempotency_key`，不再附原查询参数。用 `read_more` 查看进度和结果，断线后也先查原任务。传任务编号或报价给出的幂等键，二选一。只把 `usage=cited` 的链接计作引用。

普通 `call` 在首次请求前就要生成并保存 `idempotency_key`。丢失响应时，24 小时内用原键和相同参数重发。没有原键或回执时先核对调用记录，盲目重发可能再次扣费。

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
| Gemini CLI | `gemini extensions install https://github.com/data-x-api/dataxapi-mcp` |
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

## Develop

```bash
npm install
npm test   # starts the package over stdio against the hosted server with no key; spends nothing
```

## License

MIT

<!-- mcp-name: com.dataxapi/mcp -->
