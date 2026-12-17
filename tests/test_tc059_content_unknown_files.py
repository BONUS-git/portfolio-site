import os
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import run_verify, temp_content

BODY = "FAKE-unknown-body"


class Tc059ContentUnknownFiles(unittest.TestCase):
    def _content(self):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        return d

    def _fails(self, d, expect_names):
        code, err = run_verify(d)
        self.assertEqual(code, 1, err)
        lines = err.splitlines()
        self.assertTrue(lines, err)
        for line in lines:
            self.assertTrue(line.endswith(": スキーマ"), line)
        for name in expect_names:
            self.assertTrue(any(f"{name}: $: スキーマ" in l for l in lines), (name, err))
        self.assertNotIn(BODY, err)
        self.assertNotIn("Traceback", err)
        return lines

    def test_tc059_sample_passes(self):
        self.assertEqual(run_verify(self._content()), (0, ""))

    def test_tc059_unknown_files_in_content_root(self):
        d = self._content()
        (d / "notes.txt").write_text(BODY, encoding="utf-8")
        (d / "extra.json").write_text('{"x": "%s"}' % BODY, encoding="utf-8")
        (d / ".hidden").write_text(BODY, encoding="utf-8")
        (d / "misc").mkdir()
        self._fails(d, ["notes.txt", "extra.json", ".hidden", "misc"])

    def test_tc059_unknown_files_in_text_dir(self):
        d = self._content()
        (d / "text" / "notes.txt").write_text(BODY, encoding="utf-8")
        (d / "text" / ".hidden.md").write_text(BODY, encoding="utf-8")
        (d / "text" / "sub").mkdir()
        (d / "text" / "sub" / "a.md").write_text(BODY, encoding="utf-8")
        self._fails(d, ["notes.txt", ".hidden.md", "sub"])

    def test_tc059_symlinked_json(self):
        d = self._content()
        target = d.parent / "outside.json"
        target.write_text(BODY, encoding="utf-8")
        (d / "updates.json").unlink()
        os.symlink(target, d / "updates.json")
        self._fails(d, ["updates.json"])

    def test_tc059_symlinked_metrics_json(self):
        d = self._content()
        copy = d.parent / "metrics-copy.json"
        shutil.copy(d / "metrics.json", copy)
        (d / "metrics.json").unlink()
        os.symlink(copy, d / "metrics.json")
        self._fails(d, ["metrics.json"])

    def test_tc059_symlinked_text_and_text_dir(self):
        d = self._content()
        target = d.parent / "outside.md"
        target.write_text(BODY, encoding="utf-8")
        os.symlink(target, d / "text" / "linked.md")
        self._fails(d, ["linked.md"])
        d2 = self._content()
        moved = d2.parent / "text-real"
        shutil.move(str(d2 / "text"), str(moved))
        os.symlink(moved, d2 / "text")
        self._fails(d2, ["text"])

    def test_tc059_unknown_files_with_c4_body_are_not_read(self):
        d = self._content()
        c4 = "connect to db.internal now"
        (d / "text" / "notes.txt").write_text(c4, encoding="utf-8")
        (d / "text" / ".hidden.md").write_text(c4, encoding="utf-8")
        (d / "text" / "sub").mkdir()
        (d / "text" / "sub" / "a.md").write_text(c4, encoding="utf-8")
        lines = self._fails(d, ["notes.txt", ".hidden.md", "sub"])
        self.assertFalse(any("sub/a.md" in l for l in lines), lines)

    def test_tc059_symlinked_text_dir_target_is_not_read(self):
        d = self._content()
        outside = d.parent / "outside-text"
        outside.mkdir()
        (outside / "a.md").write_text("connect to db.internal now " + BODY, encoding="utf-8")
        real = d / "text"
        shutil.rmtree(real)
        os.symlink(outside, real)
        lines = self._fails(d, ["text"])
        self.assertFalse(any("outside-text" in l for l in lines), lines)
        # 本文のパスの欄が外のファイルを開かないこと: 行は本文の欄のスキーマだけで、C4 の行は出ない
        self.assertFalse(any(l.endswith(": C4") for l in lines), lines)

    def test_tc059_symlinked_content(self):
        d = self._content()
        link = Path(tempfile.mkdtemp(prefix="ps095-"))
        self.addCleanup(shutil.rmtree, link, True)
        os.symlink(d, link / "content")
        lines = self._fails(link / "content", [])
        self.assertEqual(len(lines), 1, lines)

    def test_tc059_control_char_name_is_neutralized(self):
        d = self._content()
        (d / "a\nFAKE: $: C1.txt").write_text(BODY, encoding="utf-8")
        lines = self._fails(d, [])
        self.assertEqual(len(lines), 1, lines)
        self.assertNotIn("\x1b", "".join(lines))

    def test_tc059_control_char_md_name_with_bad_bodies(self):
        d = self._content()
        (d / "a\nFAKE: $: C1.md").write_text("connect to db.internal now", encoding="utf-8")
        (d / "text" / "b\nFAKE: $: C2.md").write_bytes(b"\xff\xfe\x00bad")
        (d / "text" / "c\nFAKE: $: C3.md").write_text("connect to db.internal now", encoding="utf-8")
        lines = self._fails(d, [])
        self.assertEqual(len(lines), 3, lines)
        for line in lines:
            self.assertTrue(line.endswith(": $: スキーマ"), line)
            self.assertNotIn("\n", line)
            self.assertFalse(line.startswith("FAKE"), line)
        self.assertFalse(any(l.endswith(": C4") for l in lines), lines)


if __name__ == "__main__":
    unittest.main()
