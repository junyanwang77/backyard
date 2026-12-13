# V0.5.0 轻量访问统计 · Phase A 评审报告

调查日期为 2026-12-13。状态为待主人评审。本报告是实施提案。

## 1. 基线与建议

小院沿用 V0.4.6 正式发布提交 `6bb53eccabdf545230c1e97301cd52c229658d7e`。标准静态分享信息优化验收通过。主人在手机微信实测，网页能直接正常打开，右上角转发仍显示纯网址。原生图文卡片作为已知限制归档，微信分享专项已结项。[小院正式验收](QUALITY.md#v046-正式验收结果) · [Pages 部署记录](https://github.com/junyanwang77/backyard/actions/runs/49105988411)

**建议先用 Cloudflare Web Analytics 免费手动接入试点小院，验证国内及微信样本后，再单独决定日报接入。** 两站可继续使用现有 DNS、GitHub Pages 和正式网址。方案无需服务器或订阅付费服务。当前最大的不确定性是中国大陆、微信内置浏览器、拦截器等条件下，多少访问能实际完成上报。日报还涉及独立的冻结与发布审计。[Cloudflare 产品说明](https://developers.cloudflare.com/web-analytics/about/) · [手动接入](https://developers.cloudflare.com/web-analytics/get-started/#sites-not-proxied-through-cloudflare)

## 2. 产品需求

主人从一个私有后台分别查看两站，回答五个问题。过去一周和一月的访问趋势如何，访客主要阅读哪些页面，从哪些站点进入，用哪类设备访问，哪些页面在真实访问中加载慢或交互不稳。首版使用 Cloudflare 自带后台，首页或文章继续按原有样式阅读，统计数字只在后台查看。保持两站分开，暂以自然周和过去 30 天为常用视图。正式复盘应记录日期区间、时区和过滤条件，便于复核。

覆盖小院首页、成长手记索引、全部文章和近况归档。日报覆盖后续各期的首页、最新手机版和带日期的手机版归档，建议同时覆盖由同一发布流程产出的归档索引。历史日报保留原发布字节，覆盖从独立接入验收后开始。Markdown、PDF、图片和 `latest.json` 的直接请求不在浏览器页面统计范围内。

验收以可确认的页面信号、可解释的口径和业务回归为准。将统计当作**可观测的浏览器访问趋势**，遇到数据缺失时区分未观测与实际为零。无需访客级记录、跨站识别、点击埋点或前台计数器。

## 3. 技术选型与官方证据

| 问题 | 调查结果 |
| --- | --- |
| 价格与额度 | Web Analytics 免费。非代理站点的官方限额是每账号 10 个，FAQ 称其为软限制。两站占用两个名额。规则只面向代理站点，Free 的规则额度为 0，手动接入用页面是否包含片段来控制覆盖。公开产品限额页未列每月事件或 PV 上限，不能据此承诺无限用量或 SLA。 [产品说明](https://developers.cloudflare.com/web-analytics/about/) · [产品限额](https://developers.cloudflare.com/web-analytics/limits/) · [FAQ](https://developers.cloudflare.com/web-analytics/faq/) |
| 接入与分站 | 后台建立 `junyanwang77.com` 与 `news.junyanwang77.com` 两个站点，分别使用各自的公开 site token。HTML 正文照常从 GitHub Pages 返回。浏览器随后从 `static.cloudflareinsights.com` 加载脚本，向 `https://cloudflareinsights.com/cdn-cgi/rum` 上报。后台可按 Site 和 Host 筛选。Cloudflare 的接收校验使用 hostname 后缀匹配，根域 token 可能接受子域事件，须在产物和后台都检查站点与 Host 对应关系。 [手动接入](https://developers.cloudflare.com/web-analytics/get-started/) · [数据采集](https://developers.cloudflare.com/web-analytics/data-metrics/data-origin-and-collection/) · [维度](https://developers.cloudflare.com/web-analytics/data-metrics/dimensions/) · [FAQ](https://developers.cloudflare.com/web-analytics/faq/) |
| 保留、延迟与采样 | 后台可查询过去六个月。收到的 beacon 入库阶段不采样，原始数据保留七天，此后长期存储聚合到约原始数据量的 10%。看板和 GraphQL 查询还会根据数据量和过滤条件动态采样，官方范围为 0.0001% 至 100%。约 10% 是存储数据量，不能作为 PV 换算系数。首次数据显示可能需几分钟，未查到固定延迟 SLA。 [FAQ](https://developers.cloudflare.com/web-analytics/faq/) · [接入说明](https://developers.cloudflare.com/web-analytics/get-started/) |
| 备选 | Umami Cloud Hobby 官方提供每月 10 万事件、六个月保留，但仅一个网站，无法直接满足同一账号两站独立配置。现阶段只试 Cloudflare。若国内或微信漏报使结果失去产品价值，暂停扩展，重新评估有国内实测证据且符合免费、免服务器约束的方案。 [Umami 官方价格](https://umami.is/pricing) |

### 指标与读数

| 指标 | 本项目口径 |
| --- | --- |
| Page views | 官方定义为成功返回 HTML 的页面浏览。在手动接入中，页面还须实际执行 beacon 并成功上报。回访和重新加载可能产生新浏览，浏览器缓存命中也可能有数据。用 PV 看趋势、热门路径及设备分布。 |
| Visits | 官方以来源为外部网站或直接链接的页面浏览定义一次进入，根据请求来源和主机名区分。例：从外部打开小院首页，再进入手记，在两个页面均成功上报且来源可见时，通常对应 1 次 Visits、2 次 Page views。这个口径不提供去重人数、30 分钟会话或跨站用户数。 |
| Path / Host | 同一站点内按 Host 和 Path 看热门页。日报的最新手机版和日期归档都是独立 URL，按路径各自保留。阅读单期结果时可同时参考两个入口及当天时间窗，避免把常驻的最新页路径长期归给某一期。 |
| Referer | 后台可看来源主机。微信、私聊、邮件或浏览器隐私策略可能省略来源，这类访问可能落入直接或未知。缺少来源时不推断渠道。官方目前不支持 UTM 与自定义事件。 |
| Device type | 使用后台桌面、手机、平板等分类。结合浏览器和系统筛选，微信来源与终端环境以实测记录为准。 |
| 性能 | 看页面加载时间及 Core Web Vitals。LCP 表示主要内容呈现速度，INP 表示交互响应，CLS 表示意外布局移动。按页面、设备和日期看趋势，结合样本数解读。Vitals 在页面变为隐藏时上报，INP 还需要发生交互。 |

[高阶指标](https://developers.cloudflare.com/web-analytics/data-metrics/high-level-metrics/) · [维度与导航类型](https://developers.cloudflare.com/web-analytics/data-metrics/dimensions/) · [FAQ](https://developers.cloudflare.com/web-analytics/faq/) · [核心网页指标](https://developers.cloudflare.com/web-analytics/data-metrics/core-web-vitals/) · [上报时机](https://developers.cloudflare.com/web-analytics/data-metrics/data-origin-and-collection/)

## 4. 隐私、安全与性能

- **数据最小化。** Cloudflare 说明脚本不使用 Cookie 或浏览器本地存储，也不跨站识别个人。实际 beacon 可包含页面来源以及性能、导航相关信息。Cloudflare 在处理 HTTP 请求时接收源 IP，并称在接入数据中心丢弃，核心数据库和日志不保存该 IP。数据可能跨地区处理。FAQ 说明当前不记录查询字符串，仍应在试点中抽查实际请求数据，避免页面路径、标题或来源携带敏感信息。产品文档另说明免费客户的自动 RUM 默认排除欧洲经济区、英国和瑞士流量。手动接入时应核对本账号的实际设置。上线前由主人确认第三方处理和公开隐私说明。 [Beacon 字段和隐私](https://developers.cloudflare.com/web-analytics/get-started/rum-beacon/) · [FAQ](https://developers.cloudflare.com/web-analytics/faq/)
- **账号和 token。** 主人使用自己的 Cloudflare 账号看后台，启用双因素认证并安全保存恢复码。HTML 里的 site token 是官方片段自带的公开采集标识，可以纳入公开 GitHub 仓库。账号管理和读取数据需要相应授权，密码、API token、恢复码均留在账号控制范围。公开标识也意味着需观察异常采集和错误归属，按 Host 过滤并保留停用方案。 [站点 API 与 site token](https://developers.cloudflare.com/api/rum/site-info/methods/create/) · [两步验证](https://developers.cloudflare.com/fundamentals/user-profiles/2fa/)
- **脚本及失败影响。** 手动片段加在 `</body>` 前，采用官方模块片段并检查异步加载。页面内容、导航和日报日期继续走现有逻辑。请求失败会损失统计样本。弱网下第三方下载依然可能占用带宽或推迟整个页面的 load 事件，故检查首屏可读时间、交互和图片加载。Cloudflare 的手动片段目前不能稳定固定版本或使用 SRI，第三方脚本变更属于剩余风险。后续若站点启用 CSP，只为这两个必要地址增加对应规则。 [手动接入](https://developers.cloudflare.com/web-analytics/get-started/) · [SRI 与 CSP](https://developers.cloudflare.com/web-analytics/faq/) · [脚本加载语义](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)
- **大陆和微信。** Cloudflare 全球网络与单独的中国网络产品存在服务范围差异。未找到这两个 Beacon 域名在中国大陆各运营商或手机微信稳定可用的官方保证。两个域名分别测，站点能打开、脚本能下载、请求能提交、后台能归入正确站点是四项独立证据。广告拦截、JS 禁用、过早退出或数据上报被限均可能漏计。Phase A 没有注册或发送采集请求，实际覆盖率及主人从国内登录后台的体验待试点验证。 [中国网络说明](https://developers.cloudflare.com/china-network/) · [网络路由说明](https://developers.cloudflare.com/support/troubleshooting/general-troubleshooting/geographic-traffic-routing/) · [Beacon 拦截说明](https://developers.cloudflare.com/web-analytics/faq/)

## 5. 两站接入架构

### 小院

首页由 `site/index.html` 维护，补一份正式域片段。手记索引、每篇文章及近况归档经 `scripts/site_page.py` 和共用 `scripts/templates/page.html` 输出同一片段。两套现有生成器只更新首页正文标记区，保留首页片段。建议用现有生成机制提供一个启停参数或配置，让本地草稿默认关闭采集，正式生成显式启用。再以浏览器 hostname 精确匹配正式根域，把本地预览、GitHub 默认项目地址和测试域排除在正式数据外。每页最多一个脚本实例，生成时无需调用 Cloudflare。验收重生成两次、未来文章样稿、禁用开关和所有正式页标签。 [正文模板](../scripts/templates/page.html) · [手记生成器](../scripts/build_notes.py) · [近况生成器](../scripts/build_updates.py)

### 日报

只读核对了日报当前运行记录、人工发布手册、AR-04 部署源码快照、私有人工发布工具与 AR-03 生产冻结清单。当前生产冻结的 51 个文件逐一核对一致，包含 `source/make_html.py`。V3.2.1 人工恢复基线的冻结清单也包含该渲染器。实际自动交接与发布尚未取得真实全自动出刊验收，12 月 13 日已上线的是人工审定恢复刊。未将离线回放等同于真实运行结果。 [小院架构中的日报边界](ARCHITECTURE.md#v031-日报独立子域名) · [12 月 13 日正式日报部署](https://github.com/junyanwang77/daily-ai-news/actions/runs/49054432185)

- **页面如何持续产出。** AR-04 从正式 Git 基线读取首页和归档索引，更新刊期、入口、窗口和归档条目。人工路径仍须为每期交付同名页面，单次修改无法保证后续两个路径都保留。AR-04 用冻结的渲染器重建手机页，并要求渲染结果与隔离稿仅有允许的刊头差异。最新手机版和本期归档手机版使用同一份 HTML。把脚本插进生产模板会涉及冻结版本，单改正式首页也覆盖不到未来的手机版。
- **七文件边界。** 每期包含 `index.html`、`archive.html`、最新 Markdown、最新手机版、本期日期归档 Markdown、本期日期归档手机版和 `latest.json`。人工工具从经审核的六文件输入派生第七个文件，并核对路径白名单、ZIP、文件 SHA-256、批准清单、最新与归档副本字节、Pages 运行和线上哈希。自动路径还绑定冻结及工具版本、授权范围和有效期。独立 JS 文件也会涉及白名单，因此复用 HTML 中的官方片段更合适。
- **后续方案。** 优先评审在发布侧对原始 HTML 完成既有冻结渲染和结构比对后、生成最终交付包和批准哈希前，加一个确定性的页面处理步骤。对首页、归档索引和本期手机 HTML 应用同一个日报片段并严格限定变更。对同一期只生成一份带统计的移动 HTML，再一字节不差地写入最新和日期归档。重新生成最终 ZIP、清单、证据与线上哈希校验，审计能够由已验证原稿重建最终字节，移除唯一的授权统计片段后与原验证 HTML 相等。原冻结源码可保留，但需要对自动发布准备及人工普通、恢复路径的工具或输入证据合同做独立版本审计。现有人工工具在准备七文件时保留获准六文件原字节，不能把该步骤当成插入点使用。
- **若发布侧方案无法保留门禁。** 暂缓日报。若改走生产模板，应另行批准新冻结版本，并对 AR-03、AR-04、V3.2.1 人工恢复路径重新建立一致的冻结与验证证据。独立审计需覆盖两种证据来源、禁止重复片段、原稿内容、七文件白名单、最新和归档同字节、失败恢复及旧归档保护。自动发布的新工具 SHA 和授权策略须由主人另行审批，现有预授权不能推定覆盖新版本。

## 6. 分阶段实施与验收提案

1. **Phase A 评审。** 主人确认产品指标、统计覆盖解释、第三方脚本与隐私取舍，以及小院先行的范围。
2. **Phase B 小院试点。** 获批后，由主人登录 Cloudflare，先创建小院非代理站点，再在隔离环境检查模板输出与故障降级。另经批准发布小院，记录硬刷新及缓存复访、本地预览排除、后台上线起点。保持日报发布链独立。
3. **Phase C 日报独立变更。** 小院实测能提供有用信号后，另行批准日报跨项目设计、版本与独立审计。用正常稿和恢复稿离线回放，通过后由主人另行批准一次真实出刊核验。自动链按既有授权机制独立复核。其间继续沿用已经批准的出刊方式，已有线上期次保留原样。

国内和微信验收同时检查**访问与统计两条路径**：

| 场景 | 记录及通过条件 |
| --- | --- |
| 网络与终端矩阵 | 大陆 Wi-Fi 和蜂窝网络各测，条件允许时覆盖不同运营商。至少选一台 iPhone 和一台 Android，分别用外部浏览器和微信内置浏览器。微信从聊天链接点击进入，另外检查链接仍直达。记录时间、网络、系统、微信版本、路径、失败环节，不含个人身份。 |
| 成功上报 | 依次从首页进手记、再进具体文章，并直接打开近况。通过可用的网络日志核对脚本下载及真实浏览器 Beacon POST；手机日志不可用时，用选定路径、测试时间窗和后台对应 Host 佐证。分别记录打开页面与离开页面后的上报，检查 PV、Visits、设备、来源及性能。后台几分钟后复查，若缺数保留记录并在次日复核。小样本验证归属和主要流程，无法估计整体覆盖率。 |
| 失败与弱网 | 分别阻断脚本、阻断上报、限速和禁用 JS，检查正文和导航、日报原生入口、手记照片、近况入口及小院分享元数据。日报日期沿用既有容错。对照 V0.4.6 记录桌面和手机首屏可读时间、布局、请求及异常。如果主要用户路径稳定漏报或出现可见体验退化，暂停推广。 |
| 日报出刊 | Phase C 验收正式首页、归档索引、最新手机页和新一期归档手机页的脚本及 Host。核对最新与日期归档 HTML 字节一致、七文件线上哈希、旧档完整性、`latest.json` 与小院日期显示。 |

## 7. 回退与停止使用

- **小院。** 关闭正式生成中的采集并移除首页和共用模板的片段，重生成后发布小院。检查四类页面、未来文章产物和浏览器网络，确认无需连接两处统计地址。DNS、托管、V0.4.6 封面和分享字段沿用现有配置。
- **日报。** 若在推送前发现问题，丢弃未获准包，从最近已验收的工具、配置和基线按原门禁重新准备。若上线后停止采集，先由主人停止对应 Cloudflare 站点接收，再经独立审批去掉后续发布侧注入。对已发布且带片段的期次建立路径清单，只有需要停止浏览器加载脚本时才另案审批移除。保留已经发布的新期次及其原始回执，通过审定的修订验证字节与正式网址，避免把日报整站回退到旧期。
- **第三方站点。** 手动接入时，以移除页面片段停止浏览器请求。需要立即阻断旧页面继续写入，先核对后台可用的站点操作，必要时由主人删除对应 Web Analytics 站点并复验。删除前由主人决定是否保存汇总读数。公开文档未说明删除后各副本的立即清除时点，不承诺即时清除。 [停用入口](https://developers.cloudflare.com/speed/observatory/faq/) · [删除站点接口](https://developers.cloudflare.com/api/rum/site-info/methods/delete/)

## 8. 需要主人亲自操作的事项

- 审批 Phase B 试点范围、公开隐私说明以及第三方脚本风险。获批后登录或创建个人 Cloudflare 账号，验证邮箱、启用双因素认证、保存恢复码。创建小院非代理统计站点并将官方片段交给实施人员，只交付公开 site token。日报站点留到该阶段获批后创建。
- 从常用国内网络登录私有后台，确认看板中的两类趋势区间、热门页、来源和性能是否足以支持自己的判断。配合完成至少一轮本人手机微信访问并记录后台到账结果。
- 日报接入、审计和正式出刊由主人分别批准。是否删除统计站点、保留汇总或回溯清理历史页面，也由主人决定。

Phase A 交付仅为本报告。日报检查为只读，未执行生产、发布、站点注册或数据上报。
