"""更新履歴（updates.html）の生成（標準ライブラリだけ）。

出どころ: `updates.json`（更新の記録。.ai/db.md 3.2）・`overview.json`（稼働の状態）・`templates/site.json`（ナビ）。
公開前検証を通ったあとのデータを読む。生成の側でも `verification` が `passed` であることを確かめる。
"""
from pathlib import Path

from tools.build import updates_view
from tools.build.page import layout, load_json, load_site
from tools.build.render import render_file


def build_updates(content_dir, templates_dir):
    """updates.html の文字列を返す。失敗は BuildError。"""
    content_dir = Path(content_dir)
    status_state = load_json(content_dir / "overview.json")["status"]["state"]
    site = load_site(templates_dir)
    records = updates_view.load_records(content_dir, site)
    main = render_file(
        Path(templates_dir) / "updates.html", "templates/updates.html",
        last=updates_view.last_time(templates_dir, records), history=updates_view.history(templates_dir, records),
    )
    return layout(templates_dir, site, "updates.html", "更新履歴", status_state, main, records)
