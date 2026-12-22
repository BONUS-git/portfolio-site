"""TC-042: `--dist` の検査が、偽の内部の接続先を混ぜた出力で終了の値 1・項目 `dist` になり、サンプルの出力は通り、
`DENY_LIST_FILE` を読まないこと。"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, ROOT, build_pages, run_dist

FAKES = (
    "db.internal.example.invalid",
    "http://localhost/admin",
    "10.20.30.40",
    "192.168.1.9",
    "http://fakehost/api",
    "svc.corp.example.invalid",
)


class Tc042DistInternal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def test_tc042_sample_output_passes(self):
        self.assertEqual(run_dist(self.dist), (0, ""))

    def test_tc042_sample_output_with_background_passes(self):
        bg = self.dist / "background.jpg"
        self.assertTrue(bg.is_file() and not bg.is_symlink())
        self.assertEqual(run_dist(self.dist), (0, ""))

    def test_tc042_each_fake_internal_address_fails_without_printing_it(self):
        page = self.dist / "index.html"
        original = page.read_text(encoding="utf-8")
        for fake in FAKES:
            with self.subTest(fake=fake):
                page.write_text(original.replace("</main>", f"<p>{fake}</p></main>", 1), encoding="utf-8")
                code, err = run_dist(self.dist)
                self.assertEqual(code, 1)
                self.assertEqual(err.strip().splitlines(), [f"{page}: $: dist"])
                self.assertNotIn(fake, err)

    def test_tc042_internal_address_in_css_fails(self):
        css = self.dist / "style.css"
        css.write_text(css.read_text(encoding="utf-8") + "\n/* db.internal.example.invalid */\n", encoding="utf-8")
        code, err = run_dist(self.dist)
        self.assertEqual((code, err.strip()), (1, f"{css}: $: dist"))

    def test_tc042_does_not_read_deny_list_file(self):
        base = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}
        for label, extra in (("missing", {"DENY_LIST_FILE": str(self.dist / "no-such-list.txt")}), ("unset", {})):
            with self.subTest(deny_list=label):
                p = subprocess.run([sys.executable, "-m", "tools.verify", "--dist", str(self.dist)], cwd=ROOT,
                                   capture_output=True, text=True, env={**base, **extra})
                self.assertEqual((p.returncode, p.stderr), (0, ""))


if __name__ == "__main__":
    unittest.main()
