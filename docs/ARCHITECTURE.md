# 技术架构

## 首版选型

由 `backyard` 仓库维护面向公众的小院入口。已确认首版采用语义化 HTML5、原生 CSS、CSS Grid 组织 Bento Grid，并按需用 Flexbox 处理局部布局。V0.2 使用系统字体、原创本地 SVG 和原生链接，无 JavaScript、前端框架、构建系统、后端、登录、第三方资源或跟踪脚本。首版使用 GitHub Actions 将 `site/` 发布到 GitHub Pages 项目站点。正式域名 `junyanwang77.com` 的接入安排在独立阶段。[GitHub Pages 概览](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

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
- 正式域名 `junyanwang77.com` 用于 `backyard` 项目站点。已确认同时启用 `www.junyanwang77.com` 并跳转至根域名，相关配置在后续阶段执行。避免将小院域名挂在账户级用户站点上，因为该设置可影响同一账户下其他项目站点的默认域名。[GitHub Pages 自定义域名说明](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)
- 获得上线授权后，记录现有 DNS 和访问基线，先在 GitHub 验证域名归属并绑定到 `backyard`，再在阿里云按 GitHub 当时的指引添加记录。避免泛域名解析，待证书就绪后启用并核验强制 HTTPS。上线后回访每日 AI 要闻原地址。[GitHub Pages 自定义域名配置](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)

## 演进与迁移

新增少量作品时，先扩充入口与说明。出现重复模板、批量内容更新或统一索引需求后，再评估将内容整理为 Markdown 与少量元数据，并以静态生成器复用布局。独立作品如需后端或单独域名，由作品自行决定技术与发布方式，小院维护其入口即可。

迁移托管时，保留公开 URL 和路径，在新环境预览并检查链接与 HTTPS，然后切换 DNS。已有 URL 若必须调整，优先保留原路径或安排跳转。上线前记录可恢复的站点版本和 DNS 变更前的记录，以便回退。验收项目见[质量标准](QUALITY.md)。
