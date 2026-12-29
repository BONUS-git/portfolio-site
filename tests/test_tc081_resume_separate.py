"""TC-081: 正式な職務経歴書はレポジトリにもサイトにも置かない。Developer のページに別途提出の一文と `https://` の連絡先のリンクがある。
一文がない・リンクがない・`<main>` の外にある・職務経歴書の名前のファイルがあると `--dist` が失敗する。
失敗の出力はパスの行だけで、ページの中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import SAMPLE, build_pages, run_dist
from tools.verify import dist_personal, personal_docs

MARKER = "FAKE-RESUME-MARKER"
SENTENCE = "正式な職務経歴書は応募先ごとに別途お渡しします"
LINE = re.compile(r"^.+: \$: dist$")


class Tc081ResumeSeparate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(SAMPLE)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _text(self):
        return (self.dist / "developer.html").read_text(encoding="utf-8")

    def _write(self, text):
        (self.dist / "developer.html").write_text(text, encoding="utf-8")

    def _fails_only(self, *names):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(sorted(err.strip().splitlines()), sorted(f"{self.dist / n}: $: dist" for n in names))
        self.assertNotIn(MARKER, err)
        for line in err.strip().splitlines():
            self.assertRegex(line, LINE)

    def test_tc081_sample_has_sentence_and_https_link_in_main(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        main = re.search(r"<main\b.*?</main>", self._text(), re.S).group(0)
        self.assertIn(SENTENCE, main)
        self.assertIn('href="https://example.invalid/contact"', main)

    def test_tc081_missing_sentence_fails(self):
        self._write(self._text().replace(SENTENCE, "別の文"))
        self._fails_only("developer.html")

    def test_tc081_contact_without_https_link_fails(self):
        self._write(re.sub(r'<a href="https://[^"]*"[^>]*>([^<]*)</a>', r"\1", self._text()))
        self._fails_only("developer.html")

    def test_tc081_https_link_outside_contact_paragraph_fails(self):
        text = re.sub(r'<a href="https://[^"]*"[^>]*>([^<]*)</a>', r"\1", self._text())
        self._write(text.replace("</main>", '<p><a href="https://example.invalid/other">x</a></p></main>', 1))
        self._fails_only("developer.html")

    def test_tc081_sentence_outside_main_fails(self):
        text = self._text().replace(SENTENCE, "別の文")
        self._write(text.replace("</main>", f"</main><p>{SENTENCE}</p>", 1))
        self._fails_only("developer.html")

    def test_tc081_resume_names_fail_without_printing_content(self):
        for name in ("resume.png", "My_CV.jpg", "career-history.svg", "職務経歴書.png"):
            with self.subTest(name=name):
                (self.dist / name).write_text(MARKER, encoding="utf-8")
                self._fails_only(name)
                (self.dist / name).unlink()

    def test_tc081_resume_folder_fails(self):
        (self.dist / "resume").mkdir()
        (self.dist / "resume" / "a.png").write_bytes(b"")
        self._fails_only("resume", "resume/a.png")

    def test_tc081_document_extensions_fail(self):
        for name in ("profile.pdf", "a.docx"):
            with self.subTest(name=name):
                (self.dist / name).write_text(MARKER, encoding="utf-8")
                self._fails_only(name)
                (self.dist / name).unlink()

    def test_tc081_one_name_rule(self):
        self.assertIs(dist_personal.is_resume_name, personal_docs.is_resume_name)


if __name__ == "__main__":
    unittest.main()
