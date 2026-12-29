# 免费开发者资源精选（中文）

> 面向链上开发、RPC 监控、AI 实验与自动化研究的**免费层**速查表。
> 数据来源：[ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev)（146k+ stars，1600+ 贡献者，57 大类）。
> 整理日期：2026-11-29；最近核验：2026-12-29（原有 61 个链接 60 个 HTTP 200、1 个 429 限流，新增 2 个官网定价链接可达；Turso / Neon 额度按官网核对修正）。免费额度会随时调整，**接入前请以厂商官网为准**。

## 入选口径（沿用上游规则）

- 必须是**免费层**，不是 7/14 天试用；按时长算至少免费 1 年。
- 不接受把 HTTPS/TLS 加密锁在付费层的厂商。
- 只列 as-a-Service 服务，不含自托管软件。

## 合规提醒（务必先读）

1. 这些额度用于**学习、原型、自有项目**，不要拿来做批量灌水、挖矿、绕过风控或规避付费。
2. 别写自动化脚本去**批量注册账号薅额度**——违反各厂商 ToS，也是 GitHub 可接受使用政策明令禁止的批量活动。
3. 免费层随时可能缩水或收费，生产环境不要单点依赖。
4. 本仓库所有工具默认 dry-run / 测试网，与下面的资源搭配时同样适用。

---

## 一、云厂商永久免费层（最硬的基础设施）

| 厂商 | 关键免费额度 |
| --- | --- |
| [Oracle Cloud](https://www.oracle.com/cloud/free/) | 2 台 AMD VM（VM.Standard.E2.1.Micro，各 1/8 OCPU + 1GB）+ Arm A1 每月 1,500 OCPU·时 / 9,000 GB·时（Always Free 约合 2 OCPU + 12GB 内存，可建 1–2 台）；200GB 块存储（含引导盘，实例台数受此约束）+ 20GB 对象/归档存储 + 2 个 Autonomous AI 数据库 + 每月 10TB 出网。仅限主区域，低利用率实例 7 天可能被回收。详见 [Oracle Always Free 官方文档](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)（2026-12-08 核验）。 |
| [Google Cloud](https://cloud.google.com/free) | Cloud Run 每月 200 万次请求；Cloud Functions 每月 200 万次；BigQuery 每月 1TB 查询 + 10GB 存储；Cloud Shell 每周 60 小时（5GB 持久盘）；e2-micro 1 台；Cloud Build 每天 120 分钟。 |
| [AWS](https://aws.amazon.com/free/) | Lambda 每月 100 万次请求；CloudFront 每月 1TB 出网 + 1000 万 HTTP 请求；DynamoDB 25GB；SQS/SNS 各 100 万次。 |
| [Azure](https://azure.microsoft.com/free/) | Functions 每月 100 万次；App Service 10 个应用（60 CPU 分钟/天）；Azure DevOps 5 用户 + 无限私有库；Static Web Apps 免费 SSL + 自定义域名；Cosmos DB 25GB。 |
| [Cloudflare](https://www.cloudflare.com/) | 无限域名免费 DNS + CDN + SSL + DDoS 防护；**Workers 每天 10 万次请求**；Workers KV 每天 10 万次读；R2 每月 10GB；D1 每天 500 万行读；Pages 每月 500 次构建；TURN 每月 1TB 出网。 |
| [IBM Cloud](https://www.ibm.com/cloud/free/) | Cloudant 1GB；API Connect 每月 5 万次调用；Log Analysis 每天 500MB。 |

> 核验说明（2026-12-08）：Oracle 条目按官方文档修正 —— Arm A1 免费额度为每月 1,500 OCPU·时 / 9,000 GB·时（约 2 OCPU + 12GB 内存，1–2 台），对象/归档存储共 20GB；此前“4 核 / 24GB、对象存储 10GB”的说法已过时。其他条目仍源自上游清单，额度请以厂商官网为准。
>
> 核验说明（2026-12-18）：Google AI Studio 的 Gemma 4 免费层补齐上游明确标注的 1.6 万输入 token/分钟上限（此前只列请求频次，易误判生成能力）；上游 star 数快照更新为 145k+（API 实测 145,855）。isitdownstatus.com 探测返回 429 属限流而非失效，链接可达。
>
> 核验说明（2026-12-29）：按 Turso 与 Neon 官方定价修正两处过时额度；上游 star 快照更新为 146k+（API 实测 146,666）。原有 61 个链接 60 个 HTTP 200（isitdownstatus.com 仍为 429 限流），新增 2 个官方定价链接均已核验可达。

## 二、AI 算力与模型（对应本项目 AI 实验方向）

- [Google AI Studio](https://aistudio.google.com/) — 免费调用 Gemini 3.5 Flash / Gemini 3 Flash / Gemma 4。Flash 免费层 5 次/分钟、20 次/天、25 万输入 token/分钟；Gemma 4 免费层 30 次/分钟、14400 次/天，**但仅 1.6 万输入 token/分钟**（长文本场景需按此上限设计）。
- [OpenRouter 免费模型](https://openrouter.ai/models?q=free) — 聚合 DeepSeek R1/V3、Llama、Moonshot 等免费模型，OpenAI 兼容格式，有速率限制。
- [Pollinations.AI](https://pollinations.ai/) — 免费文生图 + API，**无需注册、无需 API Key**。
- [Gonka Broker](https://gonkabroker.com/) — OpenAI 兼容 API，跑在去中心化 GPU 网络上，每月 **100 万+ 免费 token**。
- [Lumenfall.ai](https://lumenfall.ai/) — OpenAI 兼容图像网关，**FLUX.1 [schnell] FP8 注册用户永久免费、不限量**；其他模型按供应商原价。
- [Kaggle](https://www.kaggle.com/) — 4 核 / 30GB 环境无周限制；手机验证后每周 30 小时 T4 或 P100 GPU；身份认证后每周 20 小时 TPU v3-8（96 核 / 330GB）。
- [Hugging Face](https://huggingface.co) — 免费额度每月 3 万输入字符。
- [Mediaworkbench.ai](https://mediaworkbench.ai/) — 10 万免费字数，覆盖 Azure OpenAI / DeepSeek / Gemini。

> LLM 可观测性免费层：[Langfuse](https://langfuse.com/)（每月 5 万 observations，永久免费）、[Portkey](https://portkey.ai/)（每月 1 万请求）、[Arize AX](https://arize.com/)（每月 2.5 万 spans）。

## 三、RPC / 节点健康监控（对应 `rpc-healthcheck`、`bridge-monitor`）

| 服务 | 免费额度 |
| --- | --- |
| [UptimeRobot](https://uptimerobot.com/) | 50 个监控，5 分钟间隔，支持 HTTP / ping / 端口 / 关键词。 |
| [PingWise](https://pingwise.com/) | 6 大洲 15 个探针，每月 65 万次检查（约 75 个监控 × 5 分钟），无需信用卡。 |
| [Better Stack](https://betterstack.com/better-uptime) | 10 个监控，3 分钟间隔，含状态页；日志版 3GB / 保留 3 天。 |
| [Grafana Cloud](https://grafana.com/products/cloud/) | 3 用户 / 10 仪表盘 / 100 告警；Prometheus 1 万 series，Loki 50GB 日志，保留 14 天。 |
| [OpenObserve](https://openobserve.ai/) | 每月 200GB 日志摄取，保留 15 天。 |
| [isitdownstatus.com](https://isitdownstatus.com/) | 免费公共 JSON API，查询 500+ 主流服务实时状态，无需鉴权、支持 CORS。 |
| [Prismix](https://prismix.dev) | 免费 REST API 查 75+ AI 服务运行状态，无需鉴权。 |

## 四、内网穿透 / Webhook（对应 `onchain-interactor` 调试）

- [Cloudflare Tunnel](https://www.cloudflare.com/products/tunnel/) — Quick Tunnels **免账号**，一条命令把本地 HTTP 端口暴露到 `trycloudflare.com` 随机子域。
- [serveo](https://serveo.net/) — 免安装、免注册、免费子域、无明确限额。
- [localhost.run](https://localhost.run/) — 一条 SSH 命令暴露本地服务。
- [Pinggy](https://pinggy.io) — 单命令生成公网 URL，支持 HTTPS/TCP/TLS，免费 60 分钟会话。
- [Hookdeck](https://hookdeck.com/pricing) — 每月 10 万请求 + 10 万次投递，webhook 开发调试。
- [Svix](https://www.svix.com/) — Webhooks as a Service，每月 5 万条免费。
- [Tailscale](https://tailscale.com/) — WireGuard 零配置 VPN，个人版 100 设备 / 3 用户免费。
- [ZeroTier](https://www.zerotier.com) — 开源虚拟以太网，25 客户端加密网络免费。

## 五、数据库与存储（对应 `airdrop-tracker`、数据落盘）

- [Supabase](https://supabase.com) — 开源 Firebase 替代，认证 + 实时数据库 + 对象存储免费层。
- [Neon](https://neon.com) — Serverless Postgres，永久免费：100 项目、每项目 1GB Postgres 存储（总计 20GB）、10 个分支 / 项目、每项目每月 100 CU-hours，闲置自动缩容到 0（[官方定价](https://neon.com/pricing) 2026-12-29 核验）。
- [Turso](https://turso.tech/) — 边缘 SQLite，永久免费：5GB 总存储 / 100 数据库 / 每月 5 亿行读 + 1000 万行写 + 3GB 同步（[官方定价](https://turso.tech/pricing) 2026-12-29 核验）。
- [Upstash](https://upstash.com/) — Serverless Redis，每月 50 万命令，256MB。
- [Tigris](https://www.tigrisdata.com/) — S3 兼容对象存储，**零出网费**，5GB + 每月 1 万写 / 10 万读，无需信用卡。
- [Pinata IPFS](https://pinata.cloud) — 1GB IPFS 存储 + API。
- [4EVERLAND](https://www.4everland.org/) — 6GB IPFS + 300MB Arweave 存储，S3 兼容。
- [Backblaze B2](https://www.backblaze.com/b2/) — 10GB 对象存储，永久免费。
- [CockroachDB Cloud](https://www.cockroachlabs.com/pricing/) — 每月 5000 万 RUs + 10GiB 存储。

## 六、常用开发刚需

- **截图 / 渲染**：[Screenshot Scout](https://screenshotscout.com/) 每月 200 张永久免费；[screenshotmachine.com](https://www.screenshotmachine.com/) 每月 100 张；[Geekflare API](https://geekflare.com/api/) 每月 500 积分（可做 DNS 查询、TLS 扫描、网页截图）。
- **CORS 代理**：[cors.dev](https://cors.dev/) — 免注册免 Key，GET/HEAD 请求，每 IP 每分钟 600 次，无月度配额。
- **数据抓取转 Markdown（适合做 RAG）**：[Firecrawl](https://www.firecrawl.dev/) 每月 1000 积分、免信用卡；[URLpipe](https://urlpipe.dev) 每月 1000 积分；[microlink.io](https://microlink.io/) 每天 50 次。
- **IP 地理定位**：[ipapi](https://ipapi.co/) 每月 3 万次免注册；[IPinfo](https://ipinfo.io/) 每月 5 万；[DB-IP](https://db-ip.com/api/free) 每 IP 每天 1000 次。
- **汇率 / 加密价格**：[UniRateAPI](https://unirateapi.com) — 590+ 法币与加密货币汇率，**免费无限调用**。
- **手机号验证**：[veriphone](https://veriphone.io/) 每月 1000 次；[numverify](https://numverify.com/) 每月 100 次。
- **iOS 免 Mac 打包**：[CodeMagic](https://codemagic.io/) 每月 500 分钟 + Mac Mini 实例；[FlutLab](https://flutlab.io/) 在线 Flutter IDE 可构建 iOS。
- **密码学 / 时间**：[TimeLogic API](https://timelogicapi.com) 每月 1 万次带签名 JSON 时间；[timezone.io](https://www.timezone.io/docs/worldtimeapi) 免 Key、60 次/分钟。

## 维护说明

本文件是**精选子集**，不是全量镜像。上游全量清单 1400+ 条，请直接看 [free-for.dev](https://free-for.dev/) 或上游仓库。
发现某条失效或额度变化，欢迎提 Issue；只更新表述，不新增夸大承诺。
