"""Developer（developer.html）の生成（標準ライブラリだけ）。

出どころ: `developer.json`（表示名・連絡先（https のリンクだけ。ADR 0017。`mailto:`・`tel:` を作る経路は持たない）・年数・領域・役割・工程・開発経験・リード・技術スタック・強みと関心。.ai/db.md 3.1）・
`overview.json`（稼働の状態）・`templates/site.json`（ナビ）。公開前検証を通ったあとのデータを読む。並びはファイルの順。
頭文字は表示名の最後の語の 1 文字目 [assumed]。
"""
from pathlib import Path

from tools.build import updates_view
from tools.build.page import join, layout, load_json, load_site, partial
from tools.build.render import Markup, render_file


def _initial(name):
    words = name.split()
    return words[-1][0] if words else ""


def _work(templates_dir, title, rows):
    return partial(
        templates_dir, "work", title=title,
        rows=join(partial(templates_dir, "fact", label=label, value=value) for label, value in rows),
    )


def build_developer(content_dir, templates_dir):
    """developer.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    data = load_json(content_dir / "developer.json")
    status_state = load_json(content_dir / "overview.json")["status"]["state"]
    site = load_site(templates_dir)

    def chips(items):
        return join(partial(templates_dir, "chip", text=t) for t in items)

    main = render_file(
        Path(templates_dir) / "developer.html", "templates/developer.html",
        initial=_initial(data["name"]), name=data["name"],
        contacts=Markup("・".join(partial(templates_dir, "contact-link", label=c["label"], url=c["url"])
                                 for c in data["contacts"])),
        years=data["years"], areas="・".join(data["areas"]),
        bonus_role=join(partial(templates_dir, "comp", role=r["title"], description=r["text"])
                        for r in data["bonus_role"]),
        phases=join(partial(templates_dir, "phase-row", phase=p["phase"], years=p["years"], summary=p["summary"])
                    for p in data["phases"]),
        experience=join(_work(templates_dir, e["summary"], (
            ("担当", e["scope"]), ("技術", e["tech"]), ("規模", e["scale"]), ("成果", e["result"])))
            for e in data["experience"]),
        leadership=join(_work(templates_dir, e["summary"], (("規模", e["scale"]), ("成果", e["result"])))
                        for e in data["leadership"]),
        stack=join(partial(templates_dir, "fact", label=s["category"], value=s["text"]) for s in data["stack"]),
        strengths=chips(data["strengths"]), interests=chips(data["interests"]),
    )
    records = updates_view.load_records(content_dir, site)
    return layout(templates_dir, site, "developer.html", "Developer", status_state, main, records)
