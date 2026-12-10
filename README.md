DYD Tech

懂一点实验室官网（dydlab.com）。纯静态页面，站点文件在 `web/`，由 GitHub Actions 发布到 GitHub Pages。开发记录见 `doc/开发日志/`。

## 搜索引擎站点地图

- `web/sitemap.xml` 是产品总表，收录主域名、子域名和自有 Pages 站点的公开网址。验证所有权后，在 Google Search Console 单独提交 `https://dydlab.com/sitemap.xml`。主域名的网域资源覆盖其子域名，保留 `pages.dev` 地址的站点分别验证。
- `web/sitemap-dydlab.xml` 收录主域名及其子域名，在 Google Search Console 的 dydlab.com 网域资源中提交。
- `web/sitemap-main.xml` 只收录主机 `dydlab.com` 下的网址，由 `web/robots.txt` 声明。
- 产品换域名时，一并更新首页链接、站点地图和产品页的规范地址，并在旧地址设置永久重定向。

[Google 跨站地图提交指南](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#how-to-cross-submit-sitemaps-for-multiple-sites)


## 字体

页面使用自托管的 Noto Sans SC 子集 `web/assets/fonts/noto-sans-sc-subset.woff2`，只包含 `web/*.html` 里实际出现的字符（SIL OFL 1.1，许可证在同目录 `OFL.txt`）。

改动页面文案后要重新裁剪，否则新出现的字会落回系统字体：

```powershell
C:\Users\YD\miniconda3\condabin\conda.bat run -n agent-env python tools/subset-font.py
```

脚本依赖 `fonttools` 和 `brotli`。首次运行会把原始字体下载到 `ref/fonts/`，这个目录不进 Git。
