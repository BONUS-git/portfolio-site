import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest.mock import patch

from tools.verify import repo_scan

# 偽の値は文字列をつないで組み立てる（S-16 の点検がこのファイル自身に当たらないように）
FAKE_TOKEN_VALUE = "ghp" + "_" + "Abcd1234Efgh5678"


class Tc067RepoScanNames(unittest.TestCase):
    def run_scan(self, names, content):
        """名前（バイト）の一覧で repo_scan.main を呼ぶ。ファイルの仕組みは通さない。"""
        calls = []

        def fake(path):
            calls.append(path)
            return content

        with tempfile.TemporaryDirectory() as tmp:
            lst = os.path.join(tmp, "list")
            with open(lst, "wb") as f:
                f.write(b"\0".join(names) + b"\0")
            err = io.StringIO()
            with patch.object(repo_scan, "_present", lambda p: True), \
                    patch.object(repo_scan, "_read", fake), redirect_stderr(err):
                rc = repo_scan.main([lst])
        return rc, err.getvalue(), calls

    def test_tc067_non_utf8_name_is_scanned_and_fails_with_c1(self):
        name = b"docs/\xff\xfe.md"
        rc, err, calls = self.run_scan([name], "鍵: " + FAKE_TOKEN_VALUE + "\n")
        self.assertEqual(rc, 1)
        self.assertEqual(calls, [os.fsdecode(name)])
        self.assertEqual(err, "S-16: docs/\ufffd\ufffd.md: C1\n")
        self.assertNotIn("Abcd1234", err)

    def test_tc067_non_utf8_name_clean_content_passes(self):
        rc, err, calls = self.run_scan([b"docs/\xff\xfe.md"], "ふつうの文書。\n")
        self.assertEqual(rc, 0, err)
        self.assertEqual(len(calls), 1)

    def test_tc067_newline_name_gives_one_line(self):
        name = b"docs/a\nS-16: docs/b.md: C4\n\x1b.md"
        rc, err, _ = self.run_scan([name], "鍵: " + FAKE_TOKEN_VALUE + "\n")
        self.assertEqual(rc, 1)
        self.assertEqual(err.count("\n"), 1)
        self.assertEqual(err, "S-16: docs/a?S-16: docs/b.md: C4??.md: C1\n")

    def test_tc067_newline_name_inbound_config_is_cleaned(self):
        rc, err, _ = self.run_scan([b"x\n/nginx.conf"], "ふつう\n")
        self.assertEqual(rc, 1)
        self.assertEqual(err, "S-16: x?/nginx.conf: 受け口\n")

    def test_tc067_non_utf8_name_under_fixtures_is_still_excluded(self):
        rc, err, calls = self.run_scan([b"tests/fixtures/\xff.md"], "鍵: " + FAKE_TOKEN_VALUE + "\n")
        self.assertEqual(rc, 0, err)
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
