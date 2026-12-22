"""Architecture（architecture.html）の生成（標準ライブラリだけ）。

出どころ: `architecture.json`（構成図・役割・使用技術・境界・安全設計・設計判断。.ai/db.md 3.1）・
`text/<summary_text>`（要約）・`overview.json`（稼働の状態）・`templates/site.json`（ナビ）。
公開前検証を通ったあとのデータを読む。並びはファイルの順。
生成の断り（値は出さず、欄のパスだけ）:
- 公開の側の箱が 5 件以上（図に収まらない。型の検査は `maxItems` を持たないので生成で止める）
- 許す語の一覧にないラテン文字の語（外部の製品名を書かない。FR-026・OQ-004。`foreign_words`）
"""
import re
from pathlib import Path

from tools.build import architecture_diagram, markdown
from tools.build import updates_view
from tools.build.page import join, layout, load_json, load_site, partial
from tools.build.render import BuildError, Markup, render_file

# 一般の語（製品名ではない）。ここにない 2 文字以上のラテン文字の語は、製品名の疑いとして生成を断る [assumed]。
# 1 文字（`A`・`B`）は許す。実在の製品名の一覧は書かない（偽の語でテストする。TC-030）
ALLOWED_WORDS = frozenset({
    "BONUS", "CI", "JSON", "Markdown", "SVG", "HTML", "CSS", "URL", "DB", "API",
})
_WORD = re.compile(r"[A-Za-z][A-Za-z0-9]*")
_LINK_TARGET = re.compile(r"\]\([^)]*\)")  # `[文字](URL)` の URL の側は数えない


def foreign_words(text):
    """許す語の一覧にないラテン文字の語（1 文字を除く）を、出てきた順に返す。"""
    text = _LINK_TARGET.sub("]", text)
    return [w for w in _WORD.findall(text) if len(w) > 1 and w not in ALLOWED_WORDS]


def _strings(value, path="$"):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from _strings(v, f"{path}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _strings(v, f"{path}[{i}]")


def _check(path, data):
    if len(data["flow"]["public"]) > architecture_diagram.MAX_PUBLIC:
        raise BuildError(path, "$.flow.public")
    for p, text in _strings({k: v for k, v in data.items() if k != "summary_text"}):
        if foreign_words(text):
            raise BuildError(path, p)


def build_architecture(content_dir, templates_dir):
    """architecture.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    path = content_dir / "architecture.json"
    data = load_json(path)
    status_state = load_json(content_dir / "overview.json")["status"]["state"]
    site = load_site(templates_dir)
    _check(path, data)

    try:
        summary_src = (content_dir / data["summary_text"]).read_text(encoding="utf-8")
    except (OSError, ValueError):
        raise BuildError(path, "$.summary_text") from None
    if foreign_words(summary_src):
        raise BuildError(path, "$.summary_text")
    try:
        summary = markdown.to_html(summary_src)
    except markdown.MarkdownError:
        raise BuildError(path, "$.summary_text") from None

    flow = data["flow"]
    safety = data["safety"]
    main = render_file(
        Path(templates_dir) / "architecture.html", "templates/architecture.html",
        wide=architecture_diagram.wide(flow), narrow=architecture_diagram.narrow(flow), summary=summary,
        components=join(partial(templates_dir, "comp", role=c["role"], description=c["description"])
                        for c in data["components"]),
        technologies=join(partial(templates_dir, "chip", text=t) for t in data["technologies"]),
        autonomous=join(partial(templates_dir, "bound-item", text=t) for t in data["boundary"]["autonomous"]),
        human=join(partial(templates_dir, "bound-item", text=t) for t in data["boundary"]["human"]),
        permissions=safety["permissions"], sandbox=safety["sandbox"], audit_log=safety["audit_log"],
        decisions=join(partial(templates_dir, "decision", title=d["title"], reason=d["reason"])
                       for d in data["decisions"]),
    )
    records = updates_view.load_records(content_dir, site)
    return layout(templates_dir, site, "architecture.html", "Architecture", status_state, main, records)
