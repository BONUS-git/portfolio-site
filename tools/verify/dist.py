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
"""
import os
import re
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
    return [f"{p}: $: dist" for p in sorted(failed)]
