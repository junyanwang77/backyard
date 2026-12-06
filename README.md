# 小院（My Backyard）

**自己需要，自己创造，慢慢生长。**

小院是一个长期经营的个人数字空间，用来收藏、展示和分享自己亲手创造、自己需要、自己喜爱的产品、工具、知识与作品。

- 正式域名为 `junyanwang77.com`，上线阶段将配置 `www.junyanwang77.com` 跳转到根域名。DNS 尚未配置。
- 第一个正式作品是[每日 AI 要闻](https://junyanwang77.github.io/daily-ai-news/)，目前已有独立站点。
- V0.2 本地开发完成，最终视觉评审通过，首版视觉设计已冻结。AGY 独立审计已完成，本轮指定问题的处理与验收见[路线图](docs/ROADMAP.md)。
- 首次发布版本为 V0.2，源码位于公开 GitHub 仓库。上线进展见[路线图](docs/ROADMAP.md)。

## 本地预览

在仓库根目录运行以下命令，再打开 [http://localhost:8765/](http://localhost:8765/)。按 `Ctrl+C` 停止预览。

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

如果 `8765` 已被占用，将命令和地址的端口一起改为 `8766`。

## 发布网站

默认项目地址为 [junyanwang77.github.io/backyard/](https://junyanwang77.github.io/backyard/)。更新 `site/` 后，按[质量标准](docs/QUALITY.md)本地预览和审查发布目录，再提交并推送到 `main`。[部署工作流](.github/workflows/deploy.yml)会自动检查并上传 `site/`。在 [Actions](https://github.com/junyanwang77/backyard/actions/workflows/deploy.yml) 打开对应提交的运行，确认部署成功，再复查线上页面和资源。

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
