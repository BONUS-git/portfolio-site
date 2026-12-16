"""テンプレートへの値の埋め込み（標準ライブラリだけ。.ai/security.md S-13）。

値は必ず HTML のエスケープを通して埋める。エスケープを通さないのは `Markup`（生成の中で作った HTML）だけ。
テンプレートにあって値がない名前は `KeyError` になり、生成の失敗にする（空で出さない）。
"""
import html
from pathlib import Path
from string import Template


class Markup(str):
    """生成の中で作った HTML。エスケープしない。外から読んだ値には使わない。"""


class BuildError(Exception):
    """生成の失敗。`<ファイル>: <欄のパス>: 生成` の行にする（値は持たない）。"""

    def __init__(self, file, path="$"):
        super().__init__(f"{file}: {path}: 生成")
        self.file = str(file)
        self.path = path


def escape(value):
    """Markup 以外を HTML のエスケープ（引用符も）に通す。"""
    if isinstance(value, Markup):
        return value
    return html.escape(str(value), quote=True)


def render(template, **values):
    """`$名前` を、エスケープを通した値で埋める。足りない値は KeyError、形の誤りは ValueError。"""
    return Markup(Template(template).substitute({k: escape(v) for k, v in values.items()}))


def render_file(path, error_name, /, **values):
    """テンプレートのファイルを読んで埋める。失敗は BuildError（`error_name` はレポジトリの中の名前）。
    位置だけの引数にして、`label` などの値の名前とぶつからないようにする。"""
    try:
        template = Path(path).read_text(encoding="utf-8")
        return render(template, **values)
    except (OSError, ValueError, KeyError):
        raise BuildError(error_name, "$") from None
