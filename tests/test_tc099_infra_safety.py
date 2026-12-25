"""TC-099: infra/ の点検 S-25（G-091。scripts/checks/infra-safety.sh）。本物の infra/ を一時の場所に写して壊す。
偽の値は文字列をつないで組み立てる。"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

INFRA = ROOT / "infra"
TOKEN = "ghp" + "_" + "Abcd1234Efgh5678"
HOME_PATH = "/" + "home" + "/" + "zzname" + "/work"
DOMAIN = "svc" + "." + "realhost" + "." + "io"
ACCT12 = "1234" + "5678" + "9012"
HEX32 = "ab12" * 8
UUID = "01234567" + "-" + "89ab" + "-" + "cdef" + "-" + "0123" + "-" + "456789abcdef"
# README に書いてよいラテン文字の語（製品名を書かない。一覧にない語が出たら失敗）
ALLOWED_WORDS = {"infra", "README", "md", "ADR", "HTTPS", "ai", "gaps", "G", "scripts", "checks", "safety", "sh",
                 "S", "check", "CI", "ID"}


def run(path=None):
    cmd = ["sh", "scripts/checks/infra-safety.sh"] + ([str(path)] if path is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return p.returncode, p.stderr


class Tc099InfraSafety(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.infra = self.tmp / "infra"
        shutil.copytree(INFRA, self.infra)

    def _add(self, name, data):
        p = self.infra / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data.encode("utf-8") if isinstance(data, str) else data)
        return p

    def test_tc099_real_infra_passes(self):
        self.assertEqual(run(), (0, ""))
        self.assertEqual(run(self.infra), (0, ""))
        self.assertTrue((INFRA / "README.md").is_file())

    def test_tc099_readme_has_no_product_names(self):
        text = (INFRA / "README.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"[A-Za-z]+", text)) - ALLOWED_WORDS, set())

    def test_tc099_reserved_names_and_extensions_pass(self):
        self._add("main.tf", 'name = "x"\nfile = "vars.tfvars"\nhost = "a.example"\nb = "c.invalid"\n'
                             'd = "www.example.com"\ne = "example.org"\n')
        self.assertEqual(run(self.infra), (0, ""))

    def test_tc099_each_forbidden_content_fails_without_value(self):
        cases = [
            ("token", TOKEN, "C1"),
            ("path", "dir = " + HOME_PATH, "C4"),
            ("domain", "host = " + DOMAIN, "ドメイン（2 行）"),
            ("acct12", "id = " + ACCT12, "アカウントの ID（2 行）"),
            ("hex32", "id = " + HEX32, "アカウントの ID（2 行）"),
            ("uuid", "id = " + UUID, "アカウントの ID（2 行）"),
        ]
        for name, text, item in cases:
            with self.subTest(name):
                p = self._add("bad.tf", "# 先頭の行\n" + text + "\n")
                code, err = run(self.infra)
                self.assertEqual(code, 1)
                self.assertIn("S-25: %s: %s" % (p, item), err)
                for value in (TOKEN, HOME_PATH, DOMAIN, ACCT12, HEX32, UUID, "zzname", "realhost"):
                    self.assertNotIn(value, err)
                p.unlink()
        self.assertEqual(run(self.infra), (0, ""))

    def test_tc099_each_forbidden_name_fails(self):
        cases = [
            ("terraform.tfstate", "状態のファイル"),
            ("x.tfstate.backup", "状態のファイル"),
            ("a.pem", "鍵のファイル"),
            ("id_" + "rsa", "鍵のファイル"),
            (".env", "隠しのファイル"),
            (".terraform/x.txt", "隠しのファイル"),
        ]
        for name, item in cases:
            with self.subTest(name):
                p = self._add(name, "x\n")
                code, err = run(self.infra)
                self.assertEqual(code, 1)
                top = self.infra / name.split("/")[0]  # 隠しのディレクトリは、そのディレクトリの名前で出る
                self.assertIn("S-25: %s: %s" % (top, item), err)
                if p.parent == self.infra:
                    p.unlink()
                else:
                    shutil.rmtree(p.parent)
        self.assertEqual(run(self.infra), (0, ""))

    def test_tc099_symlink_fails(self):
        os.symlink("README.md", self.infra / "link.md")
        code, err = run(self.infra)
        self.assertEqual(code, 1)
        self.assertIn("S-25: %s: 記号リンク" % (self.infra / "link.md"), err)

    def test_tc099_missing_dir_or_readme_fails(self):
        code, err = run(self.tmp / "none")
        self.assertEqual(code, 1)
        self.assertIn("ディレクトリがない", err)
        (self.infra / "README.md").unlink()
        code, err = run(self.infra)
        self.assertEqual(code, 1)
        self.assertIn("置き場の説明の文書がない", err)


if __name__ == "__main__":
    unittest.main()
