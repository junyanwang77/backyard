# 小院（My Backyard）

**自己需要，自己创造，慢慢生长。**

小院是一个长期经营的个人数字空间，用来收藏、展示和分享自己亲手创造、自己需要、自己喜爱的产品、工具、知识与作品。

- 正式地址为 [junyanwang77.com](https://junyanwang77.com/)，`www.junyanwang77.com` 跳转到根域名。
- 第一个正式作品是[每日 AI 要闻](https://news.junyanwang77.com/)，目前已有独立站点。
- V0.2 本地开发完成，最终视觉评审通过，首版视觉设计已冻结。AGY 独立审计已完成，本轮指定问题的处理与验收见[路线图](docs/ROADMAP.md)。
- 首次发布版本为 V0.2，源码位于公开 GitHub 仓库。上线进展见[路线图](docs/ROADMAP.md)。

## 本地预览

在仓库根目录运行以下命令，再打开 [http://localhost:8765/](http://localhost:8765/)。按 `Ctrl+C` 停止预览。

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

如果 `8765` 已被占用，将命令和地址的端口一起改为 `8766`。

## 发布网站

发布后通过[正式地址](https://junyanwang77.com/)验收，也可从[默认项目地址](https://junyanwang77.github.io/backyard/)访问。更新 `site/` 后，按[质量标准](docs/QUALITY.md)本地预览和审查发布目录，再提交并推送到 `main`。[部署工作流](.github/workflows/deploy.yml)会自动检查并上传 `site/`。在 [Actions](https://github.com/junyanwang77/backyard/actions/workflows/deploy.yml) 打开对应提交的运行，确认部署成功，再复查线上页面和资源。

手动发布当前版本时，在该工作流页面选择 **Run workflow**，分支选 `main`。回退时，用 `git revert` 为有问题的网站提交创建回退提交，或从最近通过线上验收的提交恢复 `site/` 并提交。预览后正常推送，再核对本次运行和线上内容。

## 添加作品

在 [site/index.html](site/index.html) 的作品区（`works-grid`）按阅读顺序添加 `article.card`。复用作品标题、说明和 `status`，作品真实可用后再加 `work-link`。已有作品独立运行，添加入口只需改首页。需要调整权重时，可选 `card--wide` 或 `card--featured`；现有主题可直接复用。新主题确有需要时，在 [styles.css](site/assets/css/styles.css) 中用 CSS 自定义属性设置颜色并检查对比度。插画按需放入 `site/assets/images/`。具体状态和交互见[设计规范](docs/DESIGN.md)。

## 项目文档

| 文档 | 内容 |
| --- | --- |
| [愿景](docs/VISION.md) | 小院的定位、经营原则与边界 |
| [设计](docs/DESIGN.md) | 首版的信息结构、视觉、公开范围与交互基线 |
| [架构](docs/ARCHITECTURE.md) | 方案比较、发布边界与扩展路径 |
| [路线图](docs/ROADMAP.md) | 各阶段的交付物、评审决定与完成条件 |
| [质量](docs/QUALITY.md) | 可执行的验收标准与发布检查 |
| [协作规范](AGENTS.md) | 人与 AI 在本仓库的长期工作约定 |

## 添加成长手记

手记用 Python 3.10+ 标准库生成，照片派生使用本机 `cwebp`，访客直接读取静态 HTML。获准公开的文章稿放在 `content/notes/<文章短名>/`，包含 `article.md` 和 `note.json`。目录名使用小写英文字母、数字和连字符，并成为阅读页地址。获准公开的图片放在 `site/notes/<文章短名>/images/`。元数据示例：

```json
{
  "title": "手记标题",
  "date": "2025-12",
  "series": "年度回顾",
  "description": "用于页面摘要的简短说明",
  "images": { "cover.jpg": [1080, 720] }
}
```

日期也可填写 `YYYY-MM-DD`。可选的 `source_url` 用 HTTPS 地址标注原文出处，`source_name` 指定链接名称。用 `##` 标记会进入目录的章节，`###` 标记子标题。图片以独占一行的 `![图片说明](images/cover.jpg)` 引用。支持段落、平级列表、引语、粗体、斜体、代码、HTTP(S) 链接、页内链接、管道表格和单段脚注。首页显示日期最新的三篇，索引按系列归组，阅读页提供同系列相邻篇入口。

将待审稿放在已忽略的 `.local-tests/notes/` 中，待审图片放在各篇目录下的 `images/`。索引根据 `--source` 指定的文章集合生成。预览时，在仓库根目录运行：

```sh
mkdir -p .local-tests/preview
cp -R site/. .local-tests/preview/
python3 -B scripts/build_notes.py --source .local-tests/notes --site .local-tests/preview
python3 -m http.server 8765 --bind 127.0.0.1 --directory .local-tests/preview
```

使用 [本地手记预览](http://127.0.0.1:8765/notes/) 检查页面。在新目录生成可获得干净的预览副本。获准公开后，将文章和图片移入上述正式目录，生成完整的静态站点：

```sh
python3 -B scripts/build_notes.py --source content/notes --site site
```

审查生成的静态文件与图片。如果删除或改名，审查时同时移除旧稿对应的输出目录。部署工作流直接使用生成后的文件。


### 手记照片

保留获准公开的原图，在元数据的 `images` 中填写原始宽高，并在 Markdown 中引用原图文件名。构建机需要本地的 `cwebp`。生成器为 JPEG、PNG 按需生成 640px 和 1080px WebP，小图保留原始宽度。派生文件位于各篇 `images/optimized/`，保留 ICC 色彩配置，原图也作为浏览器回退。访客和 Pages 直接使用生成的静态产物。

默认按需加载照片。《2025年终总结》经弱网对照后使用 `"image_loading": "first-eager"`，首图提前请求，其余照片按需加载。确有需要且测试通过的精简图文可选 `"image_loading": "eager"`。提前加载的图片使用低请求优先级。生成后审查原图、派生图和生成页面。移除或改名照片时，同步审查旧图及对应派生目录。

## 维护小院近况

近况以读者可感知的价值为收录依据。工程变更与内部管理能力留在项目记录中。 [近况收录原则](docs/DESIGN.md#小院近况的内容取舍)

小院近况在 V0.4.3 上线，对应路线图功能 V0.3.4。正式归档位于 [小院近况](https://junyanwang77.com/updates/)。在 [content/updates.md](content/updates.md) 维护主人已确认的记录。每条以「## YYYY-MM-DD · 分类 · 标题」开头，下一段用一行写简短说明。日期也可填写「YYYY-MM」。分类使用「里程碑」「功能更新」「体验优化」「内容更新」「设计探索」「作品进展」之一。按日期倒序展示，同日条目沿用文件中的顺序。

更新源文件后在仓库根目录运行以下命令，同步生成首页最近五条和 [/updates/](site/updates/index.html) 完整归档。

```sh
python3 -B scripts/build_updates.py --source content/updates.md --site site
```

提交前检查源文与两个生成页面的差异。待审近况留在 Git 忽略的本地预览目录，主人确认后进入公开内容源。

## 维护网页分享信息

小院首页的分享字段维护在 `site/index.html` 的 `<head>` 中，两套生成器更新首页正文中的标记区。手记索引、文章和近况归档的分享字段由 [共用模板](scripts/templates/page.html) 输出。各页的 `og:url` 和 canonical 使用自己的正式地址，文章路径由短名生成。页面共用 [植物封面](site/assets/images/share-garden.png)，更换封面时同步核对首页和共用模板的图片地址及尺寸。

上线后从手机微信的网页右上角菜单向文件传输助手转发，记录实际消息样式并核对打开地址。微信内的卡片显示以客户端实测为准。

## 维护小院访问统计

首页和共用页面模板在正文末尾加载同一个 [统计入口](site/assets/js/analytics.js)。成长手记和近况沿用现有生成命令。统计入口仅在 `https://junyanwang77.com` 加载 Cloudflare 脚本，通常的本地预览和 GitHub 默认项目网址不会上报。更换站点标识时在此文件修改 `siteToken`，核对 Cloudflare 后台所选站点与正式根域。片段里的 site token 是公开采集标识，后台凭据留在 Cloudflare 账号。

[访问统计与隐私](site/privacy/index.html) 独立于统计采集，现有页面以 `rel="privacy-policy"` 标注其地址。上线后从正式域用手机浏览器和微信实测，记录脚本加载、上报与后台显示。

主人登录 [Cloudflare Web Analytics](https://dash.cloudflare.com/?to=/:account/web-analytics)，选择 `junyanwang77.com`，试运行时将区间设为发布当天至今。用 Page views、Visits 和 Path 看访问趋势及热门页面，用 Referer 和 Device type 查看来源和设备，用 Core Web Vitals 观察性能。来访次数按进入页面的来源计算，不能当作去重人数。试运行的检查项见 [Phase B 验收报告](docs/ANALYTICS_PHASE_B.md)。

如需停止采集，将 `siteToken` 设为空字符串并按授权发布。缓存仍可能短时使用旧文件。需要彻底撤下时，在首页和共用模板移除统计脚本引用，重生成手记和近况，再核对正式域没有 Cloudflare 脚本加载或统计请求。停止采集后同步更新公开隐私说明。若需要立即在服务端停止接收，可由主人在 Cloudflare 后台核对并移除对应 Web Analytics 站点。
