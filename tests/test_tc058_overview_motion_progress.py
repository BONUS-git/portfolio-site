import html
import re
import unittest

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_dist, run_verify, temp_content

TRICKY = 'A < B & "C"'
ESCAPED = "A &lt; B &amp; &quot;C&quot;"
EMPTY_HISTORY = "公開できる開発の履歴は、まだありません。"
EMPTY_PROJECTS = "公開できるプロジェクトは、まだありません。"
STATE_LABEL = {"active": "開発中", "done": "完了"}


def _motion(page):
    """「いまの動き」の節の HTML。"""
    return page.split('id="h-motion"', 1)[1].split("</section>", 1)[0]


def _projects(page):
    """プロジェクトの panel の HTML。"""
    return page.split('class="panel panel-projects"', 1)[1].split("</section>", 1)[0]


class Tc058OverviewMotionProgress(unittest.TestCase):
    def test_tc058_real_overview_shows_motion_and_progress_from_development_json(self):
        self._motion_and_progress(CONTENT, strict_cut=False)

    def test_tc058_fixture_overview_shows_motion_and_progress_from_development_json(self):
        self._motion_and_progress(SAMPLE, strict_cut=True)

    def _motion_and_progress(self, root, strict_cut):
        self.assertEqual(run_verify(root), (0, ""))
        out, cleanup = build_pages(root)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "index.html").read_text(encoding="utf-8")
        dev = load(root / "development.json")
        motion = _motion(page)
        # 日付の新しい順の先頭 4 件だけ
        newest = sorted((h["date"] for h in dev["history"]), reverse=True)
        dates = re.findall(r'<time datetime="([^"]+)"', motion)
        self.assertEqual(dates, newest[:4])
        if strict_cut:  # 同じ日付が重なる本物では、4 件より古い日付の不在は言えない
            for old in newest[4:]:
                self.assertNotIn(old, motion)
        self.assertIn('<a href="development.html">開発の履歴をすべて見る</a>', motion)
        # プロジェクトの進捗
        panel = _projects(page)
        for p in dev["projects"]:
            self.assertIn(f"<h3>{html.escape(p['name'])}</h3>", panel)
            self.assertIn(STATE_LABEL[p["status"]], panel)
            self.assertIn(html.escape(p["summary"]), panel)
            self.assertIn(f'aria-label="進捗 {p["progress"]}%"', panel)
            self.assertIn(f'style="width:{p["progress"]}%"', panel)

    def test_tc058_values_with_markup_characters_are_escaped(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "development.json"
        v = load(p)
        v["projects"][0]["name"] = TRICKY
        v["projects"][0]["summary"] = TRICKY
        for h in v["history"]:
            h["project"] = TRICKY
        for n in v["next"]:
            n["project"] = TRICKY
        for h in v["history"]:
            if h["date"] in ("2026-12-12", "2026-12-08"):
                h["title"] = TRICKY
            if h["date"] == "2026-12-03":
                h["title"] = TRICKY
                h["resolution"] = TRICKY
        dump(p, v)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn(ESCAPED, _motion(page))
        self.assertIn(ESCAPED, _projects(page))
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(_motion(page).count(ESCAPED), 8)
        self.assertGreaterEqual(_projects(page).count(ESCAPED), 2)

    def test_tc058_same_date_keeps_file_order_and_limit_is_four(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "development.json"
        v = load(p)
        name = v["projects"][0]["name"]
        v["history"] = [
            {"date": "2026-12-10", "project": name, "kind": "done", "title": f"同じ日の項目 {n}（架空）"}
            for n in range(1, 7)
        ]
        dump(p, v)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        motion = _motion((out / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(motion.count('class="tl-item'), 4)
        titles = re.findall(r"同じ日の項目 (\d)", motion)
        self.assertEqual(titles, ["1", "2", "3", "4"])

    def test_tc058_empty_history_and_projects_show_empty_text(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "development.json"
        v = load(p)
        v["projects"] = []
        v["history"] = []
        v["next"] = []
        dump(p, v)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn(EMPTY_HISTORY, _motion(page))
        self.assertIn(EMPTY_PROJECTS, _projects(page))
        self.assertNotIn('class="tl-item', page)


if __name__ == "__main__":
    unittest.main()
