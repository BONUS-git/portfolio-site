"""C4〜C6 をかける場所（標準ライブラリだけ）。

C1〜C3（`texts.py`）と同じ場所を見る: 6 つの JSON の文字列の値（キーは見ない）と、`content/text/` の下のファイル。
失敗の行は `<ファイル>: <欄のパス>: C4|C5|C6`。見つけた値は出さない。
シンボリックリンクと読めないファイルは C1〜C3 の側が `スキーマ` で出すので、ここでは黙って飛ばす。
"""
from pathlib import Path

from tools.verify import rules_c4_c6 as rules


def _strings(value, path="$"):
    """JSON の文字列の値を (欄のパス, 値) で返す（キーは見ない。欄のパスの形は C1〜C3 と同じ）。"""
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from _strings(v, f"{path}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _strings(v, f"{path}[{i}]")


def _items(text):
    found = []
    if rules.find_c4(text):
        found.append("C4")
    if rules.find_c5(text):
        found.append("C5")
    if rules.find_c6(text):
        found.append("C6")
    return found


def check(content_dir, loaded):
    """loaded: {セクション名: 読んだ JSON}。失敗の行の一覧を返す。"""
    content_dir = Path(content_dir)
    lines = []

    def add(line):
        if line not in lines:
            lines.append(line)

    for name, data in loaded.items():
        file = content_dir / f"{name}.json"
        for path, text in _strings(data):
            for item in _items(text):
                add(f"{file}: {path}: {item}")
    text_dir = content_dir / "text"
    if text_dir.is_dir():
        for file in sorted(text_dir.rglob("*")):
            if file.is_symlink() or not file.is_file():
                continue
            try:
                text = file.read_text(encoding="utf-8")
            except (OSError, ValueError):
                continue
            for item in _items(text):
                add(f"{file}: $: {item}")
    return lines
