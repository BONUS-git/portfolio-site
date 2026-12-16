"""Overview（index.html）の生成（標準ライブラリだけ）。

出どころ: `overview.json`（概要・状況・特徴・抜粋の ID）・`text/<concept_text>`（コンセプト）・`metrics.json`（抜粋の値。
`metric_highlights` の ID で引く。.ai/db.md 2.）・`developer.json`（Developer の入口の名前と年数）・
`templates/site.json`（ナビと導線）。公開前検証を通ったあとのデータを読む。
"""
import json
from pathlib import Path

from tools.build import markdown, metrics_view
from tools.build.render import BuildError, Markup, escape, render_file


def _load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise BuildError(path, "$") from None


def load_site(templates_dir):
    return _load(Path(templates_dir) / "site.json")


def _partial(templates_dir, name, **values):
    return render_file(Path(templates_dir) / "partials" / f"{name}.html", f"templates/partials/{name}.html", **values)


def _join(parts):
    return Markup("\n".join(parts))


def _tile(templates_dir, metric):
    t = metrics_view.tile_values(metric)
    unit = Markup("<small>%s</small>" % escape(t["unit"])) if t["unit"] else Markup("")
    return _partial(
        templates_dir, "metric-tile", id=t["id"], label=t["label"], value=t["value"], unit=unit,
        val_class=" val-none" if t["none"] else "", cat_class=t["cat_class"], cat_label=t["cat_label"],
        period=t["period"], note=t["note"],
    )


def layout(templates_dir, site, current_href, page_title, status_state, main):
    """全ページの殻。ナビ（site.json の sections）と稼働の状態を埋める。"""
    nav = _join(
        _partial(
            templates_dir, "nav-item", href=s["href"], label=s["label"],
            current=Markup(' aria-current="page"') if s["href"] == current_href else Markup(""),
        )
        for s in site["sections"]
    )
    return render_file(
        Path(templates_dir) / "layout.html", "templates/layout.html",
        title=f"{page_title} — {site['site_name']}", description=site["description"],
        nav=nav, status_state=status_state, main=main,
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
    facts =_join(_partial(templates_dir, "fact", label=f["label"], value=f["value"]) for f in status["facts"])
    features = _join(_partial(templates_dir, "feature", title=f["title"], text=f["text"]) for f in overview["features"])
    links = _join(
        _partial(templates_dir, "section-link", href=s["href"], label=s["label"], summary=s["summary"])
        for s in site["sections"] if s["href"] != "index.html"
    )
    main = render_file(
        Path(templates_dir) / "index.html", "templates/index.html",
        title=overview["title"], tagline=overview["tagline"], concept=concept, status_state=status["state"],
        facts=facts, status_tiles=_join(status_tiles), tiles=_join(tiles), developer_name=developer["name"], developer_years=developer["years"],
        features=features, section_links=links,
    )
    return layout(templates_dir, site, "index.html", "Overview", status["state"], main)
