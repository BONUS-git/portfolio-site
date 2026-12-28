"""S-26（FR-057・TC-094）: ビルドの結果に操作の経路と検索の受け口がないことの点検（標準ライブラリと `tools.verify.dist` だけ）。

使い方: `python3 -m tools.verify.dist_control <dist>`。`.html`・`.css`・`.svg` を見る。
失敗は標準エラーに `S-26: <パス>: 操作の経路と検索の受け口` を 1 ファイル 1 行で出し、中身は出さない。
記号リンクと読めないファイルも失敗にする。終了の値: 0 通った・1 失敗・2 使い方の誤り（渡されたパスは出さない）。
"""
import os
import sys
from pathlib import Path

from tools.verify.dist import TEXT_SUFFIXES, control_or_search_bad

ITEM = "操作の経路と検索の受け口"


def check(dist_dir):
    """失敗したパスの一覧（並べ替え済み）。"""
    root = Path(dist_dir)
    failed = set()
    for dirpath, dirnames, filenames in os.walk(root):
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)):
                failed.add(os.path.join(dirpath, d))
        for f in filenames:
            p = Path(dirpath) / f
            if os.path.islink(p):
                failed.add(str(p))
                continue
            if p.suffix.lower() not in TEXT_SUFFIXES:
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                failed.add(str(p))
                continue
            if control_or_search_bad(text, p.suffix):
                failed.add(str(p))
    return sorted(failed)


def main(argv):
    if len(argv) != 1:
        print("使い方: python3 -m tools.verify.dist_control <dist>", file=sys.stderr)
        return 2
    if not os.path.isdir(argv[0]) or os.path.islink(argv[0]):
        print("使い方: <dist> はディレクトリ", file=sys.stderr)
        return 2
    failed = check(argv[0])
    for p in failed:
        print(f"S-26: {p}: {ITEM}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
