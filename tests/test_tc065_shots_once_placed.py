"""TC-065: --require-shots-once-placed のとき、12 枚のどれも置かれていなければ TC-061 と同じ、
1 枚でも置かれていれば TC-039 と同じ点検になる。偽の PNG だけを一時の場所に置いて確かめる。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT
from tests.test_tc061_compare_shape import pending, run_cli

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
FAKE_PNG = b"\x89PNG\r\n\x1a\n" + b"fake"
OPT = "--require-shots-once-placed"


class Tc065ShotsOncePlaced(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")
        self.pending = pending((ROOT / COMPARE).read_text(encoding="utf-8"))
        (self.repo / check_design.BACKGROUND_SOURCE).parent.mkdir(parents=True)
        (self.repo / check_design.BACKGROUND_SOURCE).write_bytes(b"FAKE-JPEG-0001")
        self.shots = self.repo / ".ai/design/shots"
        self.shots.mkdir(parents=True)
        (self.repo / COMPARE).write_text(self.pending, encoding="utf-8")

    def _row_done(self, text, slug, mark):
        lines = text.splitlines(keepends=True)
        key = f"shots/{slug}-{mark}.png"
        return "".join(x.replace("未（G-059）", "済み") if key in x else x for x in lines)

    def _place_all(self):
        for _, slug, _ in check_design.PAGES:
            for _, mark in check_design.WIDTHS:
                (self.shots / f"{slug}-{mark}.png").write_bytes(FAKE_PNG)
        (self.repo / COMPARE).write_text(self.pending.replace("未（G-059）", "済み"), encoding="utf-8")

    def test_tc065_none_placed_passes(self):
        self.assertFalse(check_design.shots_placed(self.repo))
        self.assertEqual(run_cli("--repo", str(self.repo), OPT), (0, "", ""))
        self.assertEqual(run_cli("--repo", str(ROOT), OPT)[0], 0)

    def test_tc065_one_placed_and_done_fails_on_the_other_eleven(self):
        (self.shots / "overview-pc.png").write_bytes(FAKE_PNG)
        (self.repo / COMPARE).write_text(self._row_done(self.pending, "overview", "pc"), encoding="utf-8")
        self.assertTrue(check_design.shots_placed(self.repo))
        code, out, err = run_cli("--repo", str(self.repo), OPT)
        self.assertEqual((code, out), (1, ""))
        lines = err.splitlines()
        self.assertEqual(len(lines), 11)
        self.assertTrue(all(x.startswith("TC-039: ") and x.endswith("スクリーンショットが未") for x in lines))

    def test_tc065_one_placed_but_row_pending_fails_on_all_twelve(self):
        (self.shots / "overview-pc.png").write_bytes(FAKE_PNG)
        code, _, err = run_cli("--repo", str(self.repo), OPT)
        self.assertEqual(code, 1)
        self.assertEqual(len(err.splitlines()), 12)

    def test_tc065_all_placed_pass_and_one_missing_fails(self):
        self._place_all()
        self.assertEqual(run_cli("--repo", str(self.repo), OPT), (0, "", ""))
        (self.shots / "metrics-sp.png").unlink()
        code, _, err = run_cli("--repo", str(self.repo), OPT)
        self.assertEqual(code, 1)
        self.assertIn("TC-039: .ai/design/compare.md: Metrics・スマートフォン: スクリーンショットが実在しない", err)

    def test_tc065_symlink_counts_as_placed(self):
        (self.shots / "target.bin").write_bytes(FAKE_PNG)
        (self.shots / "updates-sp.png").symlink_to("target.bin")
        self.assertTrue(check_design.shots_placed(self.repo))
        self.assertEqual(run_cli("--repo", str(self.repo), OPT)[0], 1)

    def test_tc065_unrelated_file_is_not_placed(self):
        (self.shots / "README.md").write_text("x", encoding="utf-8")
        (self.shots / "other-pc.png").write_bytes(FAKE_PNG)
        self.assertFalse(check_design.shots_placed(self.repo))

    def test_tc065_check_sh_uses_the_option(self):
        text = (ROOT / "scripts/check.sh").read_text(encoding="utf-8")
        self.assertIn(f"python3 -m tests.check_design --repo . {OPT} --dist", text)


if __name__ == "__main__":
    unittest.main()
