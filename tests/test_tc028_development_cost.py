import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, TempBuildTree, build_pages, dump, load, run_build, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="development-cost">(.*?)</li>', re.DOTALL)
TILE = re.compile(r'<li class="tile" data-metric="development-cost">(.*?)</li>', re.DOTALL)
MONEY = ("円", "¥", "￥", "$", "USD", "ドル")


def text(fragment):
    return re.sub(r"<[^>]+>", " ", fragment)


class Tc028DevelopmentCost(unittest.TestCase):
    def test_tc028_development_cost_shows_only_not_measured_note(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        note = next(m for m in load(CONTENT / "metrics.json")["metrics"] if m["id"] == "development-cost")["note"]
        for name, pattern in (("metrics.html", CARD), ("index.html", TILE)):
            with self.subTest(page=name):
                body = pattern.search((out / name).read_text(encoding="utf-8")).group(1)
                self.assertIn("未計測", body)
                self.assertIn(note, body)
                self.assertIn('class="cat cat-n">未計測</span>', body)
                self.assertNotIn("<small>", body)
                shown = text(body)
                self.assertIsNone(re.search(r"\d", shown), shown)
                for word in MONEY:
                    self.assertNotIn(word, shown)

    def test_tc028_development_cost_with_measurement_fails_build(self):
        tree = TempBuildTree()
        self.addCleanup(tree.cleanup)
        p = tree.root / "content" / "metrics.json"
        v = load(p)
        cost = next(m for m in v["metrics"] if m["id"] == "development-cost")
        cost.update(measurement="manual", value=98765, unit="回")
        dump(p, v)
        code, err = tree.build()
        self.assertNotEqual(code, 0, err)
        self.assertFalse((tree.root / "dist").exists())
        self.assertIn("metrics.json: $.metrics[3].measurement: 生成", err)
        self.assertNotIn("build: ok", err)
        self.assertNotIn("98765", err)

    def test_tc028_generator_refuses_development_cost_with_other_measurement_or_trend(self):
        trend = [{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": 2}]
        for key, value, path in (
            ("measurement", "estimated", "measurement"),
            ("trend", trend, "trend"),
        ):
            with self.subTest(key=key):
                d, cleanup = temp_content()
                self.addCleanup(cleanup)
                v = load(d / "metrics.json")
                v["metrics"][3][key] = value
                dump(d / "metrics.json", v)
                tmp = Path(tempfile.mkdtemp(prefix="ps075-"))
                self.addCleanup(lambda t=tmp: shutil.rmtree(t, ignore_errors=True))
                code, err = run_build(d, tmp / "dist")
                self.assertEqual(code, 1)
                self.assertEqual(err.splitlines(), [f"{d / 'metrics.json'}: $.metrics[3].{path}: 生成"])


if __name__ == "__main__":
    unittest.main()
