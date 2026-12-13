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

- 「每日 AI 要闻」通过其[正式公开地址](https://news.junyanwang77.com/)接入。各站独立发布，V0.3.2 通过可选的公开元数据展示日期。作品介绍与阅读入口由小院的 HTML 提供。
- 正式域名 `junyanwang77.com` 用于 `backyard` 项目站点。2026-12-08 的公开 HTTP 检查确认 `www`、默认项目地址及根域名 HTTP 请求跳转到正式 HTTPS 地址。按项目绑定域名，账户级用户站点的域名设置会影响同一账户下其他项目站点的默认域名。[GitHub Pages 自定义域名说明](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)

## 演进与迁移

新增少量作品时，先扩充入口与说明。出现重复模板、批量内容更新或统一索引需求后，再评估将内容整理为 Markdown 与少量元数据，并以静态生成器复用布局。独立作品如需后端或单独域名，由作品自行决定技术与发布方式，小院维护其入口即可。

迁移托管时，保留公开 URL 和路径，在新环境预览并检查链接与 HTTPS，然后切换 DNS。已有 URL 若必须调整，优先保留原路径或安排跳转。上线前记录可恢复的站点版本和 DNS 变更前的记录，以便回退。验收项目见[质量标准](QUALITY.md)。

## V0.5.0 小院轻量访问统计

Phase B 通过静态 HTML 与共用异步模块手动接入 Cloudflare Web Analytics。正式 HTTPS 根域上的首页、手记和近况加载本地统计入口，由浏览器向 Cloudflare 请求官方脚本并上报。站点源文件与发布托管继续沿用 GitHub Pages。统计结果由主人在 Cloudflare 后台查看。代码中的 site token 是公开站点标识。页面渲染和原有功能独立运行，维护与停用见 [README](../README.md#维护小院访问统计)。

正式部署完成后进入七天试运行。真实采集、后台归属和手机微信表现以试运行证据验收。日报统计接入属于 Phase C，需另行授权。 [Phase A 评审](ANALYTICS_PHASE_A.md) · [Phase B 验收](ANALYTICS_PHASE_B.md)

## V0.3.1 日报独立子域名

2026-12-11，旧址首份真实七文件出刊及新域迁移验收通过，最终切换随 V0.4.5 发布。日报正式地址为 [news.junyanwang77.com](https://news.junyanwang77.com/)，小院和日报继续独立部署。旧项目地址由 GitHub Pages 跳转至新域 HTTPS，保留深链接及查询参数。新域名下首次真实七文件出刊待下一期验收。以下保留迁移调查、执行顺序与回退方案。

### 依赖调查

| 对象 | 2026-12-10 基线与迁移影响 |
| --- | --- |
| 日报公开仓库 `8e5adf3` | Pages 从 `main` 根目录分支发布，已强制 HTTPS，自定义域名和根 `CNAME` 尚未设置。首页、手机页、往期索引和归档使用相对链接，`latest.json` 的 `path` 相对于 JSON 所在目录。公开 README 的阅读和归档链接需切换。未发现 RSS、canonical 或 `og:url`，本次维持现有内容和分享方式。 |
| 小院 `86fe4be` | Actions 发布 `site/`。`site/index.html` 的阅读入口和 `site/assets/js/latest-issue.js` 的日期请求使用日报旧址。当前脚本拒绝重定向并校验响应 URL，旧 JSON 一旦开始跳转，旧脚本会隐藏日期。两站保持独立部署，卡片布局、样式和插图沿用 V0.4.4。 |
| 独立发布工具与生产入口 | 正常稿和人工恢复稿共用七文件正式发布入口，工具版本以日报权威发布手册为准。获准版本已支持 `--pages-base https://news.junyanwang77.com/`，可校验 Pages 源、根 `CNAME`、HTTPS、精确跳转、CORS 与线上哈希。生产入口仍只生成隔离草稿，旧调度继续停用。51 个生产冻结文件全部通过哈希复核。 |

隔离检查覆盖 333 个公开内容文件，其中 328 个为历史归档。分别按旧站 `/daily-ai-news/` 和新站根路径解析，165 个站内引用均命中原文件，其中 162 个带查询参数。Chrome 在 1440、390 和 320 像素视口验证日期直连前后的卡片位置与尺寸一致。两种证据来源的新域验收已通过工具模拟。新域证书、GitHub 实际跳转和线上 CORS 留待正式切换验证。[日报基线](https://github.com/junyanwang77/daily-ai-news/commit/8e5adf3696c3f03a11e5e8b6ff9de92583ae8f71)

### DNS 与 Pages

调查时 `news` 在两个公网解析器均返回 `NXDOMAIN`。权威服务器为 `dns1.hichina.com` 和 `dns2.hichina.com`。根域指向 GitHub Pages，`www` 指向 `junyanwang77.github.io`，根域未查到 CAA。GitHub Pages API 显示根域已验证，验证 TXT 存在。根域验证覆盖同一账户的一级子域，切换前在 GitHub 账号 Settings → Pages 复核状态并保留现有验证 TXT。实施前重新记录现有解析、TTL、两站 Pages 设置和线上提交。[GitHub 域名验证](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)

先在日报公开仓库 Settings → Pages 的 Custom domain 保存 `news.junyanwang77.com`，保留 `main` 根目录发布。GitHub 分支发布会在源分支根目录写入 `CNAME`，值为 `news.junyanwang77.com`。核对该文件与单独的配置提交，之后的七文件出刊沿用这一基线。小院使用的自定义 Actions 发布由仓库设置管理域名，Actions 忽略仓库中的 `CNAME`。[GitHub 子域名配置](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site#configuring-a-subdomain)

主人随后在阿里云「云解析 DNS → 公网权威解析 → `junyanwang77.com` → 解析设置」添加以下记录。检查 `news` 同名记录是否冲突，保留 `@`、`www` 和验证 TXT，避免通配符解析。解析通过且证书签发后启用 Enforce HTTPS。[阿里云添加记录](https://help.aliyun.com/zh/dns/pubz-add-parsing-record) · [GitHub HTTPS 排查](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/troubleshooting-custom-domains-and-github-pages#https-errors)

| 记录类型 | 主机记录 | 解析请求来源 | 记录值 | TTL |
| --- | --- | --- | --- | --- |
| CNAME | `news` | 默认 | `junyanwang77.github.io` | 600 秒 |

### 分阶段切换

1. 取得旧址首份真实 `published_verified` 七文件回执，核对工具版本、批准清单、日报提交和对应 Pages 运行。已经推送待复验的期次先用原回执完成 `--verify-only`。在两期之间切换，避免 `CNAME` 配置提交改变仍在验证的出刊基线。
2. 先上线小院双地址过渡脚本，阅读入口继续使用旧址。日期请求限时直连两个固定的 HTTPS `latest.json` 地址，分别保留 `redirect: 'error'`、响应 URL、媒体类型、体积、期次和相对归档路径校验，并沿用无凭据请求。任一地址提供有效数据即可显示日期，两边均失败时隐藏日期，阅读入口仍可使用。为脚本更新缓存版本，并给旧页面和脚本缓存留出收敛时间。配置生效与新证书可用之间可能出现两端暂时均不可读的窗口。
3. 按上节顺序配置日报 Pages 和阿里云解析。校验配置提交的 Pages 部署成功，再按[线上验收](QUALITY.md#v031-日报子域名线上验收)验证新旧站点。旧地址由 GitHub Pages 负责跳转，例如 `/daily-ai-news/archive/…?t=…` 应跳到新域的 `/archive/…?t=…`。保留历史正文、归档文件和相对链接。
4. 线上验收通过后，将小院阅读入口和日期请求切至新址，更新日报公开 README、小院 README 的作品入口，以及日报权威发布手册。后续七文件出刊各步骤使用同一获准工具与 `--pages-base https://news.junyanwang77.com/`。迁移前已准备、尚未推送的交付包，须以实时基线重新生成、批准并预检。`CNAME` 作为站点配置留在基线中。

### 安全回退

证书、旧深链接、CORS 或七文件哈希任一项失败时，暂停推广新址和新一期正式出刊。小院保留或恢复指向旧址的阅读入口与双地址过渡脚本。先撤销新增的 `news` CNAME，确认 DNS 缓存收敛后移除日报 Pages 自定义域，核对 `main` 根目录的日报 `CNAME` 已移除。保留根域验证 TXT、根域与 `www` 的既有配置，以及已经上线的正文、归档和元数据。

复验旧址 HTTPS、深链接、日期显示和七文件哈希后，按当前 `main` 基线恢复工具的默认旧基址，重新批准及预检待发布的包。DNS 和已缓存的 301 可能延迟恢复。此前已分享的新域链接会受回退影响，恢复过程以旧址实测为准。

## V0.3.2 日报最新一期

日报正式域名提供 `latest.json`。版本 `1` 使用 `version`、`date`、`title` 和 `path`。`date` 为北京时间期次的 `YYYY-MM-DD`，`title` 为不超过 80 字的纯文本，`path` 为同一期相对于 JSON 目录的逐期手机归档路径。初始数据取自 2026-12-09 正式提交 `3e2516f`，该期的六文件已与线上 SHA-256 逐项复核。

- 私有发布工具从通过原有验证的六文件交付包派生七文件包，待主人批准新清单。七文件经同一白名单、哈希校验和 Pages 部署上线。现有历史归档、正式域名和生产流程沿用原规则。旧期出刊包经过当前期次推进检查，已推送但尚待验收的同一期可复验。
- 小院首页使用版本化脚本 URL，直接请求 `https://news.junyanwang77.com/latest.json`。请求不带凭据，拒绝跳转，校验响应 URL、HTTP 200、JSON 类型、2 KiB 大小上限、版本、真实日历日期、标题和相对归档路径。2 秒时限覆盖响应头和响应体。超过两个北京时间自然日的旧期次及未来日期保持隐藏。迁移期间的双地址日期请求已退役。
- 页面日期显示在卡片状态行。断网、跨域失败、数据无效或禁用 JavaScript 时，原生入口继续直接打开日报首页。线上还需复查正式 `latest.json` 的 CORS、缓存与七文件哈希。
- 发布依次验收私有工具版本、日报初始数据部署、小院页面部署。日期界面可通过恢复上一版小院静态资源回退。需要回退数据时，恢复与线上最新日报正文匹配的元数据，或暂时移除数据文件。保留原有已发布日报和历史归档。

## V0.4.1 手记生成

`scripts/build_notes.py` 以 Python 标准库将 `content/notes/` 的 Markdown 和元数据生成为首页手记列表、系列索引及独立阅读页。生成的 HTML 和主人确认公开的图片位于 `site/`，内容页沿用相对路径。浏览器和部署直接使用静态文件。待审草稿、研究资料和测试产物留在独立的 Git 忽略目录。目录结构、Markdown 支持范围和生成操作见 [README](../README.md#添加成长手记)。
