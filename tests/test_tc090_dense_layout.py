"""TC-090: 密度が高くても読める作り（FR-054・REQ-146）。
- ビルドの結果の検査（`--dist`）: Metrics の定義・取得元・注記が `<details>` の中・表が横にスクロールする囲みの中・
  構成図が 639px 未満で縦の図に切り替わる（TC-040 と同じ幅）。
- 余白の段の点検（`scripts/checks/spacing-scale.sh`）: px を直に書いた 7px 以上の余白が 4〜48px の段の中にある。
失敗の出力はファイルと項目だけで、中身を出さない。"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, ROOT, build_pages, run_dist

CSS = ROOT / "assets" / "style.css"
LINE = re.compile(r"^.+: \$: dist$")
SPACING_LINE = re.compile(r"^TC-090: .+: (?:段の外の余白|段の定義がない|段の定義が違う)（\d+ 行）$")
MARKER = "FAKE-CSS-MARKER"


def run_script(path=None):
    cmd = ["sh", "scripts/checks/spacing-scale.sh"] + ([str(path)] if path is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return p.returncode, p.stderr


class Tc090DenseLayoutDist(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _sub(self, page, pattern, repl="", count=1):
        p = self.dist / page
        text = p.read_text(encoding="utf-8")
        new, n = re.subn(pattern, repl, text, count=count, flags=re.S)
        self.assertGreaterEqual(n, 1, pattern)
        p.write_text(new, encoding="utf-8")

    def _expect(self, name):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / name}: $: dist"])
        self.assertRegex(err.strip(), LINE)

    def test_tc090_real_build_passes(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        metrics = (self.dist / "metrics.html").read_text(encoding="utf-8")
        self.assertIn("<details><summary>定義・分母と分子・取得元・注記</summary><dl class=\"mdef\">", metrics)
        self.assertIn('<div class="scroll"><table>', (self.dist / "developer.html").read_text(encoding="utf-8"))

    def test_tc090_definition_outside_details_fails(self):
        self._sub("metrics.html", r"<details><summary>定義・分母と分子・取得元・注記</summary>(<dl class=\"mdef\">.*?</dl>)</details>", r"\1")
        self._expect("metrics.html")

    def test_tc090_definition_missing_a_label_fails(self):
        self._sub("metrics.html", r"<div><dt>取得元</dt><dd>.*?</dd></div>", "")
        self._expect("metrics.html")

    def test_tc090_table_without_scroll_wrapper_fails(self):
        self._sub("developer.html", r'<div class="scroll">(<table>.*?</table>)</div>', r"\1")
        self._expect("developer.html")

    def test_tc090_trend_table_without_scroll_wrapper_fails(self):
        self._sub("metrics.html", r'<div class="scroll">(<table>.*?</table>)</div>', r"\1")
        self._expect("metrics.html")

    def test_tc090_narrow_diagram_rule_missing_fails(self):
        p = self.dist / "style.css"
        text = p.read_text(encoding="utf-8")
        self.assertIn("  .arch-narrow { display: block; }\n", text)
        p.write_text(text.replace("  .arch-narrow { display: block; }\n", ""), encoding="utf-8")
        self._expect("style.css")

    def test_tc090_narrow_rule_outside_639px_block_fails(self):
        p = self.dist / "style.css"
        text = p.read_text(encoding="utf-8")
        p.write_text(text.replace("(max-width: 639px)", "(max-width: 700px)"), encoding="utf-8")
        self._expect("style.css")

    def test_tc090_scroll_without_overflow_fails(self):
        p = self.dist / "style.css"
        text = p.read_text(encoding="utf-8")
        self.assertIn(".scroll { overflow-x: auto;", text)
        p.write_text(text.replace(".scroll { overflow-x: auto;", ".scroll { overflow-x: visible;"), encoding="utf-8")
        self._expect("style.css")

    def test_tc090_narrow_svg_missing_fails(self):
        self._sub("architecture.html", r'<svg class="arch arch-narrow".*?</svg>')
        self._expect("architecture.html")


class Tc090SpacingScale(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = CSS.read_text(encoding="utf-8")

    def _css(self, text):
        p = self.tmp / "style.css"
        p.write_text(text, encoding="utf-8")
        return p

    def test_tc090_real_css_passes(self):
        self.assertEqual(run_script(), (0, ""))
        self.assertIn("calc(var(--s5) - 2px)", self.text)
        self.assertIn("margin-left: calc(var(--s3) - 2px)", self.text)

    def test_tc090_allowed_forms_pass(self):
        extra = (
            ".x { padding: 0 6px; }", ".x { margin: 2px 5px; }", ".x { margin-left: 8px; padding: 16px 24px 32px 48px; }",
            ".x { gap: 12px; row-gap: 8px; column-gap: 4px; }", ".x { width: 22px; height: 22px; }",
            ".x { margin: calc(var(--s5) - 2px); }", ".x { margin: -8px; }",
            "/* .x { margin-left: 22px; } */", ".x { content: \"margin: 22px;\"; }",
            ":root { --gap-odd: 22px; }",
        )
        for add in extra:
            with self.subTest(add=add):
                self.assertEqual(run_script(self._css(self.text + "\n" + add + "\n")), (0, ""))

    def test_tc090_each_forbidden_form_fails(self):
        cases = (
            ".%s { padding-left: 22px; }", ".%s { margin-left: 10px; }", ".%s { margin: 20px; }",
            ".%s { padding: 7px; }", ".%s { margin-left: -22px; }", ".%s { gap: 9px; }",
            ".%s { row-gap: 14px; }", ".%s { column-gap: 40px; }", ".%s { margin: 0 auto 0 52px; }",
            ".%s { padding: calc(var(--s2) + 20px); }",
        )
        for rule in cases:
            with self.subTest(rule=rule):
                code, err = run_script(self._css(self.text + "\n" + (rule % MARKER) + "\n"))
                self.assertEqual(code, 1)
                lines = err.strip().splitlines()
                self.assertEqual(len(lines), 1)
                self.assertRegex(lines[0], SPACING_LINE)
                self.assertNotIn(MARKER, err)
                self.assertNotIn(rule.split("{")[1].strip(" }"), err)

    def test_tc090_changed_scale_fails(self):
        self.assertIn("--s5: 24px;", self.text)
        code, err = run_script(self._css(self.text.replace("--s5: 24px;", "--s5: 22px;")))
        self.assertEqual(code, 1)
        self.assertRegex(err.strip(), SPACING_LINE)
        self.assertIn("段の定義が違う", err)
        code, err = run_script(self._css(self.text.replace("--s7: 48px;", "")))
        self.assertEqual(code, 1)
        self.assertIn("段の定義がない", err)

    def test_tc090_missing_file_and_symlink_fail(self):
        code, err = run_script(self.tmp / "none.css")
        self.assertEqual((code, "ファイルがない" in err), (1, True))
        link = self.tmp / "link.css"
        link.symlink_to(CSS)
        code, err = run_script(link)
        self.assertEqual((code, "記号リンク" in err), (1, True))


if __name__ == "__main__":
    unittest.main()
