"""更新の記録（updates.json）の読み込みと表示の部品（標準ライブラリだけ。.ai/db.md 3.2）。

並びは新しい順。同じ `at` はファイルの後ろの記録を先にする [assumed]。現在の時刻は読まない（同じ入力から同じ出力）。
表示は `YYYY-MM-DD HH:MM`（JST）、`<time>` の属性には `at` をそのまま入れる。
"""
import re
from pathlib import Path

from tools.build.page import join, load_json, partial
from tools.build.render import BuildError, Markup

AT_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+09:00$")
RECENT = 5


def load_records(content_dir, site):
    """新しい順の記録の一覧を返す。形の誤りは BuildError（欄のパスつき）。"""
    path = Path(content_dir) / "updates.json"
    data = load_json(path)
    if not isinstance(data, list):
        raise BuildError("updates.json", "$")
    # section は schema/updates.schema.json の enum と同じ 5 つだけ（index・updates は受け付けない）
    hrefs = {s["href"].removesuffix(".html"): (s["href"], s["label"]) for s in site["sections"]
             if s["href"] not in ("index.html", "updates.html")}
    hrefs["overview"] = ("index.html", next(s["label"] for s in site["sections"] if s["href"] == "index.html"))
    records = []
    for i, r in enumerate(data):
        if not isinstance(r, dict):
            raise BuildError("updates.json", f"$[{i}]")
        if r.get("verification") != "passed":
            raise BuildError("updates.json", f"$[{i}].verification")
        at = r.get("at")
        if not isinstance(at, str) or not AT_PATTERN.match(at):
            raise BuildError("updates.json", f"$[{i}].at")
        summary = r.get("summary")
        if not isinstance(summary, str):
            raise BuildError("updates.json", f"$[{i}].summary")
        if r.get("section") not in hrefs:
            raise BuildError("updates.json", f"$[{i}].section")
        href, label = hrefs[r["section"]]
        records.append({"order": i, "at": at, "shown": f"{at[:10]} {at[11:16]}", "summary": summary,
                        "href": href, "label": label})
    # 同じ時刻はファイルの後ろが先。at は同じ +09:00 の固定の形なので文字列の順が時刻の順
    records.sort(key=lambda r: (r["at"], r["order"]), reverse=True)
    return records


def last_time(templates_dir, records):
    """最終更新の `<time>`（0 件は「まだありません」）。"""
    if not records:
        return Markup("まだありません")
    return partial(templates_dir, "time", at=records[0]["at"], shown=records[0]["shown"])


def rail(templates_dir, records):
    """「最近の更新」の一覧（新しい 5 件）。0 件は <ol> を出さない。"""
    if not records:
        return partial(templates_dir, "empty", text="まだ更新はありません。")
    items = join(partial(templates_dir, "rail-item", at=r["at"], shown=r["shown"], summary=r["summary"],
                         href=r["href"], label=r["label"]) for r in records[:RECENT])
    return Markup('    <ol class="rail-list">\n%s\n    </ol>' % items)


def history(templates_dir, records):
    """更新履歴の全件の一覧。"""
    if not records:
        return partial(templates_dir, "empty", text="まだ更新はありません。")
    items = join(partial(templates_dir, "update-item", at=r["at"], shown=r["shown"], summary=r["summary"],
                         href=r["href"], label=r["label"]) for r in records)
    return Markup('  <ol class="ulist">\n%s\n  </ol>' % items)
