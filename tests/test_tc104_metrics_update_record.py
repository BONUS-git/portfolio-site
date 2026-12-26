"""TC-104: メトリクスの更新の記録（FR-058）。`section: metrics` の記録が検証・生成を通って更新履歴に出ること、
手順の文書の節の点検、値の誇張が C7 で失敗することを確かめる。"""
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT, build_pages, dump, load, run_dist, run_verify, temp_content
from tests.test_tc038_bonus_update_doc import run_check

DOC = ROOT / "docs" / "bonus-update.md"
HEADING = "## Metrics の更新の記録"
WORDS = ("section: metrics", "期間", "取得元", "content/updates.json", "FR-058")
SUMMARY = "架空の指標の値と期間と取得元を更新しました。"


class Tc104MetricsUpdateRecord(unittest.TestCase):
    def _content(self):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        return d

    def test_tc104_metrics_record_passes_and_shows_in_the_updates_page(self):
        d = self._content()
        records = load(d / "updates.json")
        records.append({"at": "2026-12-20T12:00:00+09:00", "section": "metrics", "summary": SUMMARY, "verification": "passed"})
        dump(d / "updates.json", records)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "updates.html").read_text(encoding="utf-8")
        self.assertIn(SUMMARY, page)
        self.assertIn('href="metrics.html"', page)

    def test_tc104_doc_section_is_checked(self):
        self.assertEqual(run_check(DOC), (0, "", ""))
        text = DOC.read_text(encoding="utf-8")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = Path(tmp.name) / "bonus-update.md"
        p.write_text(text.replace(HEADING + "\n", ""), encoding="utf-8")
        code, out, err = run_check(p)
        self.assertEqual(code, 1)
        self.assertIn(f": {HEADING}: 節がない", err)
        start = text.index(HEADING + "\n")
        end = text.find("\n## ", start + 1)
        end = len(text) if end < 0 else end
        body = text[start:end]
        for w in WORDS:
            with self.subTest(word=w):
                self.assertIn(w, body)
                p.write_text(text[:start] + body.replace(w, "") + text[end:], encoding="utf-8")
                code, out, err = run_check(p)
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)

    def test_tc104_exaggerated_values_fail_c7(self):
        cases = {
            "value-on-not-measured": (lambda m: m[3].update(value=1), "$.metrics[3].value"),
            "blank-period": (lambda m: m[0].update(period="   "), "$.metrics[0].period"),
        }
        for name, (edit, path) in cases.items():
            with self.subTest(name=name):
                d = self._content()
                v = load(d / "metrics.json")
                edit(v["metrics"])
                dump(d / "metrics.json", v)
                code, err = run_verify(d)
                self.assertEqual(code, 1)
                self.assertIn(f"metrics.json: {path}: C7", err)


if __name__ == "__main__":
    unittest.main()
