"""C1〜C3 をかける場所（標準ライブラリだけ）。

6 つの JSON の文字列の値（キーは見ない）と、`content/text/` の下のすべてのファイルを見る。
失敗の行は `<ファイル>: <欄のパス>: C1|C2|C3`。見つけた値と一覧の語は出さない。
"""
from pathlib import Path

from tools.verify import rules, words as words_mod


def _strings(value, path="$"):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from _strings(v, f"{path}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _strings(v, f"{path}[{i}]")


def _items(text, words):
    found = []
    if rules.find_credentials(text):
        found.append("C1")
    if rules.find_personal(text):
        found.append("C2")
    if words_mod.find_words(text, words):
        found.append("C3")
    return found


def check_texts(content_dir, loaded, words):
    """loaded: {セクション名: 読んだ JSON}。失敗の行の一覧を返す。"""
    content_dir = Path(content_dir)
    lines = []

    def add(line):
        if line not in lines:
            lines.append(line)

    for name, data in loaded.items():
        file = content_dir / f"{name}.json"
        for path, text in _strings(data):
            for item in _items(text, words):
                add(f"{file}: {path}: {item}")
    text_dir = content_dir / "text"
    if text_dir.is_dir():
        for file in sorted(text_dir.rglob("*")):
            if file.is_symlink():
                add(f"{file}: $: スキーマ")
                continue
            if not file.is_file():
                continue
            try:
                text = file.read_text(encoding="utf-8")
            except (OSError, ValueError):
                add(f"{file}: $: スキーマ")
                continue
            for item in _items(text, words):
                add(f"{file}: $: {item}")
    return lines
