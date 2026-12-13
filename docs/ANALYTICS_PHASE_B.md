# V0.5.0 轻量访问统计 · Phase B 本地验收报告

本地实施与验收已完成，主人已授权正式上线。对照基线为 V0.4.6 正式发布提交 `6bb53ec`。

## 配置核对

主人确认采集片段来自 Cloudflare Web Analytics 的 `junyanwang77.com` 站点。实施前对照官方手动接入文档与 API 片段示例，核对了脚本 URL、模块类型、`data-cf-beacon` 的 JSON 结构及站点标识格式。本地使用主人提供的原值。独立复核 Cloudflare 账号下的 hostname 和 site token 对应关系需要有权限的后台会话，本轮的站点归属依据为主人的后台确认。 [手动接入](https://developers.cloudflare.com/web-analytics/get-started/) · [站点配置 API](https://developers.cloudflare.com/api/rum/site-info/methods/get/)

## 实施范围

- 首页和共用模板各引用一次静态统计入口。手记索引、各篇文章及近况归档通过现有生成器继承。入口精确匹配 `https://junyanwang77.com` 后才异步加载官方采集脚本。设为空站点标识可停用。
- 新增独立的公开隐私说明页，说明统计用途、处理的数据与脚本被拦截后的行为。现有页面用 `rel="privacy-policy"` 标注地址，以保留原版面。隐私页自身不加载统计。 [隐私说明](../site/privacy/index.html) · [维护与回退](../README.md#维护小院访问统计)

## 本地验证

| 项目 | 结果 |
| --- | --- |
| 页面和生成机制 | 四页各有一个统计入口，静态资源和隐私路径在正式域、本地根路径和 GitHub 项目前缀下均解析正确。两套生成器按两种顺序重跑，产物逐字节一致。新增样稿文章自动继承。现有 Pages 检查通过，候选发布目录共 27 个文件。 |
| 正常加载 | Chrome 使用保存的官方脚本响应，在模拟的正式 HTTPS 根域上验证四页各加载一次。浏览器发出的统计 POST 及站点标识在本地截获核对。 |
| 故障降级 | 分别拦截官方脚本、让模拟上报返回 HTTP 503、阻断首页本地统计入口。对应场景的网页仍可阅读。首页日报日期和阅读链接、手记入口、五张照片的加载及近况列表按既有行为工作。 |
| 视觉对照 | Chrome 在 1440、390 和 320 像素宽度下，四页阻断官方脚本后的完整截图与 V0.4.6 逐像素一致。原有版面、样式、图片和分享字段继续沿用。 |
| 域名和停用 | 本地预览、GitHub 默认项目网址、日报子域、根域非默认端口、隐私页以及停用配置均无 Cloudflare 脚本请求或上报。 |

测试使用本地网络拦截与模拟日报数据。所有统计 POST 都由本地测试处理，Cloudflare 后台没有接收测试流量。上线获批后，仍需用正式域和手机实测国内网络、微信内访问、后台到账及站点归属。

## 上线前性能与隐私对照

Chrome 159 关闭缓存。对照使用最终候选的同一份页面和日报样本，只切换统计入口。交替测量，每组预热后各取五次中位数。接入组加载实际官方脚本副本，测试为脚本响应额外加入 150 ms 延迟，上报在本地截获。下表单位为毫秒。

| 页面和视口 | 首次内容绘制，接入前 → 接入后 | load 完成，接入前 → 接入后 |
| --- | --- | --- |
| 首页 1440 px | 48 → 44 | 29 → 197 |
| 手记索引 1440 px | 40 → 40 | 10 → 189 |
| 手记文章 1440 px | 44 → 44 | 31 → 196 |
| 近况 1440 px | 36 → 40 | 10 → 191 |
| 首页 390 px | 44 → 44 | 30 → 200 |
| 手记索引 390 px | 40 → 40 | 21 → 179 |
| 手记文章 390 px | 44 → 48 | 31 → 197 |
| 近况 390 px | 40 → 40 | 25 → 194 |

首屏绘制中位数波动为 ±4 ms，DOM 就绪中位数未变慢。浏览器的完整 load 事件延后 158–181 ms。这个结果反映受控延迟下的行为，真实网络性能待试运行。截获的页面浏览载荷包含页面地址、单次加载标识、首屏与导航计时等字段，测试中未出现 Cookie 请求头或浏览器本地存储写入。来源字段和源 IP 的处理按供应商说明记录于公开隐私页。 [Cloudflare 数据采集说明](https://developers.cloudflare.com/web-analytics/get-started/rum-beacon/)

## 七天试运行

随 Phase B 发布应用近况收录原则，首页最近五条与完整归档重新从同一源文件生成。V0.4.6 的技术成果、版本记录和验收文档照常保留。统计接入属于内部管理能力。 [近况收录原则](DESIGN.md#小院近况的内容取舍)

试运行从 Pages 成功部署时起连续七天。登录 Cloudflare Web Analytics，选择 `junyanwang77.com`，按 Host 核对归属，固定时间区间和时区。先查看 Page views、Visits、热门路径、来源和设备，再查看 Core Web Vitals。国内浏览器和手机微信需要分别核对脚本请求、后台显示及原有网页体验。样本不足时继续记录，后台空白或来源缺失不等于无人访问。 [看板筛选](https://developers.cloudflare.com/web-analytics/configuration-options/filters/) · [指标口径](https://developers.cloudflare.com/web-analytics/data-metrics/high-level-metrics/) · [Core Web Vitals](https://developers.cloudflare.com/web-analytics/data-metrics/core-web-vitals/)
