"""ビルドの結果の検査（`--dist`。標準ライブラリだけ。`.ai/api.md` 3.2・`.ai/security.md` S-14）。

`DENY_LIST_FILE` は読まない。失敗の行は `<dist>/<相対パス>: $: dist`（1 ファイル 1 行。値は出さない）。
検査:
- 必須のファイル（6 ページと `style.css`）が空でない
- 置いてよい種類だけ（`.html`・`.css`・`.jpg`・`.png`・`.svg`。記号リンクは不可）
- `.html`・`.css`・`.svg` に、スクリプト・`on…=` の属性・`javascript:`・外への読み込み（絶対 URL の `src` など・
  `<link>` の `href`・`@import`・絶対 URL の `url(`）・`<iframe`/`<object`/`<embed`/`<base`・内部への接続先（C4 の規則）がない
- 全ページのタイトル・説明・OGP（`og:title`・`og:description`・`og:url`・`og:image`）があり、`og:url` と `og:image` は
  同じホストの `https://`、`og:image` は `og:url` のフォルダの下の `.jpg`/`.png`（`..` なし）
- 各ページの `og:image` が指すファイル（そのページのフォルダの下の名前）が普通のファイルである
  （ない・ディレクトリ・記号リンクは失敗。同じ画像は 1 行。TC-041・G-060）
- `<form`・`<input` がない（`<script` と同じ。TC-076）
- 名前に `admin`・`login` を含むファイル・フォルダ、`api` のフォルダがない（PS-190・TC-092）
- ページの構成: 6 ページのほかの `.html` がない・ナビゲーションが全ページで同じ 6 項目・Overview と Developer の値が固有で
  本文のリンクがそろう（`dist_site.py`。TC-076・TC-077）
- 全ページが同じ `style.css` を 1 つだけ読み、`<style>` がなく、「最近の更新」の帯（`class` に `rail`）が同じ中身
  （基準はいちばん多い並び。同数なら `index.html`）で並ぶ（TC-088）
"""
import os
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

from tools.verify import dist_site
from tools.verify.rules_c4_c6 import find_c4

REQUIRED = ("index.html", "development.html", "metrics.html", "architecture.html", "developer.html", "updates.html", "style.css")
ALLOWED_SUFFIXES = (".html", ".css", ".jpg", ".png", ".svg")
TEXT_SUFFIXES = (".html", ".css", ".svg")
OGP_FIELDS = ("og:title", "og:description", "og:url", "og:image")

_ABSOLUTE = re.compile(r"^\s*(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
_LOAD_ATTRS = ("src", "srcset", "poster", "data", "action", "formaction")
_FORBIDDEN_TAGS = re.compile(r"<\s*(?:script|iframe|object|embed|base|form|input)\b", re.IGNORECASE)
_JS_URL = re.compile(r"javascript\s*:", re.IGNORECASE)
_IMPORT = re.compile(r"@import", re.IGNORECASE)
_CSS_URL = re.compile(r"url\(\s*['\"]?\s*(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
_HTTPS_URL = re.compile(r"^https://(?P<host>[A-Za-z0-9][A-Za-z0-9.-]*)(?::(?P<port>\d{1,5}))?(?P<path>/[A-Za-z0-9._~/%+-]*)?$")
_ADMIN_NAME = re.compile(r"admin|login", re.IGNORECASE)  # [assumed] 管理・ログインの名前
FORBIDDEN_DIRS = ("api",)  # [assumed] 公開サイトに置かないフォルダ名
_IMAGE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.(?:jpg|png)$")


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.bad = False
        self.title = ""
        self.meta = {}
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = [(k.lower(), v or "") for k, v in attrs]
        for k, v in attrs:
            if k.startswith("on"):
                self.bad = True
            if k in _LOAD_ATTRS and any(_ABSOLUTE.match(piece) for piece in v.split(",")):
                self.bad = True
            if k in ("href", "xlink:href") and tag in ("link", "image", "use") and _ABSOLUTE.match(v):
                self.bad = True
        if tag == "title":
            self._in_title = True
        if tag == "meta":
            d = dict(attrs)
            key = d.get("property") or d.get("name")
            if key and key not in self.meta:
                self.meta[key] = d.get("content", "")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def _text_bad(text):
    if _FORBIDDEN_TAGS.search(text) or _JS_URL.search(text) or _IMPORT.search(text) or _CSS_URL.search(text):
        return True
    return bool(find_c4(text))


def _og_image_name(scan):
    """`og:image` の名前（`og:url` のフォルダから見た名前）。形が悪いときは None。"""
    if not scan.title.strip():
        return None
    if not scan.meta.get("description", "").strip():
        return None
    if any(not scan.meta.get(k, "").strip() for k in OGP_FIELDS):
        return None
    url, image = _HTTPS_URL.match(scan.meta["og:url"].strip()), _HTTPS_URL.match(scan.meta["og:image"].strip())
    if not url or not image or url.group("host").lower() != image.group("host").lower() or url.group("port") != image.group("port"):
        return None
    url_path, image_path = url.group("path") or "/", image.group("path") or "/"
    folder = url_path[: url_path.rfind("/") + 1]
    if ".." in image_path or not image_path.startswith(folder):
        return None
    name = image_path[len(folder):]
    return name if _IMAGE_NAME.match(name) else None


def _ogp_bad(scan):
    return _og_image_name(scan) is None


def _og_image_path(page):
    """HTML のページの `og:image` が指すファイルの場所。形が悪いとき・読めないときは None（形の失敗は別に出る）。"""
    scan = _Scan()
    scan.feed(page.read_text(encoding="utf-8", errors="replace"))
    scan.close()
    name = _og_image_name(scan)
    return None if name is None else page.parent / name


def _file_bad(path):
    suffix = path.suffix.lower()
    if os.path.islink(path) or suffix not in ALLOWED_SUFFIXES:
        return True
    if suffix not in TEXT_SUFFIXES:
        return False
    text = path.read_text(encoding="utf-8", errors="replace")
    if _text_bad(text):
        return True
    if suffix == ".css":
        return False
    scan = _Scan()
    scan.feed(text)
    scan.close()
    if scan.bad:
        return True
    return suffix == ".html" and _ogp_bad(scan)


_VOID = frozenset(("area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"))
BAND_TITLE = "最近の更新"


class _Shared(HTMLParser):
    """全ページで同じであるべきもの: 読む CSS・`<style>` の有無・「最近の更新」の帯（TC-088）。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sheets = []
        self.style = False
        self.bands = []  # 帯ごとの中の並び（タグ・属性・空でない文字。`id`・`aria-labelledby` は除く）
        self.titles = []  # 帯ごとの最初の `<h2>` の文字
        self._depth = 0
        self._h2 = None

    def handle_starttag(self, tag, attrs):
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag == "style":
            self.style = True
        if tag == "link" and "stylesheet" in d.get("rel", "").lower().split():
            self.sheets.append(d.get("href", ""))
        is_band = "rail" in d.get("class", "").split()
        if not self._depth and not is_band:
            return
        if not self._depth:
            self.bands.append([])
            self.titles.append(None)
        kept = tuple(sorted((k, v) for k, v in d.items() if k not in ("id", "aria-labelledby")))
        self.bands[-1].append(("s", tag, kept))
        if tag == "h2" and self.titles[-1] is None:
            self._h2 = ""
        if tag not in _VOID:
            self._depth += 1

    def handle_endtag(self, tag):
        if not self._depth or tag in _VOID:
            return
        self.bands[-1].append(("e", tag))
        if tag == "h2" and self._h2 is not None:
            self.titles[-1] = self._h2.strip()
            self._h2 = None
        self._depth -= 1

    def handle_data(self, data):
        if self._depth:
            if self._h2 is not None:
                self._h2 += data
            if data.strip():
                self.bands[-1].append(("t", " ".join(data.split())))


def _consistency(root):
    """TC-088。断るページのパスの集合（値・中身は出さない）。"""
    failed, shapes = set(), {}
    for name in dist_site.PAGES:
        p = root / name
        if os.path.islink(p) or not p.is_file():
            continue  # 無い・記号リンクは別の検査が断る
        scan = _Shared()
        try:
            scan.feed(p.read_text(encoding="utf-8", errors="replace"))
            scan.close()
        except (OSError, ValueError):
            failed.add(str(p))
            continue
        if scan.sheets != ["style.css"] or scan.style:
            failed.add(str(p))
        if not scan.bands or any(t != BAND_TITLE for t in scan.titles):
            failed.add(str(p))
        shapes[name] = tuple(tuple(b) for b in scan.bands)
    if shapes:
        counts = Counter(shapes.values())
        top = max(counts.values())
        first = shapes.get("index.html")
        base = first if first is not None and counts[first] == top else max(counts, key=lambda k: counts[k])
        failed |= {str(root / n) for n, s in shapes.items() if s != base}
    return failed


def check(dist_dir):
    """失敗の行の一覧。`og:image` のファイルの実在も確かめる。"""
    root = Path(dist_dir)
    failed = set()
    for name in REQUIRED:
        p = root / name
        if not p.is_file() or p.stat().st_size == 0:
            failed.add(str(p))
    for dirpath, dirnames, filenames in os.walk(root):
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)) or _ADMIN_NAME.search(d) or d.lower() in FORBIDDEN_DIRS:
                failed.add(os.path.join(dirpath, d))
        for f in filenames:
            p = Path(dirpath) / f
            if _ADMIN_NAME.search(f):
                failed.add(str(p))
            try:
                if _file_bad(p):
                    failed.add(str(p))
            except OSError:
                failed.add(str(p))
            if p.suffix.lower() == ".html" and not os.path.islink(p):
                try:
                    image = _og_image_path(p)
                except OSError:
                    continue
                if image is not None and (os.path.islink(image) or not image.is_file()):
                    failed.add(str(image))
    failed |= dist_site.check(root)
    failed |= _consistency(root)
    return [f"{p}: $: dist" for p in sorted(failed)]
