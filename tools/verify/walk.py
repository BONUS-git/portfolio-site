"""C1〜C6 の走査の土台（標準ライブラリだけ）。

6 つの JSON の文字列の値とキー（キーは親の欄のパスで出す。つないだパスが C1〜C6 の形になるときも親のパスで出す）と、`content/text/` の下のファイルを回す。
項目の関数だけを呼び出し側（`texts.py`・`check_c4_c6.py`）から受け取る。
"""
import re
from pathlib import Path

from tools.verify import layout


_SAFE_KEY = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,39}")


def _join(path, child, hit):
    """つないだパス全体が hit に当たるなら、その段は入れず親のパスのままにする。"""
    return path if hit and hit(child) else child


def strings(value, path="$", hit=None):
    """(欄のパス, 文字列) を返す。キーも文字列として親の欄のパスで返す（キーそのものも点検の対象）。

    スキーマで落ちた JSON は型にないキーを持ちうるので、キーの名前を欄のパスに入れるのは、
    ASCII の識別子で、かつ hit（文字列に当たるか）が偽のものだけにする。ほかは親のパスで出す。
    つないだパス（例: `$.db.internal`）も作るたびに hit に照らし、当たるなら、その段は入れず親のパスで出す。
    """
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            k = str(k)
            yield path, k
            safe = _SAFE_KEY.fullmatch(k) and not (hit and hit(k))
            yield from strings(v, _join(path, f"{path}.{k}", hit) if safe else path, hit)
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from strings(v, _join(path, f"{path}[{i}]", hit), hit)


def walk(content_dir, loaded, items, hit=None, unreadable=None):
    """失敗の行 `<ファイル>: <欄のパス>: <項目>` の一覧を返す（同じ行は 1 回）。

    items: 文字列 -> 項目の名前の一覧。unreadable: 読めない本文のファイルに付ける項目名（None なら黙って飛ばす）。
    """
    content_dir = Path(content_dir)
    lines = []

    def add(line):
        if line not in lines:
            lines.append(line)

    for name, data in loaded.items():
        file = content_dir / f"{name}.json"
        for path, text in strings(data, "$", hit):
            for item in items(text):
                add(f"{file}: {path}: {item}")
    # 置けない名前・記号リンクは layout.py が断る。ここでは読んでよいファイルだけ読む
    for file in layout.text_files(content_dir / "text"):
        try:
            text = file.read_text(encoding="utf-8")
        except (OSError, ValueError):
            if unreadable:
                add(f"{file}: $: {unreadable}")
            continue
        for item in items(text):
            add(f"{file}: $: {item}")
    return lines
