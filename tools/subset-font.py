"""按 web/ 下页面实际用到的字符，裁剪出站点自托管的中文字体。

页面文案改动后重新运行，否则新出现的汉字会落回系统字体：

    conda run -n agent-env python tools/subset-font.py

依赖 fonttools 和 brotli。原始字体首次运行时下载到 ref/fonts/（不进 Git）。
"""

from pathlib import Path
import re
import urllib.request

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
SOURCE_URL = "https://github.com/google/fonts/raw/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf"
SOURCE = ROOT / "ref" / "fonts" / "NotoSansSC-VF.ttf"
OUTPUT = WEB / "assets" / "fonts" / "noto-sans-sc-subset.woff2"
# 样式表只用到 400–700，裁掉两端字重能再小一截
WEIGHTS = (400, 700)


def page_text() -> str:
    chunks = []
    for page in sorted(WEB.glob("*.html")):
        html = page.read_text(encoding="utf-8")
        html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
        chunks.append(html)
    return "".join(chunks)


def main() -> None:
    if not SOURCE.exists():
        SOURCE.parent.mkdir(parents=True, exist_ok=True)
        print(f"下载 {SOURCE_URL}")
        urllib.request.urlretrieve(SOURCE_URL, SOURCE)

    ascii_printable = "".join(chr(c) for c in range(0x20, 0x7F))
    chars = set(ascii_printable) | {c for c in page_text() if ord(c) > 0x7F}

    font = TTFont(SOURCE)

    options = subset.Options()
    options.hinting = False
    options.desubroutinize = True
    options.name_IDs = ["*"]
    options.notdef_outline = True
    subsetter = subset.Subsetter(options)
    subsetter.populate(text="".join(sorted(chars)))
    subsetter.subset(font)

    font = instancer.instantiateVariableFont(font, {"wght": WEIGHTS})

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    font.flavor = "woff2"
    font.save(OUTPUT)
    print(f"{len(chars)} 个字符 -> {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
