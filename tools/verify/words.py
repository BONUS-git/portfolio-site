"""公開前検証 C3（拒否の一覧の語）と `DENY_LIST_FILE` の受け取り（標準ライブラリだけ）。

一覧のパスと中身は、どこにも出さない。理由は固定の文だけ。
"""
import unicodedata
from pathlib import Path

ENV_NAME = "DENY_LIST_FILE"


class ListFileError(Exception):
    """理由は `渡っていない`・`読めない`・`数える行がない` のどれか。"""


def _fold(text):
    return unicodedata.normalize("NFKC", text).casefold()


def load_words(environ):
    """一覧の語（NFKC と casefold にしたもの）を返す。使えないときは ListFileError。"""
    value = environ.get(ENV_NAME)
    if not value:
        raise ListFileError("渡っていない")
    path = Path(value)
    try:
        if not path.is_file():
            raise ListFileError("読めない")
        text = path.read_bytes().decode("utf-8")
    except (OSError, ValueError):
        raise ListFileError("読めない") from None
    words = []
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            words.append(_fold(line))
    if not words:
        raise ListFileError("数える行がない")
    return words


def find_words(text, words):
    """C3: 本文に一覧の語が部分の文字列として含まれるか。"""
    folded = _fold(text)
    return any(w in folded for w in words)
