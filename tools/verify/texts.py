"""C1〜C3 をかける場所（標準ライブラリだけ）。

6 つの JSON の文字列の値とキー（キーは親の欄のパスで出す）と、`content/text/` の下のすべてのファイルを見る。
失敗の行は `<ファイル>: <欄のパス>: C1|C2|C3`。見つけた値と一覧の語は出さない。
"""
from tools.verify import rules, rules_c4_c6, walk, words as words_mod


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
    return walk.walk(
        content_dir,
        loaded,
        lambda t: _items(t, words),
        hit=lambda s: any_hit(s, words),
        unreadable="スキーマ",
    )
