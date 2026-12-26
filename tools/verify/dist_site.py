"""ビルドの結果の、ページの構成の検査（`dist.py` から呼ぶ。標準ライブラリだけ。FR-048・FR-049・TC-076・TC-077）。

失敗は、断るパスの集合で返す（値・中身は出さない）。検査:
- 決まった 6 ページのほかの `.html` がない（下の階層も含む）
- 6 ページのどれにも `<nav>` があり、中のリンクの並びが `index → architecture → development → metrics → developer → updates`
  で、リンク先と文字の組の並びが全ページの全 `<nav>` で同じ（基準はいちばん多い並び。同数なら `index.html` の並び）
- `index.html` と `developer.html` で、`title`・`description`・`og:title`・`og:description`・`og:url` が空でなく同じなら両方
  （`og:image` は全ページ共通の背景の画像でよい。[assumed] OQ-008）
- 本文（`<main>`）に、Overview から `developer.html`、Developer から `architecture.html`・`development.html`・`index.html` へのリンクがある
"""
import os
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

PAGES = ("index.html", "architecture.html", "development.html", "metrics.html", "developer.html", "updates.html")
SHARED_KEYS = ("title", "description", "og:title", "og:description", "og:url")
MAIN_LINKS = {
    "index.html": ("developer.html",),
    "developer.html": ("architecture.html", "development.html", "index.html"),
}


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.navs = []
        self.main_hrefs = []
        self.values = {}
        self._nav = 0
        self._main = 0
        self._link = None
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self._in_title = True
            self.values.setdefault("title", "")
        elif tag == "meta":
            key = d.get("property") or d.get("name")
            if key and key not in self.values:
                self.values[key] = d.get("content", "")
        elif tag == "nav":
            self._nav += 1
            if self._nav == 1:
                self.navs.append([])
        elif tag == "main":
            self._main += 1
        elif tag == "a":
            href = d.get("href", "")
            if self._main:
                self.main_hrefs.append(href)
            if self._nav:
                self._link = [href, ""]

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "nav" and self._nav:
            self._nav -= 1
        elif tag == "main" and self._main:
            self._main -= 1
        elif tag == "a" and self._link is not None:
            self.navs[-1].append((self._link[0], self._link[1].strip()))
            self._link = None

    def handle_data(self, data):
        if self._in_title:
            self.values["title"] += data
        if self._link is not None:
            self._link[1] += data


def _parse(path):
    page = _Page()
    page.feed(path.read_text(encoding="utf-8", errors="replace"))
    page.close()
    return page


def check(root):
    """断るパス（文字列）の集合。"""
    root = Path(root)
    failed = set()
    for dirpath, _dirnames, filenames in os.walk(root):
        for f in filenames:
            p = Path(dirpath) / f
            if p.suffix.lower() == ".html" and p.relative_to(root).as_posix() not in PAGES:
                failed.add(str(p))
    pages = {}
    for name in PAGES:
        p = root / name
        if os.path.islink(p) or not p.is_file():
            continue  # 無い・記号リンクは dist.py が断る
        try:
            pages[name] = _parse(p)
        except (OSError, ValueError):
            failed.add(str(p))
    order = [n for n in PAGES]
    counts = Counter(tuple(nav) for page in pages.values() for nav in page.navs)
    base = None
    if counts:
        top = max(counts.values())
        first = tuple(pages["index.html"].navs[0]) if "index.html" in pages and pages["index.html"].navs else None
        base = first if first is not None and counts.get(first) == top else max(counts, key=lambda k: counts[k])
    for name, page in pages.items():
        if not page.navs:
            failed.add(str(root / name))
        for nav in page.navs:
            if [h for h, _ in nav] != order or tuple(nav) != base:
                failed.add(str(root / name))
        if any(h not in page.main_hrefs for h in MAIN_LINKS.get(name, ())):
            failed.add(str(root / name))
    a, b = pages.get("index.html"), pages.get("developer.html")
    if a and b:
        for key in SHARED_KEYS:
            va, vb = a.values.get(key, "").strip(), b.values.get(key, "").strip()
            if va and va == vb:
                failed.update((str(root / "index.html"), str(root / "developer.html")))
    return failed
