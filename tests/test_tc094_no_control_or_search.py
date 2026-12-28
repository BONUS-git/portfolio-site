"""TC-094: 操作の経路と検索の受け口を持たない出力（FR-057・REQ-173・REQ-178。点検 S-26）。
本物のビルドの結果に 1 つずつ足すと `dist` と S-26（scripts/checks/no-control-or-search.sh）が失敗する。
失敗の出力はファイルの行だけで、足した中身を出さない。偽の値は文字列をつないで組み立てる。"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, ROOT, build_pages, run_dist

MARKER = "FAKE-" + "CONTROL-MARKER"
INTERNAL = "http://" + "192.168." + "0.7" + "/" + MARKER
EXTERNAL = "https://" + "cdn.example" + ".invalid/" + MARKER
DIST_LINE = re.compile(r"^.+: \$: dist$")
S26_LINE = re.compile(r"^S-26: .+: 操作の経路と検索の受け口$")
ENV = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": os.environ.get("PATH", "/usr/bin:/bin")}


def run_s26(dist=None):
    cmd = ["sh", "scripts/checks/no-control-or-search.sh"] + ([str(dist)] if dist is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=ENV)
    return p.returncode, p.stderr


class Tc094NoControlOrSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _add(self, rel, snippet):
        p = self.dist / rel
        text = p.read_text(encoding="utf-8")
        if rel.endswith(".html"):
            self.assertIn("</body>", text)
            text = text.replace("</body>", snippet + "</body>", 1)
        else:
            text += "\n" + snippet + "\n"
        p.write_text(text, encoding="utf-8")

    def _expect_fail(self, rel):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / rel}: $: dist"])
        self.assertRegex(err.strip(), DIST_LINE)
        self.assertNotIn(MARKER, err)
        code, err = run_s26(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"S-26: {self.dist / rel}: 操作の経路と検索の受け口"])
        self.assertRegex(err.strip(), S26_LINE)
        self.assertNotIn(MARKER, err)

    def test_tc094_sample_passes(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        self.assertEqual(run_s26(self.dist), (0, ""))
        self.assertEqual(run_s26(), (0, ""))

    def test_tc094_plain_words_pass(self):
        self._add("index.html", "<p>search button select textarea form input role type</p>")
        self.assertEqual(run_dist(self.dist), (0, ""))
        self.assertEqual(run_s26(self.dist), (0, ""))

    def test_tc094_each_addition_fails(self):
        cases = {
            "form": "<form></form>",
            "input": "<input>",
            "button": "<button>x</button>",
            "button-upper": "<BUTTON>x</BUTTON>",
            "select": "<select></select>",
            "textarea": "<textarea></textarea>",
            "search": "<search></search>",
            "role-search": '<div role="search"></div>',
            "role-search-single": "<div role='search'></div>",
            "type-search": '<p type="search"></p>',
            "script": "<script></script>",
            "onclick": '<p onclick="x"></p>',
            "javascript-url": '<a href="javascript:void(0)">x</a>',
            "internal-address": "<p>" + INTERNAL + "</p>",
            "external-img": '<img src="' + EXTERNAL + '" alt="">',
            "external-link": '<link rel="preload" href="' + EXTERNAL + '">',
        }
        for name, snippet in cases.items():
            with self.subTest(name):
                self._add("index.html", snippet)
                self._expect_fail("index.html")
                shutil.copyfile(self.built / "index.html", self.dist / "index.html")

    def test_tc094_css_external_load_fails(self):
        for name, snippet in (("import", '@import "' + EXTERNAL + '";'),
                              ("url", "body { background: url(" + EXTERNAL + "); }")):
            with self.subTest(name):
                self._add("style.css", snippet)
                self._expect_fail("style.css")
                shutil.copyfile(self.built / "style.css", self.dist / "style.css")

    def test_tc094_symlink_fails(self):
        os.symlink(self.dist / "index.html", self.dist / "link.html")
        code, err = run_s26(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"S-26: {self.dist / 'link.html'}: 操作の経路と検索の受け口"])

    def test_tc094_script_usage(self):
        secret = "/nowhere/" + MARKER
        for args in ([], [secret], ["a", "b"]):
            with self.subTest(args=args):
                p = subprocess.run([sys.executable, "-m", "tools.verify.dist_control"] + args, cwd=ROOT,
                                   capture_output=True, text=True, env=ENV)
                self.assertEqual(p.returncode, 2)
                self.assertNotIn(MARKER, p.stderr)
                self.assertNotIn("nowhere", p.stderr)


if __name__ == "__main__":
    unittest.main()
