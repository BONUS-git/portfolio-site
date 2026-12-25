import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.verify import check_c4_c6, texts, walk


def _items(text):
    return ["X"] if "marker-hit" in text else []


class Tc075VerifyWalk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        (self.dir / "text").mkdir()

    def test_tc075_strings_paths_and_keys(self):
        got = list(walk.strings({"a": ["x", {"b": "y"}]}))
        self.assertEqual(
            got,
            [("$", "a"), ("$.a[0]", "x"), ("$.a[1]", "b"), ("$.a[1].b", "y")],
        )

    def test_tc075_strings_unsafe_key_uses_parent_path(self):
        long_key = "k" * 41
        hit_key = "marker-hit"
        value = {"あい": "v1", "a b": "v2", long_key: "v3", hit_key: "v4", "ok": "v5"}
        got = dict((t, p) for p, t in walk.strings(value, "$", lambda s: s == hit_key))
        for v in ("v1", "v2", "v3", "v4"):
            self.assertEqual(got[v], "$")
        self.assertEqual(got["v5"], "$.ok")

    def test_tc075_walk_json_and_text_lines(self):
        (self.dir / "text" / "a.md").write_text("marker-hit\n", encoding="utf-8")
        loaded = {"s": {"f": ["marker-hit", "marker-hit"]}}
        lines = walk.walk(self.dir, loaded, _items)
        self.assertEqual(
            lines,
            [
                f"{self.dir / 's.json'}: $.f[0]: X",
                f"{self.dir / 's.json'}: $.f[1]: X",
                f"{self.dir / 'text' / 'a.md'}: $: X",
            ],
        )
        (self.dir / "text" / "a.md").unlink()
        dup = walk.walk(self.dir, {"s": {"marker-hit": "marker-hit"}}, _items, hit=lambda s: True)
        self.assertEqual(dup, [f"{self.dir / 's.json'}: $: X"])

    def test_tc075_walk_unreadable_text(self):
        bad = self.dir / "text" / "b.md"
        bad.write_bytes(b"\xff\xfe\x80")
        self.assertEqual(walk.walk(self.dir, {}, _items, unreadable="U"), [f"{bad}: $: U"])
        self.assertEqual(walk.walk(self.dir, {}, _items), [])

    def test_tc075_walk_skips_files_layout_refuses(self):
        (self.dir / "text" / ".hidden.md").write_text("marker-hit", encoding="utf-8")
        (self.dir / "text" / "notes.txt").write_text("marker-hit", encoding="utf-8")
        self.assertEqual(walk.walk(self.dir, {}, _items), [])

    def test_tc075_texts_and_c4_c6_use_walk(self):
        with mock.patch.object(walk, "walk", return_value=["r"]) as m:
            self.assertEqual(texts.check_texts(self.dir, {}, []), ["r"])
            self.assertEqual(m.call_args.kwargs["unreadable"], "スキーマ")
            m.reset_mock()
            self.assertEqual(check_c4_c6.check(self.dir, {}, []), ["r"])
            self.assertIsNone(m.call_args.kwargs.get("unreadable"))
        value = {"a": ["x"]}
        self.assertEqual(list(check_c4_c6._strings(value)), list(walk.strings(value)))


if __name__ == "__main__":
    unittest.main()
