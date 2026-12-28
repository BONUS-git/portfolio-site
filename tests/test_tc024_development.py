import html
import re
import unittest

from tests.support import CONTENT, build_pages, dump, load, run_dist, run_verify, temp_content
from tools.build.development import KINDS

TRICKY = 'A < B & "C"'
ESCAPED = "A &lt; B &amp; &quot;C&quot;"
TIMES = re.compile(r'<li class="tl-item [^"]*"><time datetime="([^"]+)"')


def make_data(n, state_cycle=("active", "done")):
    """プロジェクトが n 件の一時のデータ。各プロジェクトに履歴 2 件（完了・課題）と次の予定 1 件（最後のプロジェクトは無し）。"""
    names = [f"プロジェクト {chr(65 + i)}" for i in range(n)]
    data = {"projects": [], "history": [], "next": []}
    for i, name in enumerate(names):
        data["projects"].append({
            "name": name, "summary": f"概要 {i}（架空）", "status": state_cycle[i % len(state_cycle)],
            "progress": 100 if state_cycle[i % len(state_cycle)] == "done" else 10 + i * 30,
        })
        data["history"].append({"date": f"2026-11-{10 + i:02d}", "project": name, "kind": "done", "title": f"完了の作業 {i}（架空）"})
        data["history"].append({
            "date": f"2026-12-{10 + i:02d}", "project": name, "kind": "issue", "title": f"課題 {i}（架空）",
            "resolution": f"解決 {i}（架空）",
        })
        if i < n - 1:
            data["next"].append({"when": "2026-12 下旬", "project": name, "text": f"次の作業 {i}（架空）"})
    return data


class Tc024Development(unittest.TestCase):
    def _content(self, data):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "development.json", data)
        return d

    def _page(self, d):
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        return (out / "development.html").read_text(encoding="utf-8")

    def test_tc024_sample_flows_through_verify_build_and_dist_check(self):
        page = self._page(CONTENT)
        dev = load(CONTENT / "development.json")
        for p in dev["projects"]:
            self.assertIn(f"<h3>{html.escape(p['name'])}</h3>", page)
            self.assertIn(f"<p>{html.escape(p['summary'])}</p>", page)
            self.assertIn(f'aria-label="進捗 {p["progress"]}%"', page)
            self.assertIn(f"style=\"width:{p['progress']}%\"", page)
        for p in dev["projects"]:
            label = {"active": ("state-wip", "開発中"), "done": ("state-done", "完了")}[p["status"]]
            self.assertIn(f'<span class="state {label[0]}">{label[1]}</span>', page)
            first = next((n["text"] for n in dev["next"] if n["project"] == p["name"]), None)
            self.assertIn(f"次の予定: {html.escape(first) if first is not None else '—'}", page)
        for h in dev["history"]:
            self.assertIn(f'<time datetime="{h["date"]}">{h["date"]}</time>', page)
            self.assertIn(html.escape(h["title"]), page)
            cls = KINDS[h["kind"]].replace("timeline-", "tl-")
            self.assertIn(f'class="tl-item {cls}"', page)
            if h["kind"] == "issue":
                self.assertIn(f'<span class="small-label">解決</span>{html.escape(h["resolution"])}', page)
            elif h["kind"] == "intervention":
                self.assertIn(f'<span class="small-label">決めたこと</span>{html.escape(h["resolution"])}', page)
        for n in dev["next"]:
            self.assertIn(f'<span class="when">{html.escape(n["when"])}</span> <strong>{html.escape(n["project"])}</strong> {html.escape(n["text"])}', page)
        # 時系列は日付の新しい順
        dates = TIMES.findall(page)
        self.assertEqual(dates, sorted((h["date"] for h in dev["history"]), reverse=True))
        # 殻: ナビの現在地・稼働の状態
        self.assertIn('<a href="development.html" aria-current="page">Development</a>', page)
        self.assertIn(html.escape(load(CONTENT / "overview.json")["status"]["state"]), page)

    def test_tc024_fixture_shows_wip_both_history_kinds_and_reorders_by_date(self):
        data = make_data(3)
        page = self._page(self._content(data))
        self.assertIn("state-wip", page)
        self.assertIn("tl-done", page)
        self.assertIn("tl-issue", page)
        dates = TIMES.findall(page)
        self.assertNotEqual(dates, [h["date"] for h in data["history"]])
        self.assertEqual(dates, sorted((h["date"] for h in data["history"]), reverse=True))

    def test_tc024_zero_projects_shows_empty_sentences(self):
        page = self._page(self._content(make_data(0)))
        self.assertEqual(page.count('class="project"'), 0)
        self.assertEqual(TIMES.findall(page), [])
        self.assertEqual(page.count('class="small empty"'), 3)
        self.assertIn("<h1>Development</h1>", page)

    def test_tc024_one_project(self):
        data = make_data(1)
        page = self._page(self._content(data))
        self.assertEqual(page.count('class="project"'), 1)
        self.assertEqual(page.count('class="small empty"'), 1)  # 次の予定だけが 0 件
        self.assertIn("次の予定: —", page)
        self.assertEqual(TIMES.findall(page), ["2026-12-10", "2026-11-10"])

    def test_tc024_three_projects_keep_items_and_time_order(self):
        data = make_data(3)
        page = self._page(self._content(data))
        self.assertEqual(page.count('class="project"'), 3)
        self.assertEqual(page.count('class="small empty"'), 0)
        for i, p in enumerate(data["projects"]):
            self.assertIn(f"<h3>{p['name']}</h3>", page)
            self.assertIn(f"進捗 {p['progress']}%", page)
        # 状態の札: active は開発中、done は完了
        self.assertEqual(page.count("state-wip"), 2)
        self.assertEqual(page.count('<span class="state state-done">完了</span>'), 1)
        # 最後のプロジェクトは次の予定がない
        self.assertEqual(page.count("次の予定: —"), 1)
        self.assertEqual(TIMES.findall(page), sorted((h["date"] for h in data["history"]), reverse=True))

    def test_tc024_same_date_keeps_file_order(self):
        data = make_data(2)
        for h in data["history"]:
            h["date"] = "2026-12-01"
        page = self._page(self._content(data))
        titles = re.findall(r'<p class="tl-title">(?:<span class="small-label">課題</span>)?([^<]+)</p>', page)
        self.assertEqual(titles, [h["title"] for h in data["history"]])

    def test_tc024_values_with_markup_characters_are_escaped(self):
        data = make_data(2)
        old = data["projects"][0]["name"]
        data["projects"][0]["name"] = TRICKY
        data["projects"][0]["summary"] = TRICKY
        for h in data["history"]:
            if h["project"] == old:
                h["project"] = TRICKY
                h["title"] = TRICKY
                if h["kind"] == "issue":
                    h["resolution"] = TRICKY
        for n in data["next"]:
            if n["project"] == old:
                n["project"] = TRICKY
                n["text"] = TRICKY
                n["when"] = TRICKY
        page = self._page(self._content(data))
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(page.count(ESCAPED), 10)

    def test_tc024_progress_out_of_range_or_wrong_type_fails_schema(self):
        for bad in (-1, 101, 40.5, "40", True, None):
            with self.subTest(progress=bad):
                data = make_data(1)
                data["projects"][0]["progress"] = bad
                code, err = run_verify(self._content(data))
                self.assertEqual(code, 1)
                self.assertIn("development.json: $.projects[0].progress: スキーマ", err.splitlines()[0])
        for ok in (0, 100):
            with self.subTest(progress=ok):
                data = make_data(1)
                data["projects"][0]["progress"] = ok
                self.assertEqual(run_verify(self._content(data)), (0, ""))

    def test_tc024_bad_date_kind_or_missing_field_fails_schema(self):
        cases = {
            "date-form": (lambda d: d["history"][0].update(date="2026/12/01"), "$.history[0].date"),
            "date-calendar": (lambda d: d["history"][0].update(date="2026-13-40"), "$.history[0].date"),
            "kind": (lambda d: d["history"][0].update(kind="other"), "$.history[0].kind"),
            "missing-next-text": (lambda d: d["next"][0].pop("text"), "$.next[0]"),
            "missing-history": (lambda d: d.pop("history"), "$"),
        }
        for name, (edit, path) in cases.items():
            with self.subTest(name=name):
                data = make_data(2)
                edit(data)
                code, err = run_verify(self._content(data))
                self.assertEqual(code, 1)
                self.assertIn(f"development.json: {path}: スキーマ", err)

    def test_tc024_reference_rules_fail_with_schema_lines(self):
        cases = {
            "duplicate-name": (lambda d: d["projects"][1].update(name=d["projects"][0]["name"]), "$.projects[1].name"),
            "unknown-history-project": (lambda d: d["history"][0].update(project="プロジェクト Z"), "$.history[0].project"),
            "unknown-next-project": (lambda d: d["next"][0].update(project="プロジェクト Z"), "$.next[0].project"),
            "issue-without-resolution": (lambda d: d["history"][1].pop("resolution"), "$.history[1]"),
            "done-with-resolution": (lambda d: d["history"][0].update(resolution="解決（架空）"), "$.history[0].resolution"),
        }
        for name, (edit, path) in cases.items():
            with self.subTest(name=name):
                data = make_data(3)
                edit(data)
                d = self._content(data)
                code, err = run_verify(d)
                self.assertEqual(code, 1)
                self.assertIn(f"development.json: {path}: スキーマ", err)

    def test_tc024_dist_check_requires_development_page(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        (out / "development.html").unlink()
        code, err = run_dist(out)
        self.assertEqual(code, 1)
        self.assertIn("development.html: $: dist", err)


if __name__ == "__main__":
    unittest.main()
