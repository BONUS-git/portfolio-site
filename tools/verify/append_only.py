"""`content/updates.json` が追記だけであることの点検（標準ライブラリだけ。S-23・FR-029・FR-030）。

分かれ目の記録の列が、今の記録の列の先頭に、順も中身もそのまま残っていることを確かめる。
読めない・配列でない・記号リンク・件数が減った・先頭の記録が違うものは、`S-23: <パス>: 追記だけ` の 1 行で断る。
記録の中身は読んでも出さない。パスの制御文字は `?` に置き換える。M1 では例外を置かない（G-032）。
使い方: python3 -m tools.verify.append_only <分かれ目の写し> <今のファイル>
"""
import json
import sys
from pathlib import Path

from tools.verify.layout import clean
from tools.verify.refs import load_json


def _records(path):
    """配列として読めれば list、そうでなければ None。"""
    p = Path(path)
    if p.is_symlink() or not p.is_file():
        return None
    try:
        data = load_json(p)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, list) else None


def _same(a, b):
    """空白とキーの順の違いは同じ。`true` と `1`、`1` と `1.0` は違う。"""
    dump = lambda rec: json.dumps(rec, sort_keys=True, ensure_ascii=False)  # noqa: E731
    return dump(a) == dump(b)


def check_append_only(base_path, current_path):
    """断る行の一覧を返す。"""
    line = [f"S-23: {clean(current_path)}: 追記だけ"]
    base = _records(base_path)
    current = _records(current_path)
    if base is None or current is None or len(current) < len(base):
        return line
    for old, new in zip(base, current):
        if not _same(old, new):
            return line
    return []


def main(argv):
    if len(argv) != 2:
        print("使い方: python3 -m tools.verify.append_only <分かれ目の写し> <今のファイル>", file=sys.stderr)
        return 2
    lines = check_append_only(argv[0], argv[1])
    for line in lines:
        print(line, file=sys.stderr)
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
