"""Overview（index.html）の生成（標準ライブラリだけ）。

出どころ: `overview.json`（概要・状況・特徴・抜粋の ID）・`text/<concept_text>`（コンセプト）・`metrics.json`（抜粋の値。
`metric_highlights` の ID で引く。.ai/db.md 2.）・`developer.json`（Developer の入口の名前と年数）・
`development.json`（「いまの動き」＝履歴の新しい順の先頭 4 件と、プロジェクトの進捗。.ai/db.md 3.1）・
`templates/site.json`（ナビと導線）。公開前検証を通ったあとのデータを読む。
"""
from pathlib import Path

from tools.build import markdown, metrics_view, updates_view
from tools.build.development import _section_body, project_state, timeline_items
from tools.build.page import join as _join, layout, load_json as _load, load_site, partial as _partial
from tools.build.render import BuildError, Markup, escape, render_file


MOTION_LIMIT = 4  # 「いまの動き」に出す履歴の件数（モックと同じ）[assumed]


def _tile(templates_dir, metric):
    t = metrics_view.tile_values(metric)
    unit = Markup("<small>%s</small>" % escape(t["unit"])) if t["unit"] else Markup("")
    return _partial(
        templates_dir, "metric-tile", id=t["id"], label=t["label"], value=t["value"], unit=unit,
        val_class=" val-none" if t["none"] else "", cat_class=t["cat_class"], cat_label=t["cat_label"],
        period=t["period"], note=t["note"],
    )


def build_index(content_dir, templates_dir):
    """index.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    overview_path = content_dir / "overview.json"
    overview = _load(overview_path)
    metrics = _load(content_dir / "metrics.json")
    developer = _load(content_dir / "developer.json")
    site = load_site(templates_dir)
    try:
        concept_src = (content_dir / overview["concept_text"]).read_text(encoding="utf-8")
    except (OSError, ValueError):
        raise BuildError(overview_path, "$.concept_text") from None
    try:
        concept = markdown.to_html(concept_src)
    except markdown.MarkdownError:
        raise BuildError(overview_path, "$.concept_text") from None

    by_id = {m["id"]: m for m in metrics["metrics"]}
    tiles = []
    for i, mid in enumerate(overview["metric_highlights"]):
        if mid not in by_id:
            raise BuildError(overview_path, f"$.metric_highlights[{i}]")
        tiles.append(_tile(templates_dir, by_id[mid]))

    status = overview["status"]
    status_tiles = []
    for i, mid in enumerate(status["metrics"]):
        if mid not in by_id:
            raise BuildError(overview_path, f"$.status.metrics[{i}]")
        status_tiles.append(_tile(templates_dir, by_id[mid]))
    records = updates_view.load_records(content_dir, site)
    facts = _join([
        *(_partial(templates_dir, "fact", label=f["label"], value=f["value"]) for f in status["facts"]),
        _partial(templates_dir, "fact", label="最終更新", value=updates_view.last_time(templates_dir, records)),
    ])
    features = _join(_partial(templates_dir, "feature", title=f["title"], text=f["text"]) for f in overview["features"])
    links = _join(
        _partial(templates_dir, "section-link", href=s["href"], label=s["label"], summary=s["summary"])
        for s in site["sections"] if s["href"] != "index.html"
    )
    dev_path = content_dir / "development.json"
    dev = _load(dev_path)
    motion = _section_body(
        templates_dir, "history", timeline_items(templates_dir, dev_path, dev, MOTION_LIMIT),
        '    <ol class="timeline">\n%s\n    </ol>',
    )
    mini = []
    for i, p in enumerate(dev["projects"]):
        state_class, state_label = project_state(dev_path, i, p)
        mini.append(_partial(
            templates_dir, "mini-project", name=p["name"], summary=p["summary"], state_class=state_class,
            state_label=state_label, progress=int(p["progress"]),
        ))
    projects = _section_body(templates_dir, "projects", mini, '      <ul class="mini-projects">\n%s\n      </ul>')
    main = render_file(
        Path(templates_dir) / "index.html", "templates/index.html",
        motion=motion, projects=projects, title=overview["title"], tagline=overview["tagline"], concept=concept, status_state=status["state"],
        facts=facts, status_tiles=_join(status_tiles), tiles=_join(tiles), developer_name=developer["name"], developer_years=developer["years"],
        features=features, section_links=links,
    )
    return layout(templates_dir, site, "index.html", "Overview", status["state"], main, records)
