"""ページの生成の入口（標準ライブラリだけ）。

動かし方: python3 -m tools.build <content のディレクトリ> <出力先>
終了の値: 0 = 生成した / 1 = 生成の失敗 / 2 = 使い方の誤り（引数が 2 つでない・`-` で始まる・content がディレクトリでない・
出力先が空でない既存の場所）。
失敗の出力は `<ファイル>: <欄のパス>: 生成` の 1 件 1 行で、値は出さない。
想定外の例外は `tools.build: 想定外の失敗` の 1 行と終了の値 1（traceback とパスは出さない）。
`templates/`・`assets/` の場所はレポジトリの中に固定する [assumed]。現在の時刻とネットワークは読まない。
データは公開前検証（tools.verify）を通ったあとのものとして読む（scripts/build-site.sh が順を守る）。
"""
import shutil
import sys
from pathlib import Path

from tools.build import architecture, developer, development, metrics, overview, updates
from tools.build.render import BuildError

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = ROOT / "templates"
ASSETS_DIR = ROOT / "assets"
USAGE = "使い方: python3 -m tools.build <content> <出力先>"


def _usage():
    print(USAGE, file=sys.stderr)
    return 2


def generate(content_dir, out_dir, templates_dir=TEMPLATES_DIR, assets_dir=ASSETS_DIR):
    """ページをすべてメモリで作ってから書く。失敗は BuildError。"""
    pages = {
        "index.html": overview.build_index(content_dir, templates_dir),
        "development.html": development.build_development(content_dir, templates_dir),
        "metrics.html": metrics.build_metrics(content_dir, templates_dir),
        "architecture.html": architecture.build_architecture(content_dir, templates_dir),
        "developer.html": developer.build_developer(content_dir, templates_dir),
        "updates.html": updates.build_updates(content_dir, templates_dir),
    }
    assets_dir = Path(assets_dir)
    if not assets_dir.is_dir():
        raise BuildError("assets", "$")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, text in pages.items():
        (out / name).write_text(text, encoding="utf-8")
    for src in sorted(assets_dir.iterdir()):
        if src.is_file():
            shutil.copy2(src, out / src.name)


UNEXPECTED = "tools.build: 想定外の失敗"


def main(argv):
    """想定外の例外は 1 行（`UNEXPECTED`）と終了の値 1 にする（traceback とパスを出さない）。"""
    try:
        return _main(argv)
    except Exception:
        print(UNEXPECTED, file=sys.stderr)
        return 1


def _main(argv):
    if len(argv) != 2 or any(a.startswith("-") for a in argv):
        return _usage()
    content_dir, out_dir = Path(argv[0]), Path(argv[1])
    if not content_dir.is_dir():
        return _usage()
    if out_dir.exists() and (not out_dir.is_dir() or any(out_dir.iterdir())):
        return _usage()
    try:
        generate(content_dir, out_dir)
    except BuildError as e:
        print(f"{e.file}: {e.path}: 生成", file=sys.stderr)
        return 1
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        print("content: $: 生成", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
