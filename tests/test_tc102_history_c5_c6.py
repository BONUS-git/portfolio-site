"""TC-102: 課題と解決の必須の欄と、履歴の文への C5・C6（FR-058）。偽の値は文字列をつないで組み立てる（S-16 がテストも読む）。
失敗の出力は項目と欄のパスだけで、値を出さない。"""
import unittest

from tests.support import build_pages, dump, run_dist, run_verify, temp_content
from tests.test_tc100_history_kinds import fake_development

FAKE_C5 = "AB" + "C-123"
FAKE_C6 = "d" + "b:5432"
# (入れる欄のパス, 履歴の添字, 欄の名前)。履歴は done・issue・feature・intervention の順
PLACES = (
    ("$.history[1].resolution", 1, "resolution"),
    ("$.history[2].title", 2, "title"),
    ("$.history[0].title", 0, "title"),
)


class Tc102HistoryC5C6(unittest.TestCase):
    def _content(self, data):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "development.json", data)
        return d

    def test_tc102_issue_without_resolution_fails(self):
        data = fake_development()
        del data["history"][1]["resolution"]
        code, err = run_verify(self._content(data))
        self.assertEqual(code, 1)
        self.assertIn("development.json: $.history[1]: スキーマ", err)

    def test_tc102_ticket_id_shape_fails_c5_and_port_shape_fails_c6(self):
        for item, fake in (("C5", FAKE_C5), ("C6", FAKE_C6)):
            for path, i, field in PLACES:
                with self.subTest(item=item, path=path):
                    data = fake_development()
                    data["history"][i][field] = "架空の文 " + fake
                    code, err = run_verify(self._content(data))
                    self.assertEqual(code, 1)
                    self.assertIn(f"development.json: {path}: {item}", err)
                    self.assertNotIn(fake, err)

    def test_tc102_sample_without_the_shapes_passes(self):
        d = self._content(fake_development())
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))


if __name__ == "__main__":
    unittest.main()
