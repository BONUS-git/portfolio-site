"""ビルドの結果の検査（`--dist`）の最小の形（標準ライブラリだけ）。

`index.html`・`development.html`・`metrics.html`・`architecture.html`・`developer.html`・`updates.html`・`style.css` が空でないファイルであることだけを確かめる。内部への接続先・
外への読み込み・スクリプトの検査は PS-082 が足す [assumed]。失敗の行は `<dist>/<名前>: $: dist`（値は出さない）。
"""
from pathlib import Path

REQUIRED = ("index.html", "development.html", "metrics.html", "architecture.html", "developer.html", "updates.html", "style.css")


def check(dist_dir):
    lines = []
    for name in REQUIRED:
        p = Path(dist_dir) / name
        if not p.is_file() or p.stat().st_size == 0:
            lines.append(f"{p}: $: dist")
    return lines
