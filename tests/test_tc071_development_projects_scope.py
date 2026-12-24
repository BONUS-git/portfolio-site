"""TC-071: Development の一覧の範囲（G-006・OQ-006・FR-034）。架空のプロジェクト 2 件（名前を伏せた 1 件を含む）が
検証・ページの生成・ビルドの結果の検査を通ること、URL の欄を足すとスキーマが断ること、内部のホストの URL は C4 が断ることを確かめる。
偽の値は文字列をつないで組み立てる（S-16 がテストも読む）。"""
import unittest

from tests.support import build_pages, dump, load, run_dist, run_verify, temp_content

OPEN_NAME = "架空の公開プロジェクト"
HIDDEN_NAME = "非公開の取り組み（架空の自動化）"
FAKE_URL = "https" + "://" + "example.invalid/fake-repo"
INTERNAL_URL = "https" + "://" + "build-box" + "." + "internal" + "/fake-repo"


def fake_development():
    return {
        "projects": [
            {"name": OPEN_NAME, "summary": "公開できる範囲を架空に書いた例です。", "status": "active", "progress": 30},
            {"name": HIDDEN_NAME, "summary": "名前を伏せた架空の取り組みの例です。", "status": "done", "progress": 100},
        ],
        "history": [
            {"date": "2026-12-10", "project": OPEN_NAME, "kind": "done", "title": "架空の作業を完了した"},
            {"date": "2026-12-11", "project": HIDDEN_NAME, "kind": "done", "title": "架空の作業を完了した"},
        ],
        "next": [
            {"when": "2027-01 上旬", "project": OPEN_NAME, "text": "架空の次の予定"},
            {"when": "2027-01 中旬", "project": HIDDEN_NAME, "text": "架空の次の予定"},
        ],
    }


class Tc071DevelopmentProjectsScope(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)
        self.path = self.dir / "development.json"
        dump(self.path, fake_development())

    def _edit(self, edit):
        v = load(self.path)
        edit(v)
        dump(self.path, v)
        return run_verify(self.dir)

    def test_tc071_two_projects_with_a_hidden_name_pass_everything(self):
        self.assertEqual(run_verify(self.dir), (0, ""))
        out, cleanup = build_pages(self.dir)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "development.html").read_text(encoding="utf-8")
        self.assertIn(OPEN_NAME, page)
        self.assertIn(HIDDEN_NAME, page)

    def test_tc071_url_field_fails_schema(self):
        cases = {
            "projects": lambda v: v["projects"][1].update(url=FAKE_URL),
            "history": lambda v: v["history"][1].update(url=FAKE_URL),
            "next": lambda v: v["next"][1].update(url=FAKE_URL),
        }
        for name, edit in cases.items():
            with self.subTest(section=name):
                code, err = self._edit(edit)
                self.assertEqual(code, 1)
                self.assertTrue(any("development.json" in l and "スキーマ" in l for l in err.splitlines()), err)
                self.assertNotIn(FAKE_URL, err)
                self.assertNotIn("example.invalid", err)

    def test_tc071_internal_host_url_in_summary_fails_c4(self):
        code, err = self._edit(lambda v: v["projects"][1].update(summary="架空の置き場 " + INTERNAL_URL))
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("development.json: $.projects[1].summary: C4") for l in err.splitlines()), err)
        self.assertNotIn(INTERNAL_URL, err)
        self.assertNotIn("build-box", err)


if __name__ == "__main__":
    unittest.main()
