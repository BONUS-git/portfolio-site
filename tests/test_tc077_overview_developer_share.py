"""TC-077: Overview と Developer が固有のタイトル・説明・OGP を持ち、本文のリンクで行き来できる。
欠けた・同じ値の一時のビルドは `dist` で失敗し、失敗の出力にページの中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, run_dist

KEYS = ("og:title", "og:description", "og:url", "og:image")
LINE = re.compile(r"^.+: \$: dist$")
DEV_LINKS = ("architecture.html", "development.html", "index.html")


def _main(text):
    return text.split('<main id="main" class="main">')[1].split("</main>")[0]


class Tc077OverviewDeveloperShare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _text(self, name):
        return (self.dist / name).read_text(encoding="utf-8")

    def _write(self, name, text):
        (self.dist / name).write_text(text, encoding="utf-8")

    def _fails(self, *names):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        lines = err.strip().splitlines()
        self.assertEqual(lines, [f"{self.dist / n}: $: dist" for n in sorted(names)])
        for line in lines:
            self.assertRegex(line, LINE)

    @staticmethod
    def _values(text):
        v = {"title": re.search(r"<title>([^<]*)</title>", text).group(1),
             "description": re.search(r'<meta name="description" content="([^"]*)">', text).group(1)}
        for k in KEYS:
            v[k] = re.search(rf'<meta property="{k}" content="([^"]*)">', text).group(1)
        return v

    def test_tc077_sample_values_are_unique_and_links_exist(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        a, b = self._values(self._text("index.html")), self._values(self._text("developer.html"))
        for k in ("title", "description", "og:title", "og:description", "og:url"):
            with self.subTest(key=k):
                self.assertTrue(a[k].strip() and b[k].strip())
                self.assertNotEqual(a[k], b[k])
        self.assertTrue(a["og:image"] and b["og:image"])
        self.assertIn('href="developer.html"', _main(self._text("index.html")))
        for h in DEV_LINKS:
            self.assertIn(f'href="{h}"', _main(self._text("developer.html")))

    def test_tc077_developer_missing_link_fails(self):
        for h in DEV_LINKS:
            with self.subTest(link=h):
                text = self._text("developer.html")
                head, rest = text.split('<main id="main" class="main">')
                body, tail = rest.split("</main>", 1)
                body = body.replace(f'href="{h}"', 'href="#x"')
                self._write("developer.html", head + '<main id="main" class="main">' + body + "</main>" + tail)
                self._fails("developer.html")
                shutil.copy(self.built / "developer.html", self.dist / "developer.html")

    def test_tc077_overview_missing_developer_link_fails(self):
        text = self._text("index.html")
        head, rest = text.split('<main id="main" class="main">')
        body, tail = rest.split("</main>", 1)
        self.assertGreaterEqual(body.count('href="developer.html"'), 1)
        body = body.replace('href="developer.html"', 'href="#x"')
        self._write("index.html", head + '<main id="main" class="main">' + body + "</main>" + tail)
        self._fails("index.html")

    def test_tc077_same_og_title_fails_both_pages(self):
        title = self._values(self._text("index.html"))["og:title"]
        text = re.sub(r'(<meta property="og:title" content=")[^"]*', rf"\g<1>{title}", self._text("developer.html"))
        self._write("developer.html", text)
        self._fails("index.html", "developer.html")

    def test_tc077_developer_without_og_image_or_ogp_fails(self):
        text = self._text("developer.html")
        self._write("developer.html", re.sub(r'<meta property="og:image" content="[^"]*">', "", text))
        self._fails("developer.html")
        self._write("developer.html", re.sub(r'<meta property="og:[a-z]+" content="[^"]*">', "", text))
        self._fails("developer.html")


if __name__ == "__main__":
    unittest.main()
