"""C4〜C6 をかける場所（標準ライブラリだけ）。

C1〜C3（`texts.py`）と同じ場所を見る: 6 つの JSON の文字列の値とキー（キーは親の欄のパスで出す）と、`content/text/` の下のファイル。
失敗の行は `<ファイル>: <欄のパス>: C4|C5|C6`。見つけた値は出さない。
シンボリックリンクと読めないファイルは C1〜C3 の側が `スキーマ` で出すので、ここでは黙って飛ばす。
"""
from tools.verify import rules_c4_c6 as rules, texts, walk


def _strings(value, hit=None):
    """JSON の文字列とキーを (欄のパス, 値) で返す。欄のパスの形・キーの扱いは C1〜C3 と同じ（walk.py）。"""
    return walk.strings(value, "$", hit)


def _items(text):
    found = []
    if rules.find_c4(text):
        found.append("C4")
    if rules.find_c5(text):
        found.append("C5")
    if rules.find_c6(text):
        found.append("C6")
    return found


def check(content_dir, loaded, words=None):
    """loaded: {セクション名: 読んだ JSON}。失敗の行の一覧を返す。

    words は C3 の一覧。キーを欄のパスに入れてよいかを C1〜C6 のすべてで判定するために使う。
    """
    return walk.walk(content_dir, loaded, _items, hit=lambda s: texts.any_hit(s, words))
