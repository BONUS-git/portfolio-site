"""TC-100: 履歴の札（FR-058）。`feature`（題だけ）と `intervention`（題と `resolution`）の架空の行が、
公開前検証・ページの生成・ビルドの結果の検査を通り、札つきで出る。偽の値は文字列をつないで組み立てる（S-16 がテストも読む）。"""
import copy
import unittest

from tests.support import ROOT, build_pages, dump, run_build, run_dist, run_verify, temp_content
from tools.build.development import build_development
from tools.build.render import BuildError

TEMPLATES = ROOT / "templates"
PROJECT = "架空のプロジェクト"
FAKE_C1 = "AK" + "IA" + "ABCDEFGH12"
FAKE_C2 = "fake" + "@" + "example.invalid"
FAKE_C4 = "build-box" + "." + "internal"
FAKE_C5 = "AB" + "C-123"
FAKE_C6 = "d" + "b:5432"
FAKE_C3 = "FAKE" + "-" + "案件Z"  # 偽の拒否の一覧（tests/fixtures/deny-list.fake.txt）の語
FAKES = {"C1": FAKE_C1, "C2": FAKE_C2, "C3": FAKE_C3, "C4": FAKE_C4, "C5": FAKE_C5, "C6": FAKE_C6}


def fake_development():
    """履歴 4 種（done・issue・feature・intervention の順）のデータ。"""
    return {
        "projects": [{"name": PROJECT, "summary": "架空の概要です。", "status": "active", "progress": 50}],
        "history": [
            {"date": "2026-12-01", "project": PROJECT, "kind": "done", "title": "架空の作業を完了した"},
            {"date": "2026-12-02", "project": PROJECT, "kind": "issue", "title": "架空の課題", "resolution": "架空の解決"},
            {"date": "2026-12-03", "project": PROJECT, "kind": "feature", "title": "架空の新機能を足した"},
            {"date": "2026-12-04", "project": PROJECT, "kind": "intervention", "title": "架空の判断が要った",
             "resolution": "マスターが架空の方針に決めた"},
        ],
        "next": [{"when": "2027-01 上旬", "project": PROJECT, "text": "架空の次の予定"}],
    }


class Tc100HistoryKinds(unittest.TestCase):
    def _content(self, data):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "development.json", data)
        return d

    def _fails(self, data):
        code, err = run_verify(self._content(data))
        self.assertEqual(code, 1)
        return err

    def test_tc100_four_kinds_pass_everything_with_labels(self):
        d = self._content(fake_development())
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "development.html").read_text(encoding="utf-8")
        for cls, label in (("tl-done", "完了"), ("tl-issue", "課題と解決"), ("tl-feature", "新機能"), ("tl-intervention", "人の判断")):
            self.assertIn(f'class="tl-item {cls}"', page)
            self.assertIn(f'<span class="kind">{label}</span>', page)
        self.assertIn('<p class="tl-title">架空の新機能を足した</p>', page)
        self.assertIn('<span class="small-label">決めたこと</span>マスターが架空の方針に決めた', page)
        self.assertIn('<span class="small-label">解決</span>架空の解決', page)
        self.assertEqual(page.count("決めたこと"), 1)

    def test_tc100_intervention_without_resolution_fails(self):
        data = fake_development()
        del data["history"][3]["resolution"]
        err = self._fails(data)
        self.assertIn("development.json: $.history[3]: スキーマ", err)
        d = self._content(data)
        with self.assertRaises(BuildError) as cm:
            build_development(d, TEMPLATES)
        self.assertEqual(cm.exception.path, "$.history[3]")
        code, err = run_build(d, d.parent / "dist")
        self.assertNotEqual(code, 0)
        self.assertNotIn("マスター", err)

    def test_tc100_feature_with_resolution_fails(self):
        data = fake_development()
        data["history"][2]["resolution"] = "架空の解決"
        err = self._fails(data)
        self.assertIn("development.json: $.history[2].resolution: スキーマ", err)
        self.assertNotIn("架空の解決", err)

    def test_tc100_unknown_kind_fails_in_verify_and_build(self):
        data = fake_development()
        data["history"][2]["kind"] = "bogus-kind"
        err = self._fails(data)
        self.assertIn("development.json: $.history[2].kind: スキーマ", err)
        self.assertNotIn("bogus-kind", err)
        d = self._content(data)
        with self.assertRaises(BuildError) as cm:
            build_development(d, TEMPLATES)
        self.assertEqual(cm.exception.path, "$.history[2].kind")
        code, err = run_build(d, d.parent / "dist")
        self.assertNotEqual(code, 0)
        self.assertNotIn("bogus-kind", err)

    def test_tc100_fake_values_in_a_feature_title_fail_per_item(self):
        for item, fake in FAKES.items():
            with self.subTest(item=item):
                data = copy.deepcopy(fake_development())
                data["history"][2]["title"] = "架空の題 " + fake
                err = self._fails(data)
                self.assertIn(f"development.json: $.history[2].title: {item}", err)
                self.assertNotIn(fake, err)


if __name__ == "__main__":
    unittest.main()
