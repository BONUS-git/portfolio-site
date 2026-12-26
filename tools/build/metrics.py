"""Metrics（metrics.html）の生成（標準ライブラリだけ）。

出どころ: `metrics.json`（指標・推移・測定上の制約。.ai/db.md 3.1）・`overview.json`（稼働の状態）・
`templates/site.json`（ナビ）。公開前検証を通ったあとのデータを読む。
並び: 指標・推移はファイルの順。値・区分・注記の作り方は Overview の抜粋と同じ関数（`metrics_view`）を使う。
"""
from pathlib import Path

from tools.build import metrics_chart, metrics_view
from tools.build import updates_view
from tools.build.page import join, layout, load_json, load_site, partial
from tools.build.render import BuildError, Markup, escape, render_file

# 開発コストの決まり（OQ-003・FR-024）: 月ごとの合計・円・100 円単位。値が届くまでは未計測
COST_ID = "development-cost"
COST_MEASUREMENTS = ("measured", "estimated", "not-measured")
COST_UNIT = "円"
COST_STEP = 100
EMPTY_TEXT = {
    "metrics": "公開できる指標は、まだありません。",
    "trends": "推移を載せられる指標は、まだありません。",
    "limits": "公開する測定上の制約は、まだありません。",
}


def _section_body(templates_dir, key, items, wrap):
    """件数が 0 のときは空の文を出す。`wrap` は項目を包む HTML（`%s` の 1 か所に項目を入れる）。"""
    if not items:
        return partial(templates_dir, "empty", text=EMPTY_TEXT[key])
    return Markup(wrap % join(items))


def _bad_number(v):
    """有限でない数（Infinity・NaN・桁あふれ）か。図の計算が落ちる前に断る。"""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    try:
        f = float(v)
        return f != f or abs(f) == float("inf")  # math は tools/build で使えない（TC-007）
    except OverflowError:
        return True


def _cost_error(m):
    """開発コストが決まりを破った欄の名前（なければ None）。値は返さない。"""
    if m["measurement"] not in COST_MEASUREMENTS:
        return "measurement"
    if "trend" in m:
        return "trend"
    if m["measurement"] == "not-measured":
        return None  # value があれば、値のない区分の点検が断る
    v = m.get("value")
    if isinstance(v, bool) or not isinstance(v, int) or v < 0 or v % COST_STEP:
        return "value"
    if m.get("unit") != COST_UNIT:
        return "unit"
    return None


def _check(path, items):
    """値を持たない区分の指標が値か推移を持つとき、開発コストが決まりを破るとき、生成を断る（値は出さない）。"""
    for i, m in enumerate(items):
        base = f"$.metrics[{i}]"
        if m["measurement"] in metrics_view.NO_VALUE:
            for key in ("value", "trend"):
                if key in m:
                    raise BuildError(path, f"{base}.{key}")
        if _bad_number(m.get("value")):
            raise BuildError(path, f"{base}.value")
        for j, p in enumerate(m.get("trend", [])):
            if _bad_number(p["value"]):
                raise BuildError(path, f"{base}.trend[{j}].value")
        if m.get("trend"):
            try:
                metrics_chart.axis([p["value"] for p in m["trend"]])
            except ValueError:  # 値が大きすぎて図の軸を作れない
                raise BuildError(path, f"{base}.trend") from None
        if m["id"] == COST_ID:
            key = _cost_error(m)
            if key:
                raise BuildError(path, f"{base}.{key}")


def _card(templates_dir, metric):
    c = metrics_view.card_values(metric)
    unit = Markup("<small>%s</small>" % escape(c["unit"])) if c["unit"] else Markup("")
    if c["none"]:
        lead = Markup(escape(c["note"]))
    else:
        lead = Markup('<span class="small-label">分母と分子</span> %s' % escape(c["method"]))
    return partial(
        templates_dir, "metric-card", id=c["id"], label=c["label"], value=c["value"], unit=unit,
        val_class=" mval-none" if c["none"] else "", cat_class=c["cat_class"], cat_label=c["cat_label"],
        lead=lead, period=c["period"], definition=c["definition"], method=c["method"], source=c["source"],
        note=c["note"],
    )


def _trend(templates_dir, metric):
    unit = metric.get("unit", "")
    trend = metric["trend"]
    lo, _ = metrics_chart.axis([p["value"] for p in trend])
    cat_label = metrics_view.CATEGORIES[metric["measurement"]][0]
    caption = f"{metric['label']}（{cat_label}）。縦軸は {metrics_chart.num(lo)}{unit} から始まる。"
    return partial(
        templates_dir, "trend", id=metric["id"], label=metric["label"], caption=caption,
        svg=metrics_chart.svg(metric["id"], metric["label"], unit, trend),
        rows=metrics_chart.table_rows(unit, trend),
    )


def build_metrics(content_dir, templates_dir):
    """metrics.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    path = content_dir / "metrics.json"
    data = load_json(path)
    status_state = load_json(content_dir / "overview.json")["status"]["state"]
    site = load_site(templates_dir)
    items = data["metrics"]
    _check(path, items)

    cards = [_card(templates_dir, m) for m in items]
    trends = [
        _trend(templates_dir, m) for m in items
        if "trend" in m and m["measurement"] not in metrics_view.NO_VALUE
    ]
    limits = [partial(templates_dir, "limit", text=t) for t in data.get("limits", [])]
    for m in items:
        if m["measurement"] in metrics_view.NO_VALUE:
            cat_label = metrics_view.CATEGORIES[m["measurement"]][0]
            limits.append(partial(
                templates_dir, "limit", text=f"{m['label']}は{cat_label}です。値の代わりに注記だけを載せています。",
            ))

    main = render_file(
        Path(templates_dir) / "metrics.html", "templates/metrics.html",
        cards=_section_body(templates_dir, "metrics", cards, '    <ul class="mgrid">\n%s\n    </ul>'),
        trends=_section_body(templates_dir, "trends", trends, "%s"),
        limits=_section_body(templates_dir, "limits", limits, '    <ul class="limits">\n%s\n    </ul>'),
    )
    records = updates_view.load_records(content_dir, site)
    return layout(templates_dir, site, "metrics.html", "Metrics", status_state, main, records)
