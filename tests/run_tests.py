"""テストの台本（TC-053）。unittest で動かし、結果を JUnit XML に書く。標準ライブラリだけ。

使い方: python3 -m tests.run_tests [--junit <XML のパス>] [--start-dir <ディレクトリ>]
終了の値: 全部通れば 0、落ちたものがあれば 1。
"""
import argparse
import sys
import time
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


class _Result(unittest.TextTestResult):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.cases = []  # (クラス名, 名前, 状態, 説明, 秒)
        self._t0 = 0.0

    def startTest(self, test):
        super().startTest(test)
        self._t0 = time.time()

    def _add(self, test, state, msg=""):
        self.cases.append((type(test).__module__ + "." + type(test).__name__,
                           test._testMethodName, state, msg, time.time() - self._t0))

    def addSuccess(self, test):
        super().addSuccess(test)
        self._add(test, "ok")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._add(test, "failure", self._exc_info_to_string(err, test))

    def addError(self, test, err):
        super().addError(test, err)
        self._add(test, "error", self._exc_info_to_string(err, test))

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:  # subTest の失敗は親のテストの名前で JUnit に残す
            state = "failure" if issubclass(err[0], test.failureException) else "error"
            self._add(test, state, self._exc_info_to_string(err, test))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self._add(test, "skipped", reason)


def write_junit(result, path):
    suite = ET.Element("testsuite", name="unittest", tests=str(len(result.cases)),
                       failures=str(len(result.failures)), errors=str(len(result.errors)),
                       skipped=str(len(result.skipped)))
    for cls, name, state, msg, secs in result.cases:
        tc = ET.SubElement(suite, "testcase", classname=cls, name=name, time=f"{secs:.3f}")
        if state in ("failure", "error", "skipped"):
            ET.SubElement(tc, state, message=state).text = msg
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(suite).write(p, encoding="utf-8", xml_declaration=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--junit")
    ap.add_argument("--start-dir", default=str(Path(__file__).resolve().parent))
    args = ap.parse_args(argv)
    start = Path(args.start_dir).resolve()
    top = start.parent if (start / "__init__.py").exists() else start
    suite = unittest.TestLoader().discover(str(start), pattern="test_*.py", top_level_dir=str(top))
    result = unittest.TextTestRunner(resultclass=_Result, verbosity=1).run(suite)
    if args.junit:
        write_junit(result, args.junit)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
