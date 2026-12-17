"""`content/` に置けるものの点検（標準ライブラリだけ。S-11・FR-014）。

置けるのは、`content/` の直下の 6 つの JSON（通常のファイル）とディレクトリ `text`、
`content/text/` の直下の `.` で始まらず `.md` で終わり、名前に制御文字を含まない通常のファイルだけ。
それ以外のファイル・ディレクトリ・記号リンク・一覧を読めないディレクトリは、`<パス>: $: スキーマ` の 1 行で断る。
ファイルの中身は読まず、出さない。パスの制御文字は `?` に置き換える。
"""
from pathlib import Path

from tools.verify import schema

ALLOWED_JSON = frozenset(f"{name}.json" for name in schema.SECTIONS)


def clean(path):
    """行に出すパスの制御文字（改行・ESC など）を `?` にする。"""
    return "".join("?" if (ord(c) < 32 or ord(c) == 127 or 0x80 <= ord(c) < 0xA0) else c for c in str(path))


def text_files(text_dir):
    """`content/text/` の下で、中身を読んでよいファイルの一覧（C1〜C6 の走査が共通で使う）。

    `text` が記号リンクなら空。記号リンク・直下でないもの・`.` で始まるもの・`.md` で終わらないものは読まない
    （断るのは check_layout）。
    """
    text_dir = Path(text_dir)
    if text_dir.is_symlink() or not text_dir.is_dir():
        return []
    try:
        found = sorted(text_dir.rglob("*"))
    except OSError:
        return []
    return [
        f for f in found
        if not f.is_symlink() and f.is_file() and f.parent == text_dir
        and _allowed_text_name(f.name)
    ]


def _allowed_text_name(name):
    """`.` で始まらず `.md` で終わり、制御文字を含まない名前（制御文字の名前は行に出せないので断る）。"""
    return not name.startswith(".") and name.endswith(".md") and clean(name) == name


def _line(path):
    return f"{clean(path)}: $: スキーマ"


def _entries(directory):
    """(並べた子の一覧, 読めたか)。"""
    try:
        return sorted(directory.iterdir()), True
    except OSError:
        return [], False


def check_layout(content_dir):
    """断る行の一覧を返す。`content/` そのものが記号リンクなら、その 1 行だけ。"""
    content_dir = Path(content_dir)
    if content_dir.is_symlink():
        return [_line(content_dir)]
    lines = []
    children, ok = _entries(content_dir)
    if not ok:
        return [_line(content_dir)]
    for child in children:
        if child.is_symlink():
            lines.append(_line(child))
        elif child.is_file():
            if child.name not in ALLOWED_JSON:
                lines.append(_line(child))
        elif child.is_dir() and child.name == "text":
            lines.extend(_check_text_dir(child))
        else:
            lines.append(_line(child))
    return lines


def _check_text_dir(text_dir):
    lines = []
    children, ok = _entries(text_dir)
    if not ok:
        return [_line(text_dir)]
    for child in children:
        if child.is_symlink() or not child.is_file():
            lines.append(_line(child))
        elif not _allowed_text_name(child.name):
            lines.append(_line(child))
    return lines
