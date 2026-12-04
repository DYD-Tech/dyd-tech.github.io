# 开发日志

## 2026-12-04

- 首页顶栏恢复原有字号和胶囊尺寸。顶栏保持单行，随窗口变窄逐步收起入口，432 像素及以下左侧保留品牌，右侧只显示「全部产品」。「联系我们」跳至首页的联络区。
- 本地 Chrome 验证了断点两侧的布局、最窄档的可见入口、菜单操作和联络区跳转。

## 2026-12-03

- 重排首页顶栏，加入三个应用的直达入口和「全部产品」菜单。菜单按应用、网站、游戏、工具、开发工具分组，宽屏五列、窄屏双列。superlight-cms 先以纯文本展示。
- 本地 Chrome 核对了导航链接和分组，在 320、390、641、771、1440 像素宽度检查布局，并查看亮色桌面和暗色窄屏截图。验证了鼠标、模拟触屏、键盘和点击外部关闭，以及极轻浏览器链接发起的导航请求。

## 2026-11-18

- 站点文件整体移入 `web/`：`index.html`、`404.html`、`assets/`、`CNAME` 用 `git mv` 移动，保留历史。页面内资源均为相对路径，移动后本地静态服务器验证首页、404 页、样式和图标均返回 200。
- 新增 `.github/workflows/deploy-pages.yml`，通过 GitHub Actions 把 `web/` 作为发布根目录部署到 GitHub Pages。原因：Pages 的分支来源模式只支持仓库根目录或 `docs/`，指定 `web/` 需要改用 Actions 发布。
- 部署切换尚未完成：需在仓库 Settings → Pages 把 Build and deployment 的 Source 改为 GitHub Actions，再提交推送触发首次发布。自定义域名依赖 Pages 设置中的现有配置，本次未能通过 API 核实，切换后需复查 dydlab.com 是否仍正常解析。
- 同日安装了 agent-rules-and-skills 全部 5 个模块（中文版，项目范围）：规则在 `.agent-rules/agent-rules-and-skills/`，技能在 `.agents/skills/`，入口为 `AGENTS.md` 受管区块，来源与哈希见 `agent-rules-and-skills.lock.json`。Qoder Desktop 已实测原生发现技能并读取入口；仓库审计工具校验 clean。