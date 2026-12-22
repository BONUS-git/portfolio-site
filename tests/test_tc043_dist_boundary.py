"""TC-043: `--dist` の検査が、`<script`・外への読み込み・許さない種類のファイルを混ぜた出力で失敗すること。
受け口・転送の設定のファイルがレポジトリにないことの点検（S-16）も、一時のレポジトリで確かめる。"""
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, TempRepo, build_pages, run_dist

BAD_HTML = (
    "<script>var a = 1;</script>",
    '<script src="app.js"></script>',
    '<button onclick="go()">x</button>',
    '<a href="javascript:void(0)">x</a>',
    '<img src="https://other.example.invalid/a.png">',
    '<img src="//other.example.invalid/a.png">',
    '<img srcset="a.png 1x, https://other.example.invalid/b.png 2x">',
    '<video poster="https://other.example.invalid/a.png"></video>',
    '<form action="https://other.example.invalid/post"></form>',
    '<iframe src="a.html"></iframe>',
    '<object data="a.swf"></object>',
    "<embed>",
    '<base href="/x/">',
    '<style>@import "a.css";</style>',
    '<style>p { background: url(https://other.example.invalid/a.png); }</style>',
)
BAD_FILES = ("app.js", "data.json", "LICENSE", "page.php", "font.woff2", "x.html.bak")


class Tc043DistBoundary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def test_tc043_sample_output_passes(self):
        self.assertEqual(run_dist(self.dist), (0, ""))

    def test_tc043_each_bad_html_fails(self):
        page = self.dist / "metrics.html"
        original = page.read_text(encoding="utf-8")
        for snippet in BAD_HTML:
            with self.subTest(snippet=snippet):
                page.write_text(original.replace("</main>", f"{snippet}</main>", 1), encoding="utf-8")
                code, err = run_dist(self.dist)
                self.assertEqual((code, err.strip().splitlines()), (1, [f"{page}: $: dist"]))

    def test_tc043_outside_link_in_anchor_passes(self):
        page = self.dist / "metrics.html"
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace("</main>", '<a href="https://other.example.invalid/">x</a></main>', 1), encoding="utf-8")
        self.assertEqual(run_dist(self.dist), (0, ""))

    def test_tc043_outside_stylesheet_link_fails(self):
        page = self.dist / "metrics.html"
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace("</head>", '<link rel="stylesheet" href="https://other.example.invalid/a.css"></head>', 1),
                        encoding="utf-8")
        self.assertEqual(run_dist(self.dist)[0], 1)

    def test_tc043_css_import_and_outside_url_fail(self):
        css = self.dist / "style.css"
        original = css.read_text(encoding="utf-8")
        for snippet in ('@import url("a.css");', "p { background: url('https://other.example.invalid/a.png'); }"):
            with self.subTest(snippet=snippet):
                css.write_text(original + "\n" + snippet + "\n", encoding="utf-8")
                self.assertEqual(run_dist(self.dist), (1, f"{css}: $: dist\n"))

    def test_tc043_disallowed_file_types_fail(self):
        for name in BAD_FILES:
            with self.subTest(name=name):
                path = self.dist / name
                path.write_text("x\n", encoding="utf-8")
                self.assertEqual(run_dist(self.dist), (1, f"{path}: $: dist\n"))
                path.unlink()

    def test_tc043_symlink_fails(self):
        link = self.dist / "link.html"
        os.symlink(self.dist / "index.html", link)
        self.assertEqual(run_dist(self.dist), (1, f"{link}: $: dist\n"))

    def test_tc043_missing_required_file_fails(self):
        (self.dist / "style.css").unlink()
        self.assertEqual(run_dist(self.dist), (1, f"{self.dist / 'style.css'}: $: dist\n"))

    def test_tc043_inbound_config_files_fail_the_repo_scan(self):
        repo = TempRepo()
        self.addCleanup(repo.cleanup)
        repo.commit_all("base")
        code, err = repo.check()
        self.assertEqual(code, 0, err)
        for rel in ("deploy/nginx.conf", "web/.htaccess", "public/_redirects", "ops/compose.yml", "vpn/office.ovpn"):
            with self.subTest(path=rel):
                repo.write(rel, "# 架空の設定\n")
                code, err = repo.check()
                self.assertEqual(code, 1)
                self.assertIn(f"S-16: {rel}: 受け口", err)
                (repo.root / rel).unlink()


if __name__ == "__main__":
    unittest.main()
