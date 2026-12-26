"""Development（development.html）の生成（標準ライブラリだけ）。

出どころ: `development.json`（プロジェクト・開発の履歴・次の予定。.ai/db.md 3.1）・`overview.json`（稼働の状態）・
`templates/site.json`（ナビ）。公開前検証を通ったあとのデータを読む。
並び: 履歴は日付の新しい順（同じ日はファイルの順）。次の予定はファイルの順 [assumed]。
"""
from pathlib import Path

from tools.build import updates_view
from tools.build.page import join, layout, load_json, load_site, partial
from tools.build.render import BuildError, Markup, render_file

STATE = {"active": ("state-wip", "開発中"), "done": ("state-done", "完了")}
# 履歴の種類 → 部品（FR-058）
KINDS = {
    "done": "timeline-done",
    "issue": "timeline-issue",
    "feature": "timeline-feature",
    "intervention": "timeline-intervention",
}
EMPTY_TEXT = {
    "history": "公開できる開発の履歴は、まだありません。",
    "next": "公開できる次の予定は、まだありません。",
    "projects": "公開できるプロジェクトは、まだありません。",
}


def _section_body(templates_dir, key, items, wrap):
    """件数が 0 のときは空の文を出す。`wrap` は項目を包む HTML（`%s` の 1 か所に項目を入れる）。"""
    if not items:
        return partial(templates_dir, "empty", text=EMPTY_TEXT[key])
    return Markup(wrap % join(items))


def timeline_items(templates_dir, path, dev, limit=None):
    """履歴を日付の新しい順（同じ日はファイルの順）に並べた項目の一覧。`limit` があれば先頭からその件数。"""
    items = []
    ordered = sorted(enumerate(dev["history"]), key=lambda t: t[1]["date"], reverse=True)
    for i, h in ordered[:limit]:
        if h["kind"] not in KINDS:
            raise BuildError(path, f"$.history[{i}].kind")
        name = KINDS[h["kind"]]
        if h["kind"] in ("issue", "intervention") and "resolution" not in h:
            raise BuildError(path, f"$.history[{i}]")
        items.append(partial(
            templates_dir, name, date=h["date"], project=h["project"], title=h["title"],
            resolution=h.get("resolution", ""),
        ))
    return items


def project_state(path, i, p):
    """プロジェクトの状態の (css のクラス, 表示の文字)。知らない状態は BuildError。"""
    if p["status"] not in STATE:
        raise BuildError(path, f"$.projects[{i}].status")
    if p["status"] == "done" and p["progress"] != 100:
        raise BuildError(path, f"$.projects[{i}].progress")
    return STATE[p["status"]]


def build_development(content_dir, templates_dir):
    """development.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    path = content_dir / "development.json"
    dev = load_json(path)
    status_state = load_json(content_dir / "overview.json")["status"]["state"]
    site = load_site(templates_dir)

    next_by_project = {}
    for n in dev["next"]:
        next_by_project.setdefault(n["project"], n["text"])

    history = timeline_items(templates_dir, path, dev)

    nexts = [
        partial(templates_dir, "next-item", when=n["when"], project=n["project"], text=n["text"])
        for n in dev["next"]
    ]

    projects = []
    for i, p in enumerate(dev["projects"]):
        state_class, state_label = project_state(path, i, p)
        progress = int(p["progress"])
        projects.append(partial(
            templates_dir, "project", name=p["name"], summary=p["summary"], state_class=state_class,
            state_label=state_label, progress=progress, next_text=next_by_project.get(p["name"], "—"),
        ))

    main = render_file(
        Path(templates_dir) / "development.html", "templates/development.html",
        history=_section_body(templates_dir, "history", history, '    <ol class="timeline">\n%s\n    </ol>'),
        nexts=_section_body(templates_dir, "next", nexts, '    <ul class="next">\n%s\n    </ul>'),
        projects=_section_body(templates_dir, "projects", projects, '    <ul class="projects">\n%s\n    </ul>'),
    )
    records = updates_view.load_records(content_dir, site)
    return layout(templates_dir, site, "development.html", "Development", status_state, main, records)
