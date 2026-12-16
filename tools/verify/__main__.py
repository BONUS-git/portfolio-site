"""公開前検証の入口（標準ライブラリだけ）。

動かし方: python3 -m tools.verify <content のディレクトリ>
終了の値: 0 = すべて合う / 1 = 合わない・読めない / 2 = 使い方の誤り。
失敗の出力は `<ファイル>: <欄のパス>: スキーマ` の 1 件 1 行で、見つけた値は出さない。
スキーマの場所はレポジトリの `schema/` に固定する [assumed]。
C1〜C7 の検査は PS-070〜PS-072 が足す。
"""
import sys
from pathlib import Path

from tools.verify import refs, schema

SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schema"
USAGE = "使い方: python3 -m tools.verify <content>"


def run(content_dir, schema_dir):
    """失敗の行の一覧を返す。"""
    content_dir = Path(content_dir)
    lines = schema.check_dirs(content_dir, schema_dir)
    loaded = {}
    for name in schema.SECTIONS:
        path = content_dir / f"{name}.json"
        if any(line.startswith(f"{path}:") for line in lines):
            continue
        try:
            loaded[name] = refs.load_json(path)
        except (OSError, ValueError):
            lines.append(f"{path}: $: スキーマ")
    lines.extend(refs.check_text_paths(content_dir, loaded))
    if "overview" in loaded and "metrics" in loaded:
        lines.extend(refs.check_metric_ids(content_dir, loaded["overview"], loaded["metrics"]))
    return lines


def main(argv, schema_dir=SCHEMA_DIR):
    if len(argv) != 1 or argv[0].startswith("-"):
        print(USAGE, file=sys.stderr)
        return 2
    if not Path(argv[0]).is_dir() or not Path(schema_dir).is_dir():
        print(USAGE, file=sys.stderr)
        return 2
    lines = run(argv[0], schema_dir)
    for line in lines:
        print(line, file=sys.stderr)
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
