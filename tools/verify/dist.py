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
- `<button`・`<select`・`<textarea`・`<search`・`role="search"`・`type="search"` がない（FR-057。TC-094。
  `control_or_search_bad` が上の規則とまとめて見る。入口は `dist_control.py`）
- 名前に `admin`・`login` を含むファイル・フォルダ、`api` のフォルダがない（PS-190・TC-092）
- ページの構成: 6 ページのほかの `.html` がない・ナビゲーションが全ページで同じ 6 項目・Overview と Developer の値が固有で
  本文のリンクがそろう（`dist_site.py`。TC-076・TC-077）
- 全ページが同じ `style.css` を 1 つだけ読み、`<style>` がなく、「最近の更新」の帯（`class` に `rail`）が同じ中身
  （基準はいちばん多い並び。同数なら `index.html`）で並ぶ（TC-088）
- 技術・AI・自律性の表現と密度の高い画面（TC-089・TC-090）: `index.html` の本文に稼働中の点（`.pulse`）と「いまの動き」
  （`ol.timeline` の項目か空の文 `.empty`）、`architecture.html` に `figure.diagram` の幅広・縦の 2 つの `svg`、
  `metrics.html` の定義・取得元・注記が `<details>` の中、どのページの表も `div.scroll` の中、`style.css` に背景の画像の参照・
  `.scroll` の横スクロール・639px 未満の構成図の切り替え、`background.jpg` が普通のファイル。落ちたファイルだけを 1 行で出す
- 職務経歴書の名前（`personal_docs.is_resume_name`）のファイル・フォルダがなく、`developer.html` の `<main>` に別途提出の一文と
  「連絡先」で始まる段落の中の `https://` のリンク（連絡先のリンク）がある（`dist_personal.py`。TC-081）
"""
import os
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

from tools.verify import dist_personal, dist_site
from tools.verify.rules_c4_c6 import find_c4

REQUIRED = ("index.html", "development.html", "metrics.html", "architecture.html", "developer.html", "updates.html", "style.css")
ALLOWED_SUFFIXES = (".html", ".css", ".jpg", ".png", ".svg")
TEXT_SUFFIXES = (".html", ".css", ".svg")
OGP_FIELDS = ("og:title", "og:description", "og:url", "og:image")

_ABSOLUTE = re.compile(r"^\s*(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
_LOAD_ATTRS = ("src", "srcset", "poster", "data", "action", "formaction")
_FORBIDDEN_TAGS = re.compile(r"<\s*(?:script|iframe|object|embed|base)\b", re.IGNORECASE)
# [assumed] FR-057: 操作の経路と検索の受け口の要素（TC-076・TC-094）
_CONTROL_TAGS = re.compile(r"<\s*(?:form|input|button|select|textarea|search)\b", re.IGNORECASE)
_SEARCH_ATTR = re.compile(r"\b(?:role|type)\s*=\s*[\"']?\s*search\b", re.IGNORECASE)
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


def control_or_search_bad(text, suffix):
    """FR-057（TC-094）: 操作の経路・検索の受け口・スクリプト・内部の接続先・外への読み込みがあれば True。
    `suffix` は `.html`・`.css`・`.svg`（`.css` は属性の走査をしない）。値は返さない。"""
    if (_FORBIDDEN_TAGS.search(text) or _CONTROL_TAGS.search(text) or _SEARCH_ATTR.search(text)
            or _JS_URL.search(text) or _IMPORT.search(text) or _CSS_URL.search(text)):
        return True
    if find_c4(text):
        return True
    if suffix.lower() == ".css":
        return False
    scan = _Scan()
    scan.feed(text)
    scan.close()
    return scan.bad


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
    if control_or_search_bad(text, suffix):
        return True
    if suffix != ".html":
        return False
    scan = _Scan()
    scan.feed(text)
    scan.close()
    return _ogp_bad(scan)


_VOID = frozenset(("area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"))
BAND_TITLE = "最近の更新"
MOTION_TITLE = "いまの動き"
MDEF_LABELS = ("定義", "取得元", "注記")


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


class _Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children, self.text = tag, attrs, parent, [], ""

    def has_class(self, name):
        return name in self.attrs.get("class", "").split()

    def walk(self):
        yield self
        for c in self.children:
            yield from c.walk()

    def under(self, tag, cls=None):
        p = self.parent
        while p is not None:
            if p.tag == tag and (cls is None or p.has_class(cls)):
                return True
            p = p.parent
        return False

    def find(self, tag, cls=None):
        return [n for n in self.walk() if n is not self and n.tag == tag and (cls is None or n.has_class(cls))]


class _Tree(HTMLParser):
    """タグの入れ子を取る（TC-089・TC-090）。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node("#root", {}, None)
        self._cur = self.root

    def handle_starttag(self, tag, attrs):
        node = _Node(tag, {k.lower(): (v or "") for k, v in attrs}, self._cur)
        self._cur.children.append(node)
        if tag not in _VOID:
            self._cur = node

    def handle_endtag(self, tag):
        n = self._cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self._cur = n.parent

    def handle_data(self, data):
        self._cur.text += data


def _load_tree(path):
    if os.path.islink(path) or not path.is_file():
        return None
    tree = _Tree()
    tree.feed(path.read_text(encoding="utf-8", errors="replace"))
    tree.close()
    return tree.root


def _text(node):
    return "".join(n.text for n in node.walk())


def _index_bad(top):
    if not any(n.has_class("pulse") and n.under("main") for n in top.walk()):
        return True
    for h2 in top.find("h2"):
        if _text(h2).strip() == MOTION_TITLE and h2.parent is not None:
            sec = h2.parent
            if any(ol.find("li") for ol in sec.find("ol", "timeline")) or sec.find("p", "empty"):
                return False
    return True


def _svg_bad(fig, cls):
    svgs = [s for s in fig.find("svg") if s.has_class(cls)]
    if len(svgs) != 1:
        return True
    boxes = [n for n in svgs[0].walk() if n.tag == "rect" and n.has_class("box")]
    heads = [n for n in svgs[0].walk() if n.has_class("head")]
    return len(boxes) < 2 or not heads


def _architecture_bad(top):
    figs = [f for f in top.find("figure") if f.has_class("diagram")]
    return len(figs) != 1 or _svg_bad(figs[0], "arch-wide") or _svg_bad(figs[0], "arch-narrow")


def _metrics_bad(top):
    if any(d.has_class("mdef") and not d.under("details") for d in top.find("dl")):
        return True
    for card in top.find("li", "mcard"):
        defs = [d for d in card.find("dl", "mdef") if d.under("details")]
        if not defs:
            return True
        labels = [_text(dt) for dt in defs[0].find("dt")]
        if any(not any(want in lab for lab in labels) for want in MDEF_LABELS):
            return True
    return False


def _tables_bad(top):
    return any(not t.under("div", "scroll") for t in top.find("table"))


def _braced(text, head):
    """`head {` から対応する `}` までの中身。無ければ None。"""
    m = re.search(head + r"\s*\{", text)
    if not m:
        return None
    depth, i = 1, m.end()
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[m.end(): i - 1] if not depth else None


def _css_expression_bad(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    if not re.search(r"url\(\s*[\"']?background\.jpg[\"']?\s*\)", text):
        return True
    if not re.search(r"\.scroll\s*\{[^}]*overflow-x\s*:\s*auto\b", text):
        return True
    narrow = _braced(text, r"@media\s*\(\s*max-width\s*:\s*639px\s*\)")
    if narrow is None:
        return True
    return not (re.search(r"\.arch-wide\s*\{\s*display\s*:\s*none\s*;?\s*\}", narrow)
                and re.search(r"\.arch-narrow\s*\{\s*display\s*:\s*block\s*;?\s*\}", narrow))


def _expression_bad(root):
    """TC-089・TC-090。断るファイルのパスの集合（中身は出さない）。"""
    failed = set()
    page_checks = {"index.html": _index_bad, "architecture.html": _architecture_bad, "metrics.html": _metrics_bad}
    for name in dist_site.PAGES:
        p = root / name
        try:
            top = _load_tree(p)
        except (OSError, ValueError):
            continue
        if top is None:
            continue  # 無い・記号リンクは別の検査が断る
        if (name in page_checks and page_checks[name](top)) or _tables_bad(top):
            failed.add(str(p))
    css = root / "style.css"
    try:
        if css.is_file() and not os.path.islink(css) and _css_expression_bad(css.read_text(encoding="utf-8", errors="replace")):
            failed.add(str(css))
    except OSError:
        failed.add(str(css))
    image = root / "background.jpg"
    if os.path.islink(image) or not image.is_file():
        failed.add(str(image))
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
    failed |= _expression_bad(root)
    failed |= dist_personal.check(root)
    return [f"{p}: $: dist" for p in sorted(failed)]
