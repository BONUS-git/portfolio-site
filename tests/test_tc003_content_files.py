import unittest

from tests.support import CONTENT, SECTIONS, ROOT, load


def _strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from _strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from _strings(x)


class Tc003ContentFiles(unittest.TestCase):
    def test_tc003_six_json_files_are_utf8_json(self):
        for name in SECTIONS:
            p = CONTENT / f"{name}.json"
            self.assertTrue(p.is_file(), name)
            load(p)  # UTF-8 の JSON として読める

    def test_tc003_long_text_only_in_text_dir(self):
        for name in SECTIONS:
            for s in _strings(load(CONTENT / f"{name}.json")):
                self.assertLessEqual(len(s), 200, f"{name}: 長い本文は content/text/ の Markdown だけに置く")
                self.assertNotIn("\n", s, name)

    def test_tc003_text_paths_point_to_existing_markdown(self):
        for name, key in (("overview", "concept_text"), ("architecture", "summary_text")):
            rel = load(CONTENT / f"{name}.json")[key]
            self.assertTrue(rel.startswith("text/"), rel)
            p = CONTENT / rel
            self.assertTrue(p.is_file(), rel)
            p.read_text(encoding="utf-8")
        self.assertTrue((ROOT / "content" / "text").is_dir())


if __name__ == "__main__":
    unittest.main()
