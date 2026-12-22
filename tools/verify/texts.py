"""C1〜C3 をかける場所（標準ライブラリだけ）。

6 つの JSON の文字列の値とキー（キーは親の欄のパスで出す）と、`content/text/` の下のすべてのファイルを見る。
失敗の行は `<ファイル>: <欄のパス>: C1|C2|C3`。見つけた値と一覧の語は出さない。
"""
import re
from pathlib import Path

from tools.verify import layout, rules, rules_c4_c6, words as words_mod


_SAFE_KEY = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,39}")


def _strings(value, path="$", hit=None):
    """(欄のパス, 文字列) を返す。キーも文字列として親の欄のパスで返す（キーそのものも点検の対象）。

    スキーマで落ちた JSON は型にないキーを持ちうるので、キーの名前を欄のパスに入れるのは、
    ASCII の識別子で、かつ hit（文字列に当たるか）が偽のものだけにする。ほかは親のパスで出す。
    """
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            k = str(k)
            yield path, k
            safe = _SAFE_KEY.fullmatch(k) and not (hit and hit(k))
            yield from _strings(v, f"{path}.{k}" if safe else path, hit)
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _strings(v, f"{path}[{i}]", hit)


def _items(text, words):
    found = []
    if rules.find_credentials(text):
        found.append("C1")
    if rules.find_personal(text):
        found.append("C2")
    if words_mod.find_words(text, words):
        found.append("C3")
    return found


def any_hit(text, words):
    """C1〜C6 のどれかに当たるか。キーを欄のパスに入れてよいかの判定に、C1〜C3 と C4〜C6 の両方で使う。"""
    return bool(
        _items(text, words)
        or rules_c4_c6.find_c4(text)
        or rules_c4_c6.find_c5(text)
        or rules_c4_c6.find_c6(text)
    )


def check_texts(content_dir, loaded, words):
    """loaded: {セクション名: 読んだ JSON}。失敗の行の一覧を返す。"""
    content_dir = Path(content_dir)
    lines = []

    def add(line):
        if line not in lines:
            lines.append(line)

    for name, data in loaded.items():
        file = content_dir / f"{name}.json"
        for path, text in _strings(data, hit=lambda s: any_hit(s, words)):
            for item in _items(text, words):
                add(f"{file}: {path}: {item}")
    # 置けない名前・記号リンクは layout.py が断る。ここでは読んでよいファイルだけ読む
    for file in layout.text_files(content_dir / "text"):
        try:
            text = file.read_text(encoding="utf-8")
        except (OSError, ValueError):
            add(f"{file}: $: スキーマ")
            continue
        for item in _items(text, words):
            add(f"{file}: $: {item}")
    return lines
