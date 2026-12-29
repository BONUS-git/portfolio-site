"""`--dist` の個人の書類の検査（標準ライブラリだけ。TC-081・FR-050・REQ-076。`.ai/api.md` 3.2・`.ai/security.md` S-14）。

- 名前: 出力の木のフォルダ・ファイルのどれかが職務経歴書の名前（`personal_docs.is_resume_name`。規則は 1 つだけ）
- Developer のページ: `<main>` の中に別途提出の一文と、「連絡先」で始まる段落の中の `https://` で始まるリンク（連絡先のリンク）がある
断るパスの集合を返す。値・中身は返さない。
"""
import os
from html.parser import HTMLParser
from pathlib import Path

from tools.verify.personal_docs import is_resume_name

SENTENCE = "正式な職務経歴書は応募先ごとに別途お渡しします"


class _Main(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.text = ""
        self.https = False  # 「連絡先」で始まる段落の中に https のリンクがある
        self.in_p = False
        self.p_text = ""
        self.p_https = False

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.depth += 1
        elif self.depth and tag == "p":
            self.in_p, self.p_text, self.p_https = True, "", False
        elif self.depth and self.in_p and tag == "a":
            href = dict((k.lower(), v or "") for k, v in attrs).get("href", "")
            if href.startswith("https://"):
                self.p_https = True

    def handle_endtag(self, tag):
        if tag == "main" and self.depth:
            self.depth -= 1
        elif tag == "p" and self.in_p:
            self.in_p = False
            if self.p_https and "".join(self.p_text.split()).startswith("連絡先"):
                self.https = True

    def handle_data(self, data):
        if self.depth:
            self.text += data
            if self.in_p:
                self.p_text += data


def _developer_bad(page):
    scan = _Main()
    scan.feed(page.read_text(encoding="utf-8", errors="replace"))
    scan.close()
    return SENTENCE not in "".join(scan.text.split()) or not scan.https


def check(root):
    root = Path(root)
    failed = set()
    for dirpath, dirnames, filenames in os.walk(root):
        for name in (*dirnames, *filenames):
            p = Path(dirpath) / name
            if is_resume_name(p.relative_to(root).as_posix()):
                failed.add(str(p))
    page = root / "developer.html"
    if page.is_file() and not os.path.islink(page):
        try:
            if _developer_bad(page):
                failed.add(str(page))
        except (OSError, ValueError):
            failed.add(str(page))
    return failed
