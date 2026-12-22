"""公開用の本文（`content/text/*.md`）を HTML にする小さな変換（標準ライブラリだけ）。

受け付ける記法: 見出し（`#`〜`###`。1 段下げて h2〜h4 [assumed]）・段落・`- ` の箇条書き・`**強調**`・`[文字](URL)`。
先にエスケープしてから記法を変換するので、生の HTML は出ない。
リンクは `https://` と、同じサイトの相対のパスだけを通す。ほかは MarkdownError（生成の失敗。値は持たない）[assumed]。
"""
import html
import re

from tools.build.render import Markup


class MarkdownError(Exception):
    """断るリンク。値は持たない。"""


_HEADING = re.compile(r"^(#{1,3}) +(.+)$")
_ITEM = re.compile(r"^- +(.+)$")
_LINK = re.compile(r"\[([^\[\]]*)\]\(((?:[^()]|\([^()]*\))*)\)")
_STRONG = re.compile(r"\*\*(.+?)\*\*")
_HTTPS = re.compile(r"^https://[A-Za-z0-9][A-Za-z0-9.-]*(/[A-Za-z0-9._~/%+=&?#:@-]*)?$")
_RELATIVE = re.compile(r"^[a-z0-9][a-z0-9._/-]*(#[a-z0-9-]+)?$")


def _url_ok(url):
    if _HTTPS.match(url):
        return True
    if _RELATIVE.match(url):
        return ".." not in url.split("#", 1)[0].split("/")
    return False


def _emphasis(raw):
    return _STRONG.sub(r"<strong>\1</strong>", html.escape(raw, quote=True))


def _inline(raw):
    out, pos = [], 0
    for m in _LINK.finditer(raw):
        out.append(_emphasis(raw[pos:m.start()]))
        text, url = m.group(1), m.group(2)
        if not _url_ok(url):
            raise MarkdownError("リンク")
        out.append('<a href="%s">%s</a>' % (html.escape(url, quote=True), _emphasis(text)))
        pos = m.end()
    out.append(_emphasis(raw[pos:]))
    return "".join(out)


def to_html(text):
    """本文を HTML（Markup）にする。"""
    blocks = []
    paragraph, items = [], []

    def flush():
        if paragraph:
            blocks.append("<p>%s</p>" % _inline(" ".join(paragraph)))
            paragraph.clear()
        if items:
            blocks.append("<ul>\n%s\n</ul>" % "\n".join("<li>%s</li>" % _inline(i) for i in items))
            items.clear()

    for line in text.splitlines():
        line = line.rstrip()
        if not line.strip():
            flush()
            continue
        h = _HEADING.match(line)
        if h:
            flush()
            n = len(h.group(1)) + 1
            blocks.append("<h%d>%s</h%d>" % (n, _inline(h.group(2)), n))
            continue
        i = _ITEM.match(line)
        if i:
            if paragraph:
                flush()
            items.append(i.group(1))
            continue
        if items:
            flush()
        paragraph.append(line.strip())
    flush()
    return Markup("\n".join(blocks))
