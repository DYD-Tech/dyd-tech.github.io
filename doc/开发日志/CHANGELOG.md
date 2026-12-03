# 开发日志

## 2026-11-18

- 站点文件整体移入 `web/`：`index.html`、`404.html`、`assets/`、`CNAME` 用 `git mv` 移动，保留历史。页面内资源均为相对路径，移动后本地静态服务器验证首页、404 页、样式和图标均返回 200。
- 新增 `.github/workflows/deploy-pages.yml`，通过 GitHub Actions 把 `web/` 作为发布根目录部署到 GitHub Pages。原因：Pages 的分支来源模式只支持仓库根目录或 `docs/`，指定 `web/` 需要改用 Actions 发布。
- 部署切换尚未完成：需在仓库 Settings → Pages 把 Build and deployment 的 Source 改为 GitHub Actions，再提交推送触发首次发布。自定义域名依赖 Pages 设置中的现有配置，本次未能通过 API 核实，切换后需复查 dydlab.com 是否仍正常解析。
- 同日安装了 agent-rules-and-skills 全部 5 个模块（中文版，项目范围）：规则在 `.agent-rules/agent-rules-and-skills/`，技能在 `.agents/skills/`，入口为 `AGENTS.md` 受管区块，来源与哈希见 `agent-rules-and-skills.lock.json`。Qoder Desktop 已实测原生发现技能并读取入口；仓库审计工具校验 clean。