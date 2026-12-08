# 技术架构

## 首版选型

由 `backyard` 仓库维护面向公众的小院入口。已确认首版采用语义化 HTML5、原生 CSS、CSS Grid 组织 Bento Grid，并按需用 Flexbox 处理局部布局。V0.2 使用系统字体、原创本地 SVG 和原生链接，无 JavaScript、前端框架、构建系统、后端、登录、第三方资源或跟踪脚本。首版使用 GitHub Actions 将 `site/` 发布到 GitHub Pages 项目站点，现使用正式域名 `junyanwang77.com`。[GitHub Pages 概览](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

V0.2 本地开发、最终视觉评审及 AGY 独立审计已完成。首版视觉设计已冻结，指定审计问题的处理与各上线阶段进展见[路线图](ROADMAP.md)。V0.2 是首发版本，`backyard` 采用公开仓库。

这个组合适合首版的一页内容与一个外链。源码便于直接阅读，开发无需引入构建依赖或维护服务器。站点文件可复制到其他静态托管平台，自有域名可随托管迁移继续使用。随着页面增多，公共布局和链接会出现手工同步成本。GitHub Pages 也只能提供静态文件，仓库可见性、账户方案及站点是否公开需要分别确认。[GitHub Pages 发布来源](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 方案比较

| 方案 | 优势 | 成本与采用条件 |
| --- | --- | --- |
| 原生静态站点 + GitHub Pages | 开发与托管简单，部署产物通用，适合少量页面。 | 公共布局和内容列表靠手工维护。发布文件需要与协作文档隔离。首版已选定。 |
| 静态生成器 + 静态托管，以 Eleventy 为例 | 用 Markdown、模板和集合维护重复的作品页或文章，仍可输出可迁移的静态文件。 | 需要维护运行时、依赖和构建流程。等多个页面共享模板、出现反复同步或列表自动生成需求时再评估。 |
| 静态站点 + 其他静态托管 | 输出可以直接迁移，可按访问表现和运维需求选择服务。 | 需要重新评估账号、配额、DNS、证书和发布流程。GitHub Pages 的可用性、访问表现或发布约束无法满足实际需求时再评估。 |
| 带后端的应用 | 可支持身份验证、跨设备同步与服务端密钥。 | 需要持续维护服务、权限、数据与备份。等具体作品确实需要这些能力时优先给该作品单独评估。 |

参考 [Eleventy 官方文档](https://www.11ty.dev/docs/)。

## 仓库与发布边界

- `main` 维护源码及协作文档，`site/` 集中存放网站公开文件，仓库根目录和 `docs/` 存放协作文档。测试截图、临时文件与调试产物留在 `site/` 外。公开仓库中的文档与历史依然可被访问，公开仓库与站点产物均需审查。
- `.gitignore` 只限定 Git 的文件范围。正式发布流程须独立检查实际上传的 `site/` 文件清单，排除系统垃圾文件、测试产物与缓存。
- Pages 发布来源为 GitHub Actions。[部署工作流](../.github/workflows/deploy.yml)在 `main` 推送或手动运行时，通过 GitHub 托管 runner 检查静态文件，直接上传 `site/`，并串行部署到 `github-pages` 环境。自动检查覆盖首页、本地资源引用、文件清单、异常路径、链接和常见凭据特征。公开范围和素材元数据仍需人工审查。日常发布与回退见 [README](../README.md)。[GitHub Actions 发布说明](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- 默认项目地址会带 `/backyard/` 前缀，正式域名位于根路径。站内链接和静态资源按可在两种路径下使用的方式组织，首版优先使用相对路径并分别验证。

## 作品与域名

- 「每日 AI 要闻」通过其[现有公开地址](https://junyanwang77.github.io/daily-ai-news/)接入。小院只维护作品介绍与访问链接，各站独立发布，首页无需请求作品站点取得数据。
- 正式域名 `junyanwang77.com` 用于 `backyard` 项目站点。2026-12-08 的公开 HTTP 检查确认 `www`、默认项目地址及根域名 HTTP 请求跳转到正式 HTTPS 地址。按项目绑定域名，账户级用户站点的域名设置会影响同一账户下其他项目站点的默认域名。[GitHub Pages 自定义域名说明](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)

## 演进与迁移

新增少量作品时，先扩充入口与说明。出现重复模板、批量内容更新或统一索引需求后，再评估将内容整理为 Markdown 与少量元数据，并以静态生成器复用布局。独立作品如需后端或单独域名，由作品自行决定技术与发布方式，小院维护其入口即可。

迁移托管时，保留公开 URL 和路径，在新环境预览并检查链接与 HTTPS，然后切换 DNS。已有 URL 若必须调整，优先保留原路径或安排跳转。上线前记录可恢复的站点版本和 DNS 变更前的记录，以便回退。验收项目见[质量标准](QUALITY.md)。

## 日报候选方案的共同基线

两项方案可独立实施，依各自范围另行授权。日报仓库负责生成、复核和发布，小院通过公开链接接入。日报公开发布脚本保留首页、最新一期别名、往期列表及按年月归档的逐期页面。2026-12-08 单一网络的公开 HTTPS 检查中，日报现有入口、最新页、往期列表与两期带查询参数的归档返回 200，现有地址的 `latest.json` 返回 404，候选子域名未完成 TLS 握手。日报后台的 Pages 发布来源、账号验证状态和权威 DNS 记录仍待实施前确认。[日报公开仓库](https://github.com/junyanwang77/daily-ai-news) · [公开发布脚本](https://github.com/junyanwang77/daily-ai-news/blob/main/publish.sh)

## 候选方案一：每日 AI 要闻独立子域名

推荐在日报项目自己的 GitHub Pages 仓库设置绑定 `news.junyanwang77.com`。实施前记录两站线上版本、Pages 设置、现有 DNS 记录及 TTL，核对历史链接样本。确认账户已验证适用域名，必要时按 GitHub 提示加验证 TXT。先在日报仓库配置 Pages 域名，再在 DNS 增加精确的 `news` CNAME，目标为 `junyanwang77.github.io`，DNS 目标只写主机名。检查同名记录冲突，保持根域与 `www` 的现有配置，避免泛域名解析。证书签发后开启强制 HTTPS，若已有 CAA 记录则检查签发授权。[域名验证](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages) · [子域名和 HTTPS 配置](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site#configuring-a-subdomain) · [CAA 排查](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/troubleshooting-custom-domains-and-github-pages#https-errors)

| 项目 | 建议、风险与验收 |
| --- | --- |
| 旧链接兼容 | 依托 Pages 项目地址的跳转，实测旧首页、`archive.html`、最新别名、不同月份的归档和静态资源。候选映射将 `/daily-ai-news/` 前缀转换为新域根路径，其余路径、查询参数与页面内锚点须可用。核对最终 200、同一期内容、无循环和无错误跳到首页。小院默认项目地址的跳转只提供先例，旧域名跳转由平台控制。 |
| 日报生成与发布 | 保持现有生成、复核和归档责任。只读盘点发布脚本、模板、任务配置与已生成链接，找出硬编码旧主机名、`/daily-ai-news/` 前缀、canonical 和分享地址。优先维持相对路径，必要时集中设置公开基址。若按分支发布，保留 Pages 写入发布分支的 `CNAME` 文件，发布端同步配置提交。若使用自定义 Actions，按仓库 Pages 设置绑定域名。 |
| 上线验收 | 用多个解析环境验证 DNS、证书、HTTP 到 HTTPS、资源无混合内容及上述旧地址兼容。检查小院根域、`www` 和首页日报入口。观察下一期按正常流程发布，核对首页、最新别名和可分享的归档指向同一期。待新地址和旧链接验收通过，再更新小院入口和适用的分享元数据。 |
| 回退 | 若跳转、证书或正常出刊失败，暂停更新小院链接。按记录先撤回或恢复 `news` 的 DNS，待旧解析缓存消退后移除日报 Pages 域名绑定，保持域名归属验证。确认日报旧入口、深链接和下一期发布恢复后，将已更新的小院入口恢复至旧地址。若新域名已对外传播，评估保留可控的路径级跳转，记录 DNS 与 301 缓存可能延迟恢复。 |

## 候选方案二：首页展示日报最新一期

推荐由日报发布一个公开的 `latest.json`，小院在现有日报卡片内异步展示一行期次信息和深链接。发布域可先沿用现有 Pages 地址，后续按已验收的日报地址调整读取位置。V1 候选格式如下，示例路径使用相对于 JSON 所在目录的逐期归档地址。

```json
{
  "version": 1,
  "date": "2026-12-08",
  "title": "每日 AI 要闻 · 2026 年 12 月 8 日",
  "path": "archive/2026-12/daily-ai-briefing-2026-12-08-mobile.html"
}
```

- **数据契约**。四个字段必填。`version` 为数字 `1`，`date` 为北京时间的实际期次日期，格式为 `YYYY-MM-DD`，`title` 为非空纯文本，建议不超过 80 字，`path` 为同一期的稳定归档相对路径。按 JSON 最终响应地址解析路径，限制 HTTPS、显式允许的日报主机和归档路径格式，核对路径年月与日期字段。以文本写入页面。建议 UTF-8 `application/json`、响应体上限 2 KiB。
- **发布一致性**。由同一份已通过日报复核的期次数据生成最新别名、归档与 JSON，作为同一次发布的产物。部署前检查 JSON 指向的文件存在且期次相符，串行发布，旧任务补跑可补档但不覆盖更新的当前期次。同一期重试可重发，同日期更正保留归档地址。部署后核验线上 JSON 和它指向的同一期正文。若发布链路无法同时切换，先发布且验证归档，再更新指针。CDN 仍可能短时返回旧 JSON，稳定的逐期地址应继续可读。回退时使用上一份已验收且目标仍可访问的指针。
- **跨域与缓存**。浏览器对域名不同的首页和日报执行跨域读取规则，包括根域与 `news` 子域。部署后用真实 GET 核对最终地址、CORS 响应头及重定向链。现有日报页面样本返回 `Access-Control-Allow-Origin: *` 和 `max-age=600`，未来 JSON 仍需单独验收。优先使用不带凭据的简单 GET 和平台缓存，记录实际可接受的更新延迟。若托管无法满足跨域要求，维持通用链接，或另行评估小院发布时抓取同源静态快照，后者需要明确刷新节奏与失败处理。[MDN 跨域资源共享](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
- **降级与首页性能**。原生「阅读每日要闻」入口随首个 HTML 可用。增强请求延后到主要内容可用后，每次访问最多一次，建议约 2 秒超时，失败时保留通用入口。超时、非 200、解析失败、字段或链接异常、未来日期，以及距北京时间当日超过两个自然日的旧期次，均隐藏增强信息。期次仅占卡片内一行，预留行高或用等高内容切换，避免推移首屏入口与布局跳动。缓存延迟和过期阈值在试用时按日报实际节奏复核。
- **验收**。模拟新一期、补发旧期、发布失败、缓存未刷新、断网、超时、404、跨域失败、非法 JSON、错误主机、过期与禁用 JavaScript。分别核对期次、归档及通用入口。用移动慢网对照 V0.2，确认 390×844 CSS 像素首屏的要闻入口仍可见，更窄视口布局可用，异步更新不移动主要操作，不增加渲染阻塞请求。停用增强后仅使用原有公开入口，小院可独立发布。
