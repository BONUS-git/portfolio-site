"""ページの生成の共通の部品（標準ライブラリだけ）: JSON の読み込み・部品のテンプレート・全ページの殻。"""
import json
from pathlib import Path

from tools.build.render import BuildError, Markup, render_file


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise BuildError(path, "$") from None


def load_site(templates_dir):
    return load_json(Path(templates_dir) / "site.json")


def partial(templates_dir, name, /, **values):
    """位置だけの引数にして、`name` などの値の名前とぶつからないようにする。"""
    return render_file(Path(templates_dir) / "partials" / f"{name}.html", f"templates/partials/{name}.html", **values)


def join(parts):
    return Markup("\n".join(parts))


def layout(templates_dir, site, current_href, page_title, status_state, main, records):
    """全ページの殻。ナビ（site.json の sections）・稼働の状態・「最近の更新」と最終更新日時（records。新しい順）を埋める。"""
    from tools.build import updates_view  # updates_view が page を読むので、ここで読む

    nav = join(
        partial(
            templates_dir, "nav-item", href=s["href"], label=s["label"],
            current=Markup(' aria-current="page"') if s["href"] == current_href else Markup(""),
        )
        for s in site["sections"]
    )
    base_url, og_image = site["base_url"], site["og_image"]
    if not (isinstance(base_url, str) and base_url.startswith("https://") and base_url.endswith("/")):
        raise BuildError("templates/site.json", "$.base_url")
    if not (isinstance(og_image, str) and og_image and not any(c in og_image for c in "/:") and ".." not in og_image):
        raise BuildError("templates/site.json", "$.og_image")
    # ページごとの説明: セクションの summary とサイトの説明をつなぐ [assumed]
    summary = next((s["summary"] for s in site["sections"] if s["href"] == current_href), None)
    description = f"{summary}。{site['description']}" if summary else site["description"]
    og_url = base_url if current_href == "index.html" else base_url + current_href
    return render_file(
        Path(templates_dir) / "layout.html", "templates/layout.html",
        title=f"{page_title} — {site['site_name']}", description=description,
        site_name=site["site_name"], og_url=og_url, og_image=base_url + og_image,
        nav=nav, status_state=status_state, main=main,
        last=updates_view.last_time(templates_dir, records), rail=updates_view.rail(templates_dir, records),
        foot_last=Markup("最終更新 %s（JST）・" % updates_view.last_time(templates_dir, records)) if records else Markup(""),
    )
