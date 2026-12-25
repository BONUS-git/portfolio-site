"""TC-074: モックの点検 S-24（G-018。scripts/checks/mock-safety.sh）。本物のモックを一時の場所に写して壊す。
偽の URL は文字列をつないで組み立てる。"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

MOCK = ROOT / ".ai" / "design" / "mock"
HOST = "example" + ".invalid"
HTTPS = "https:" + "//" + HOST + "/a.png"
HTTP = "http:" + "//" + HOST + "/a.html"
SLASHES = "//" + HOST + "/a.css"
JS = "java" + "script:" + "void(0)"
INJECTED = "zz-injected-value"


def run(path=None):
    cmd = ["sh", "scripts/checks/mock-safety.sh"] + ([str(path)] if path is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return p.returncode, p.stderr


class Tc074MockSafety(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.mock = self.tmp / "mock"
        shutil.copytree(MOCK, self.mock)

    def _add(self, name, text):
        p = self.mock / name
        p.write_text(text, encoding="utf-8")
        return p

    def test_tc074_real_mock_passes(self):
        code, err = run()
        self.assertEqual((code, err), (0, ""))

    def test_tc074_copy_and_relative_pass(self):
        self.assertEqual(run(self.mock), (0, ""))
        self._add("ok.html", '<a href="#main">a</a><a href="index.html">b</a><img src="x.jpg">\n')
        self._add("ok.css", 'a { background: url("../x.jpg"); }\nb { background: url(y.png); }\n')
        self.assertEqual(run(self.mock), (0, ""))

    def test_tc074_body_text_and_multiline_attrs(self):
        # 本文の "one =" には当たらず、属性だけの行の on*= には当たる。srcset の相対の候補は通る
        self._add("ok.html", '<p>one = 1 and money = 2</p>\n<img srcset="a.jpg 1x, b.jpg 2x">\n')
        self.assertEqual(run(self.mock), (0, ""))
        self._add("ng.html", '<a\n  onclick="f()">a</a>\n')
        code, err = run(self.mock)
        self.assertEqual(code, 1)
        self.assertIn("S-24: %s: on*=（2 行）" % (self.mock / "ng.html"), err)
        # 続きの行で、ほかの属性のあとに来る形と、引用符のない値
        for text in ('<a\n  class="x" onclick="f()">a</a>\n', "<a\n  onclick=f()>a</a>\n"):
            self._add("ng.html", text)
            code, err = run(self.mock)
            self.assertEqual(code, 1, text)
            self.assertIn("S-24: %s: on*=（2 行）" % (self.mock / "ng.html"), err)

    def test_tc074_each_forbidden_form_fails(self):
        cases = [
            ("a.html", "<script>x</script>", "<script"),
            ("a.html", '<SCRIPT src="x.js"></SCRIPT>', "<script"),
            ("a.html", '<a onclick="f()">a</a>', "on*="),
            ("a.html", "<body onload = f()>", "on*="),
            ("a.html", '<img srcset="a.jpg 1x, %s 2x">' % HTTPS, "外への src/href"),
            ("a.html", '<a href="%s">a</a>' % JS, "javascript:"),
            ("a.html", "<img src=%s>" % HTTPS, "外への src/href"),
            ("a.html", '<link href="%s">' % SLASHES, "外への src/href"),
            ("a.html", '<a href="%s">a</a>' % HTTP, "外への src/href"),
            ("a.html", '<a href="mailto:%s">a</a>' % INJECTED, "外への src/href"),
            ("a.css", '@import url(%s);' % HTTPS, "外への @import"),
            ("a.css", '@import "%s";' % SLASHES, "外への @import"),
            ("a.css", "a { background: url(%s); }" % HTTPS, "相対でない url("),
            ("a.css", "a { background: url(/assets/a.png); }", "相対でない url("),
            ("a.css", "a { background: url(data:image/png;base64,%s); }" % INJECTED, "相対でない url("),
            ("a.html", "<p style=\"background:url('%s')\">a</p>" % HTTPS, "相対でない url("),
        ]
        for name, text, item in cases:
            with self.subTest(text=item + ":" + name):
                shutil.rmtree(self.mock)
                shutil.copytree(MOCK, self.mock)
                self._add(name, text + "\n")
                code, err = run(self.mock)
                self.assertEqual(code, 1)
                self.assertIn("S-24: %s: %s（1 行）" % (self.mock / name, item), err)
                self.assertNotIn(HOST, err)
                self.assertNotIn(INJECTED, err)

    def test_tc074_symlink_fails(self):
        os.symlink(str(self.mock / "ac-timeline" / "index.html"), str(self.mock / "link.html"))
        code, err = run(self.mock)
        self.assertEqual(code, 1)
        self.assertIn("link.html: 記号リンク", err)

    def test_tc074_missing_dir_fails(self):
        code, err = run(self.tmp / "none")
        self.assertEqual(code, 1)
        self.assertIn("ディレクトリがない", err)

    def test_tc074_no_files_fails(self):
        empty = self.tmp / "empty"
        empty.mkdir()
        (empty / "a.txt").write_text("x\n", encoding="utf-8")
        code, err = run(empty)
        self.assertEqual(code, 1)
        self.assertIn("S-24:", err)


if __name__ == "__main__":
    unittest.main()
