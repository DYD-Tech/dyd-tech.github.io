DYD Tech

懂一点实验室官网（dydlab.com）。纯静态页面，站点文件在 `web/`，由 GitHub Actions 发布到 GitHub Pages。开发记录见 `doc/开发日志/`。

## 字体

页面使用自托管的 Noto Sans SC 子集 `web/assets/fonts/noto-sans-sc-subset.woff2`，只包含 `web/*.html` 里实际出现的字符（SIL OFL 1.1，许可证在同目录 `OFL.txt`）。

改动页面文案后要重新裁剪，否则新出现的字会落回系统字体：

```powershell
C:\Users\YD\miniconda3\condabin\conda.bat run -n agent-env python tools/subset-font.py
```

脚本依赖 `fonttools` 和 `brotli`。首次运行会把原始字体下载到 `ref/fonts/`，这个目录不进 Git。
