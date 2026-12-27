import contextlib
import io
import re
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tests import check_test_list as ctl
from tests.support import ROOT

REAL_LIST = ROOT / "tests" / "verify-tests.tsv"
HEADER = "\t".join(ctl.HEADER)


def _rows(text=None):
    text = REAL_LIST.read_text(encoding="utf-8") if text is None else text
    return text.splitlines()[1:]


def _junit_xml(names, extra=()):
    """names: 'module.Class.method' の list。extra: (名前, 状態) の list。"""
    suite = ET.Element("testsuite", name="unittest")
    for name, state in [(n, "ok") for n in names] + list(extra):
        cls, method = name.rsplit(".", 1)
        tc = ET.SubElement(suite, "testcase", classname=cls, name=method)
        if state != "ok":
            ET.SubElement(tc, state, message=state).text = "SECRET-DETAIL"
    return ET.tostring(suite, encoding="unicode")


class Tc018TestList(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ps072-"))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))
        self.rows = _rows()
        self.names = [r.split("\t")[3] for r in self.rows]

    def _check(self, rows=None, junit_names=None, extra=(), junit_text=None):
        rows = self.rows if rows is None else rows
        lst = self.tmp / "list.tsv"
        lst.write_text("\n".join([HEADER, *rows]) + "\n", encoding="utf-8")
        junit = self.tmp / "unittest.xml"
        junit.write_text(
            junit_text if junit_text is not None
            else _junit_xml(self.names if junit_names is None else junit_names, extra),
            encoding="utf-8")
        return ctl.check(lst, junit)

    def test_tc018_complete_list_passes(self):
        self.assertEqual(self._check(), [])

    def test_tc018_real_list_names_resolve(self):
        loader = unittest.TestLoader()
        for name in self.names:
            with self.subTest(name=name):
                suite = loader.loadTestsFromName(name)
                self.assertEqual([t.id() for t in suite], [name])
        # TC-008〜TC-015・TC-066〜TC-068・TC-084 のファイルの全メソッドが一覧にある
        listed = set(self.names)
        for path in sorted((ROOT / "tests").glob("test_tc0*.py")):
            m = re.match(r"test_tc(\d{3})_", path.name)
            if not m or f"TC-{m.group(1)}" not in ctl.TC_ITEM:
                continue
            module = f"tests.{path.stem}"
            for method in re.findall(r"^    def (test_\w+)\(", path.read_text(encoding="utf-8"), re.M):
                with self.subTest(module=module, method=method):
                    self.assertTrue(any(n.startswith(module + ".") and n.endswith("." + method) for n in listed))

    def test_tc018_real_list_has_every_item_in_both_forms(self):
        for item in ctl.ITEMS:
            for form in ctl.FORMS:
                with self.subTest(item=item, form=form):
                    self.assertTrue(any(
                        r.split("\t")[1] == item and r.split("\t")[2] == form for r in self.rows))

    def test_tc018_missing_test_in_junit_fails(self):
        out = self._check(junit_names=self.names[:-1])
        self.assertTrue(any("JUnit にない" in p for p in out), out)

    def test_tc018_failing_or_erroring_test_fails(self):
        for state in ("failure", "error"):
            with self.subTest(state=state):
                out = self._check(junit_names=self.names[1:], extra=[(self.names[0], state)])
                self.assertTrue(any(p.endswith(state) for p in out), out)
                self.assertFalse(any("SECRET-DETAIL" in p for p in out))

    def test_tc018_skipped_test_fails(self):
        out = self._check(junit_names=self.names[1:], extra=[(self.names[0], "skipped")])
        self.assertTrue(any("skipped" in p for p in out), out)

    def test_tc018_skipped_unlisted_test_fails(self):
        out = self._check(extra=[("tests.test_tc001_x.Tc001X.test_tc001_a", "skipped")])
        self.assertTrue(any("skipped が 1 件" in p for p in out), out)

    def test_tc018_unlisted_covered_test_in_junit_fails(self):
        extra = [("tests.test_tc012_internal.Tc012Internal.test_tc012_fake_extra", "ok")]
        out = self._check(extra=extra)
        self.assertTrue(any("一覧にない" in p for p in out), out)

    def test_tc018_other_unlisted_test_in_junit_passes(self):
        extra = [("tests.test_tc016_verify_entry.Tc016.test_tc016_a", "ok")]
        self.assertEqual(self._check(extra=extra), [])

    def test_tc018_missing_tc_or_form_fails(self):
        no_tc = [r for r in self.rows if not r.startswith("TC-015\t")]
        out = self._check(rows=no_tc)
        self.assertTrue(any("TC-015: 一覧に行がない" in p for p in out), out)
        no_fail = [r for r in self.rows if not (r.startswith("TC-015\t") and "\t失敗\t" in r)]
        out = self._check(rows=no_fail)
        self.assertTrue(any("C7: 失敗の行がない" in p for p in out), out)
        no_pass = [r for r in self.rows if not (r.startswith("TC-015\t") and "\t通る\t" in r)]
        out = self._check(rows=no_pass)
        self.assertTrue(any("C7: 通るの行がない" in p for p in out), out)

    def test_tc018_bad_row_shape_fails(self):
        first = self.rows[0].split("\t")
        bad = {
            "columns": "\t".join(first[:3]),
            "item": "\t".join([first[0], "C2", first[2], first[3]]),
            "form": "\t".join([first[0], first[1], "maybe", first[3]]),
            "name": "\t".join([*first[:3], "not a test name"]),
            "tc-number": "\t".join([*first[:3], first[3].replace("tc008", "tc009")]),
        }
        for label, row in bad.items():
            with self.subTest(label=label):
                self.assertTrue(self._check(rows=[row, *self.rows[1:]]), label)

    def _tc066_with_item(self, item):
        rows, done = [], False
        for r in self.rows:
            cols = r.split("\t")
            if not done and cols[0] == "TC-066":
                cols[1] = item
                done = True
            rows.append("\t".join(cols))
        self.assertTrue(done)
        return rows

    def test_tc018_tc066_accepts_c1_or_c4(self):
        for item in ("C1", "C4"):
            with self.subTest(item=item):
                self.assertEqual(self._check(rows=self._tc066_with_item(item)), [])

    def test_tc018_tc066_other_item_fails(self):
        out = self._check(rows=self._tc066_with_item("C2"))
        self.assertTrue(any("TC と項目の対応が違う" in p for p in out), out)

    def test_tc018_duplicate_row_fails(self):
        out = self._check(rows=[*self.rows, self.rows[0]])
        self.assertTrue(any("行が重なる" in p for p in out), out)

    def test_tc018_unreadable_files_fail(self):
        lst = self.tmp / "list.tsv"
        lst.write_text(HEADER + "\n", encoding="utf-8")
        self.assertTrue(ctl.check(self.tmp / "missing.tsv", lst))
        self.assertTrue(ctl.check(lst, self.tmp / "missing.xml"))
        bad = self.tmp / "bad.xml"
        bad.write_text("<not-xml", encoding="utf-8")
        self.assertTrue(ctl.check(lst, bad))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(ctl.main(["--list", str(lst), "--junit", str(bad)]), 1)
        self.assertIn("JUnit が読めない", err.getvalue())


if __name__ == "__main__":
    unittest.main()
