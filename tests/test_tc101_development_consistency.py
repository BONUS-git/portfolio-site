"""TC-101: Development の整合の検査（FR-058）。`done` の `progress` は 100・`project` の名前は `projects` にあるもの。
失敗の出力は項目と欄のパスだけで、値を出さない。"""
import re
import unittest

from tests.support import build_pages, dump, run_dist, run_verify, temp_content
from tests.test_tc100_history_kinds import TEMPLATES, fake_development
from tools.build.development import build_development
from tools.build.render import BuildError

OTHER = "架空の別のプロジェクト"
TIMES = re.compile(r'<li class="tl-item [^"]*"><time datetime="([^"]+)"')


class Tc101DevelopmentConsistency(unittest.TestCase):
    def _content(self, data):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "development.json", data)
        return d

    def test_tc101_done_requires_progress_100(self):
        data = fake_development()
        data["projects"][0].update(status="done", progress=99)
        d = self._content(data)
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("development.json: $.projects[0].progress: スキーマ", err)
        with self.assertRaises(BuildError) as cm:
            build_development(d, TEMPLATES)
        self.assertEqual(cm.exception.path, "$.projects[0].progress")

    def test_tc101_done_with_100_and_active_with_any_progress_pass(self):
        for status, progress in (("done", 100), ("active", 0), ("active", 50), ("active", 100)):
            with self.subTest(status=status, progress=progress):
                data = fake_development()
                data["projects"][0].update(status=status, progress=progress)
                d = self._content(data)
                self.assertEqual(run_verify(d), (0, ""))
                out, cleanup = build_pages(d)
                self.addCleanup(cleanup)
                self.assertEqual(run_dist(out), (0, ""))

    def test_tc101_unknown_project_name_fails_and_same_name_passes(self):
        for section, i in (("history", 0), ("next", 0)):
            with self.subTest(section=section):
                data = fake_development()
                data[section][i]["project"] = OTHER
                code, err = run_verify(self._content(data))
                self.assertEqual(code, 1)
                self.assertIn(f"development.json: $.{section}[{i}].project: スキーマ", err)
                self.assertNotIn(OTHER, err)
        data = fake_development()
        data["projects"].append({"name": OTHER, "summary": "架空の概要です。", "status": "active", "progress": 10})
        data["history"][0]["project"] = OTHER
        data["next"][0]["project"] = OTHER
        self.assertEqual(run_verify(self._content(data)), (0, ""))

    def test_tc101_history_is_newest_first_and_same_day_keeps_file_order(self):
        data = fake_development()
        data["history"].reverse()  # ファイルの順は古い順ではない
        data["history"][0]["date"] = data["history"][1]["date"]  # 同じ日の 2 件
        d = self._content(data)
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        page = (out / "development.html").read_text(encoding="utf-8")
        dates = TIMES.findall(page)
        self.assertEqual(dates, sorted((h["date"] for h in data["history"]), reverse=True))
        titles = re.findall(r'<p class="tl-title">(?:<span class="small-label">課題</span>)?([^<]+)</p>', page)
        same = [h["title"] for h in data["history"][:2]]
        self.assertEqual([t for t in titles if t in same], same)

    def test_tc101_type_errors_fail_with_schema_lines(self):
        for bad in (101, -1, 40.5):
            with self.subTest(progress=bad):
                data = fake_development()
                data["projects"][0]["progress"] = bad
                code, err = run_verify(self._content(data))
                self.assertEqual(code, 1)
                self.assertIn("development.json: $.projects[0].progress: スキーマ", err)
        data = fake_development()
        data["projects"][0]["status"] = "bogus-status"
        code, err = run_verify(self._content(data))
        self.assertEqual(code, 1)
        self.assertIn("development.json: $.projects[0].status: スキーマ", err)
        self.assertNotIn("bogus-status", err)


if __name__ == "__main__":
    unittest.main()
