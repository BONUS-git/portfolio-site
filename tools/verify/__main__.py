"""公開前検証の入口（標準ライブラリだけ）。

動かし方: python3 -m tools.verify <content のディレクトリ>
        python3 -m tools.verify --dist <ビルドの結果のディレクトリ>（拒否の一覧は読まない。`og:image` のファイルの実在も確かめる。tools/verify/dist.py）
終了の値: 0 = すべて合う / 1 = 合わない・読めない / 2 = 使い方の誤り。
想定外の例外は `tools.verify: 想定外の失敗` の 1 行と終了の値 1（traceback とパスは出さない）。
失敗の出力は `<ファイル>: <欄のパス>: <項目>`（スキーマ・C1〜C7）の 1 件 1 行で、見つけた値は出さない。
スキーマの場所はレポジトリの `schema/` に固定する [assumed]。
拒否の一覧は環境変数 `DENY_LIST_FILE` のファイルで受け取る。使えないときは `DENY_LIST_FILE: <理由>` の 1 行を出して
終了の値 2（パスと一覧の中身は出さない）。
"""
import os
import sys
from pathlib import Path

from tools.verify import check_c4_c6, check_c7, dist, layout, refs, schema, texts, words as words_mod

SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schema"
USAGE = "使い方: python3 -m tools.verify <content>"


def run(content_dir, schema_dir, words):
    """失敗の行の一覧を返す。"""
    content_dir = Path(content_dir)
    if content_dir.is_symlink():
        return layout.check_layout(content_dir)
    layout_lines = layout.check_layout(content_dir)
    schema_lines = schema.check_dirs(content_dir, schema_dir)
    lines = layout_lines + schema_lines
    # scanned: JSON として読めたもの（C1〜C6 をかける。スキーマで落ちたものも含む）
    # loaded: そのうちスキーマの行も出ていないもの（参照の点検。型の誤ったデータで動かさない [assumed]）
    # 外すもの: 読めない JSON・記号リンク・layout が断ったもの
    loaded, scanned = {}, {}
    for name in schema.SECTIONS:
        path = content_dir / f"{name}.json"
        if path.is_symlink() or any(line.startswith(f"{layout.clean(path)}:") for line in layout_lines):
            continue
        try:
            data = refs.load_json(path)
        except (OSError, ValueError, RecursionError):
            lines.append(f"{path}: $: スキーマ")
            continue
        if _too_deep(data):
            lines.append(f"{path}: $: スキーマ")
            continue
        scanned[name] = data
        if not any(line.startswith(f"{path}:") for line in schema_lines):
            loaded[name] = data
    lines.extend(refs.check_text_paths(content_dir, loaded))
    if "overview" in loaded and "metrics" in loaded:
        lines.extend(refs.check_metric_ids(content_dir, loaded["overview"], loaded["metrics"]))
    if "development" in loaded:
        lines.extend(refs.check_development(content_dir, loaded["development"]))
    lines.extend(texts.check_texts(content_dir, scanned, words))
    lines.extend(check_c4_c6.check(content_dir, scanned, words))
    lines.extend(check_c7.check(content_dir))
    return sorted(dict.fromkeys(lines), key=_line_key)


MAX_DEPTH = 100  # 入れ子の深さの上限。超えるものは読めない JSON と同じに扱う（再帰で落ちないため）[assumed]


def _too_deep(data):
    """入れ子が MAX_DEPTH を超えるか（明示のスタックで数え、再帰を使わない）。"""
    stack = [(data, 1)]
    while stack:
        value, depth = stack.pop()
        if isinstance(value, (dict, list)):
            if depth > MAX_DEPTH:
                return True
            children = value.values() if isinstance(value, dict) else value
            stack.extend((child, depth + 1) for child in children)
    return False


ITEM_ORDER = [f"C{n}" for n in range(1, 8)] + ["スキーマ"]


def _line_key(line):
    """行の並び: ファイル → 欄のパス → 項目（C1〜C7・スキーマ）。パスの添字は数の大小で並べる。"""
    parts = line.rsplit(": ", 2)
    if len(parts) != 3:
        return (line, (), len(ITEM_ORDER))
    file_, path, item = parts
    tokens = tuple(
        (0, int(t), "") if t.isdigit() else (1, 0, t)
        for t in path.replace("[", ".").replace("]", "").split(".")
    )
    rank = ITEM_ORDER.index(item) if item in ITEM_ORDER else len(ITEM_ORDER)
    return (file_, tokens, rank)


def main_dist(dist_dir):
    """`--dist <dir>`: ビルドの結果の検査。拒否の一覧は読まない。"""
    if not Path(dist_dir).is_dir():
        print(USAGE, file=sys.stderr)
        return 2
    lines = dist.check(dist_dir)
    for line in lines:
        print(line, file=sys.stderr)
    return 1 if lines else 0


UNEXPECTED = "tools.verify: 想定外の失敗"


def main(argv, schema_dir=SCHEMA_DIR, environ=None):
    """想定外の例外は 1 行（`UNEXPECTED`）と終了の値 1 にする（traceback とパスを出さない）。"""
    try:
        return _main(argv, schema_dir, environ)
    except Exception:
        print(UNEXPECTED, file=sys.stderr)
        return 1


def _main(argv, schema_dir, environ):
    if len(argv) == 2 and argv[0] == "--dist" and not argv[1].startswith("-"):
        return main_dist(argv[1])
    if len(argv) != 1 or argv[0].startswith("-"):
        print(USAGE, file=sys.stderr)
        return 2
    if not Path(argv[0]).is_dir() or not Path(schema_dir).is_dir():
        print(USAGE, file=sys.stderr)
        return 2
    try:
        words = words_mod.load_words(os.environ if environ is None else environ)
    except words_mod.ListFileError as e:
        print(f"{words_mod.ENV_NAME}: {e}", file=sys.stderr)
        return 2
    lines = run(argv[0], schema_dir, words)
    for line in lines:
        print(line, file=sys.stderr)
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
