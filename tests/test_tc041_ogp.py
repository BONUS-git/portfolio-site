"""TC-041: 生成した全ページのタイトル・説明・OGP と、`--dist` の検査が 1 つ欠いた出力で失敗すること。
`--require-og-image` は `og:image` のファイルの実在も確かめる（偽のバイトを置いた一時の出力で確かめる）。
`check.sh` と `build-site.sh` の呼び出しへの組み込みは、画像（G-057。マスターが置き、PS-093 が確かめる）のあと（G-060）。"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, ROOT, TempBuildTree, build_pages, run_dist
from tools.build.__main__ import generate

PAGES = ("index.html", "development.html", "metrics.html", "architecture.html", "developer.html", "updates.html")
FIELDS = ("og:title", "og:description", "og:url", "og:image")


class Tc041Ogp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)
        self._drop_built_image()

    def _drop_built_image(self):
        # 出力の画像は assets/ の状態で変わる（背景の画像が置かれると生成が出力へ写す）。
        # 各テストは画像のない出力から始め、要るテストだけ偽のバイトを置く。
        (self.dist / "background.jpg").unlink(missing_ok=True)

    def _edit(self, name, pattern, repl):
        path = self.dist / name
        text = path.read_text(encoding="utf-8")
        new, n = re.subn(pattern, repl, text, count=1)
        self.assertEqual(n, 1)
        path.write_text(new, encoding="utf-8")

    def _fails_only(self, name):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / name}: $: dist"])

    def test_tc041_sample_build_passes_and_every_page_has_ogp(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        for name in PAGES:
            text = (self.dist / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertRegex(text, r"<title>[^<]+</title>")
                self.assertRegex(text, r'<meta name="description" content="[^"]+">')
                for field in FIELDS:
                    self.assertRegex(text, rf'<meta property="{field}" content="[^"]+">')

    def test_tc041_og_url_comes_from_one_value(self):
        index = (self.dist / "index.html").read_text(encoding="utf-8")
        metrics = (self.dist / "metrics.html").read_text(encoding="utf-8")
        self.assertIn('<meta property="og:url" content="https://example.invalid/">', index)
        self.assertIn('<meta property="og:url" content="https://example.invalid/metrics.html">', metrics)
        self.assertIn('<meta property="og:image" content="https://example.invalid/background.jpg">', index)

    def test_tc041_each_missing_field_fails(self):
        for name in PAGES:
            for field in ("og:title", "og:description", "og:url", "og:image"):
                with self.subTest(page=name, field=field):
                    self._edit(name, rf'<meta property="{field}" content="[^"]*">', "")
                    self._fails_only(name)
                    shutil.copy(self.built / name, self.dist / name)

    def test_tc041_missing_title_or_description_fails(self):
        self._edit("index.html", r"<title>[^<]*</title>", "")
        self._fails_only("index.html")
        shutil.copy(self.built / "index.html", self.dist / "index.html")
        self._edit("index.html", r'<meta name="description" content="[^"]*">', '<meta name="description" content="">')
        self._fails_only("index.html")

    def test_tc041_image_on_other_host_or_with_dotdot_fails(self):
        for image in ("https://other.example.invalid/background.jpg", "https://example.invalid/../background.jpg",
                      "https://example.invalid/sub/background.jpg", "https://example.invalid/background.gif",
                      "http://example.invalid/background.jpg"):
            with self.subTest(image=image):
                self._edit("index.html", r'(<meta property="og:image" content=")[^"]*', rf"\g<1>{image}")
                self._fails_only("index.html")
                shutil.copy(self.built / "index.html", self.dist / "index.html")

    def _run_required(self, *extra):
        p = subprocess.run([sys.executable, "-m", "tools.verify", "--dist", str(self.dist), *extra],
                           cwd=ROOT, capture_output=True, text=True,
                           env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
        return p.returncode, p.stderr

    def _place_image(self):
        (self.dist / "background.jpg").write_bytes(b"FAKE-JPEG-0001")

    def test_tc041_required_image_present_passes(self):
        self._place_image()
        self.assertEqual(self._run_required("--require-og-image"), (0, ""))

    def test_tc041_required_image_removed_fails(self):
        self._place_image()
        (self.dist / "background.jpg").unlink()
        code, err = self._run_required("--require-og-image")
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / 'background.jpg'}: $: dist"])

    def test_tc041_required_image_as_directory_or_symlink_fails(self):
        target = self.dist / "background.jpg"
        target.mkdir()
        code, err = self._run_required("--require-og-image")
        self.assertEqual(code, 1)
        self.assertIn(f"{target}: $: dist", err.splitlines())
        target.rmdir()
        real = self.dist / "real.png"
        real.write_bytes(b"FAKE-PNG-0001")
        target.symlink_to(real)
        code, err = self._run_required("--require-og-image")
        self.assertEqual(code, 1)
        self.assertIn(f"{target}: $: dist", err.splitlines())

    def test_tc041_without_flag_missing_image_still_passes(self):
        self.assertFalse((self.dist / "background.jpg").exists())
        self.assertEqual(self._run_required(), (0, ""))

    def test_tc041_missing_image_cases_hold_when_assets_has_image(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        assets = Path(tmp.name) / "assets"
        assets.mkdir()
        shutil.copy(ROOT / "assets" / "style.css", assets / "style.css")
        (assets / "background.jpg").write_bytes(b"FAKE-JPEG-0002")
        out = Path(tmp.name) / "out"
        generate(CONTENT, out, assets_dir=assets)
        self.assertTrue((out / "background.jpg").exists())
        shutil.rmtree(self.dist)
        shutil.copytree(out, self.dist)
        self._drop_built_image()
        self.assertFalse((self.dist / "background.jpg").exists())
        self.assertEqual(self._run_required(), (0, ""))
        target = self.dist / "background.jpg"
        target.mkdir()
        target.rmdir()
        code, err = self._run_required("--require-og-image")
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{target}: $: dist"])

    def test_tc041_other_args_are_usage_errors(self):
        self.assertEqual(self._run_required("--other")[0], 2)
        p = subprocess.run([sys.executable, "-m", "tools.verify", "--dist", "--require-og-image"],
                           cwd=ROOT, capture_output=True, text=True,
                           env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
        self.assertEqual(p.returncode, 2)

    def test_tc041_bad_base_url_or_image_name_stops_the_build(self):
        for rel, old, new in (
            ("templates/site.json", '"base_url": "https://example.invalid/"', '"base_url": "http://example.invalid/"'),
            ("templates/site.json", '"base_url": "https://example.invalid/"', '"base_url": "https://example.invalid"'),
            ("templates/site.json", '"og_image": "background.jpg"', '"og_image": "../background.jpg"'),
            ("templates/site.json", '"og_image": "background.jpg"', '"og_image": "a/background.jpg"'),
        ):
            with self.subTest(new=new):
                tree = TempBuildTree()
                self.addCleanup(tree.cleanup)
                path = tree.root / rel
                text = path.read_text(encoding="utf-8")
                self.assertIn(old, text)
                path.write_text(text.replace(old, new), encoding="utf-8")
                out = tree.tmp / "out"
                p = subprocess.run([sys.executable, "-m", "tools.build", str(CONTENT), str(out)], cwd=tree.root,
                                   capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
                self.assertEqual(p.returncode, 1)
                self.assertRegex(p.stderr.strip(), r"^templates/site\.json: \$\.(base_url|og_image): 生成$")
                self.assertFalse((out / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
