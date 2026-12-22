"""TC-039: --require-shots のとき、compare.md の全 12 行が実在する PNG を指す。
撮るまで（G-059）は本物の compare.md は通らない。偽の PNG だけを一時の場所に置いて確かめる。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT
from tests.test_tc061_compare_shape import run_cli

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
FAKE_PNG = b"\x89PNG\r\n\x1a\n" + b"fake"


class Tc039CompareShots(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")
        text = (ROOT / COMPARE).read_text(encoding="utf-8")
        self.done = text.replace("未（G-059）", "済み")
        (self.repo / check_design.BACKGROUND_SOURCE).parent.mkdir(parents=True)  # TC-063 の点検がモックの画像を読む
        (self.repo / check_design.BACKGROUND_SOURCE).write_bytes(b"FAKE-JPEG-0001")
        self.shots = self.repo / ".ai/design/shots"
        self.shots.mkdir(parents=True)
        for _, slug, _ in check_design.PAGES:
            for _, mark in check_design.WIDTHS:
                (self.shots / f"{slug}-{mark}.png").write_bytes(FAKE_PNG)
        (self.repo / COMPARE).write_text(self.done, encoding="utf-8")

    def test_tc039_all_twelve_png_pass(self):
        self.assertEqual(check_design.check_compare(self.repo, require_shots=True), [])

    def test_tc039_pending_rows_fail_under_require_shots(self):
        problems = check_design.check_compare(ROOT, require_shots=True)
        self.assertEqual(len(problems), 12)
        self.assertTrue(all(p.startswith("TC-039: ") and p.endswith("スクリーンショットが未") for p in problems))

    def test_tc039_missing_one_shot_fails(self):
        (self.shots / "metrics-sp.png").unlink()
        self.assertEqual(check_design.check_compare(self.repo, require_shots=True),
                         [f"TC-039: {COMPARE}: Metrics・スマートフォン: スクリーンショットが実在しない"])

    def test_tc039_non_png_fails(self):
        (self.shots / "updates-pc.png").write_bytes(b"not a png")
        self.assertEqual(check_design.check_compare(self.repo, require_shots=True),
                         [f"TC-039: {COMPARE}: 更新履歴・PC: スクリーンショットが PNG でない"])

    def test_tc039_cli_require_shots_exit_values(self):
        self.assertEqual(run_cli("--repo", str(self.repo), "--require-shots"), (0, "", ""))
        (self.shots / "overview-pc.png").unlink()
        code, out, err = run_cli("--repo", str(self.repo), "--require-shots")
        self.assertEqual((code, out), (1, ""))
        self.assertIn("TC-039: .ai/design/compare.md: Overview・PC: スクリーンショットが実在しない", err)
        self.assertEqual(run_cli("--repo", str(ROOT), "--require-shots")[0], 1)


if __name__ == "__main__":
    unittest.main()
