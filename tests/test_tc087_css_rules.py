"""TC-087: assets/style.css の見た目の規則の点検（G-076。scripts/checks/css-rules.sh）。
影・グラデーションの文字・4px を超える角丸・カスタムプロパティの外の色・稼働中の点のほかの animation を断る。
本物の CSS を一時の場所に写して足す。失敗の出力は項目と行の番号だけで、CSS の中身を出さない。"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

CSS = ROOT / "assets" / "style.css"
MARKER = "FAKE-CSS-MARKER"


def run(path=None):
    cmd = ["sh", "scripts/checks/css-rules.sh"] + ([str(path)] if path is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return p.returncode, p.stderr


class Tc087CssRules(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = CSS.read_text(encoding="utf-8")

    def _css(self, text):
        p = self.tmp / "style.css"
        p.write_text(text, encoding="utf-8")
        return p

    def test_tc087_real_css_passes(self):
        self.assertEqual(run(), (0, ""))
        self.assertNotIn("box-shadow", self.text)
        self.assertIn("border-left: 3px solid var(--accent)", self.text)

    def test_tc087_allowed_forms_pass(self):
        extra = (
            ".x { border-radius: 50%; }", ".x { border-radius: 4px; }", ".x { box-shadow: none; }",
            ".x { mask-image: linear-gradient(90deg, transparent 0, #000 14%); }",
            ":root { --c: #123456; --d: rgb(1 2 3); }",
            ".x { content: \"a;b{c}\"; }",
            "/* box-shadow: 0 0 1px red; */",
        )
        for add in extra:
            with self.subTest(add=add):
                self.assertEqual(run(self._css(self.text + "\n" + add + "\n")), (0, ""))

    def test_tc087_each_forbidden_form_fails(self):
        cases = (
            ("影", ".%s { box-shadow: 0 1px 2px var(--bg); }"),
            ("影", ".%s { text-shadow: 0 1px 2px var(--bg); }"),
            ("影", ".%s { filter: drop-shadow(0 1px 2px var(--bg)); }"),
            ("グラデーションの文字", ".%s { background-clip: text; }"),
            ("グラデーションの文字", ".%s { -webkit-background-clip: text; }"),
            ("4px を超える角丸", ".%s { border-radius: 6px; }"),
            ("4px を超える角丸", ".%s { border-top-left-radius: 8px; }"),
            ("4px を超える角丸", ":root { --radius-big: 8px; } .%s { color: var(--text); }"),
            ("カスタムプロパティの外の色", ".%s { color: #fff; }"),
            ("カスタムプロパティの外の色", ".%s { color: rgb(1 2 3); }"),
            ("カスタムプロパティの外の色", ".%s { color: hsl(1 2% 3%); }"),
            ("カスタムプロパティの外の色", ".%s { mask-image: linear-gradient(#123456, transparent); }"),
            ("稼働中の点のほかの animation", ".%s { animation: pulse 1s infinite; }"),
            ("稼働中の点のほかの animation", ".%s { animation-name: pulse; }"),
        )
        for item, rule in cases:
            with self.subTest(item=item, rule=rule):
                css = self._css(self.text + "\n" + rule.replace("%s", MARKER, 1) + "\n")
                code, err = run(css)
                self.assertEqual(code, 1)
                lines = err.strip().splitlines()
                self.assertEqual(len(lines), 1)
                self.assertRegex(lines[0], r"^TC-087: .+: %s（\d+ 行）$" % item)
                self.assertNotIn(MARKER, err)

    def test_tc087_reduced_motion_must_stop_the_dot(self):
        css = self._css(self.text.replace(".pulse { animation: none; }", ".pulse { opacity: 1; }"))
        code, err = run(css)
        self.assertEqual(code, 1)
        self.assertIn("動きを止める指定がない", err)

    def test_tc087_missing_file_and_symlink_fail(self):
        code, err = run(self.tmp / "none.css")
        self.assertEqual(code, 1)
        self.assertIn("TC-087:", err)
        self.assertIn("ファイルがない", err)
        link = self.tmp / "link.css"
        os.symlink(str(CSS), str(link))
        code, err = run(link)
        self.assertEqual(code, 1)
        self.assertIn("記号リンク", err)


if __name__ == "__main__":
    unittest.main()
