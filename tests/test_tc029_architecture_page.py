import html
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_build, run_dist, run_verify, temp_content

TRICKY = 'A < B & "C"'
ESCAPED = "A &lt; B &amp; &quot;C&quot;"
SVG = re.compile(r"<svg.*?</svg>", re.DOTALL)
BOX = re.compile(r'<rect class="box" ')
SECTIONS = ("全体の構成", "コンポーネントの役割", "使用技術", "自律実行と人の承認の境界", "安全設計", "設計判断と理由")


class Tc029ArchitecturePage(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "architecture.json")
        edit(v)
        dump(d / "architecture.json", v)
        return d

    def _page(self, d):
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        return (out / "architecture.html").read_text(encoding="utf-8")

    def test_tc029_sample_flows_through_verify_build_and_dist_check_with_six_items(self):
        page = self._page(CONTENT)
        data = load(CONTENT / "architecture.json")
        self.assertIn("<h1>Architecture</h1>", page)
        self.assertIn('<a href="architecture.html" aria-current="page">Architecture</a>', page)
        self.assertIn(html.escape(load(CONTENT / "overview.json")["status"]["state"]), page)
        self.assertEqual([h for h in re.findall(r"<h2>(.*?)</h2>", page)], list(SECTIONS))
        for c in data["components"]:
            self.assertIn(f"<h3>{html.escape(c['role'])}</h3><p>{html.escape(c['description'])}</p>", page)
        for t in data["technologies"]:
            self.assertIn(f"<li>{html.escape(t)}</li>", page)
        for side in ("autonomous", "human"):
            for t in data["boundary"][side]:
                self.assertIn(f"<li>{html.escape(t)}</li>", page)
        for key, label in (("permissions", "権限"), ("sandbox", "サンドボックス"), ("audit_log", "監査ログ")):
            self.assertIn(f"<h3>{label}</h3><p>{html.escape(data['safety'][key])}</p>", page)
        for d in data["decisions"]:
            self.assertIn(f"<h3>{html.escape(d['title'])}</h3>", page)
            self.assertIn(f'<span class="small-label">理由</span>{html.escape(d["reason"])}', page)

    def test_tc029_fixture_summary_markdown_becomes_a_list(self):
        page = self._page(SAMPLE)
        self.assertIn("<ul>", page.split("</figure>")[1].split("</section>")[0])  # 要約の本文

    def test_tc029_diagram_svgs_have_boxes_and_no_external_reference(self):
        page = self._page(CONTENT)
        data = load(CONTENT / "architecture.json")
        found = SVG.findall(page)
        self.assertEqual(len(found), 2)
        for svg in found:
            self.assertEqual(len(BOX.findall(svg)), 1 + len(data["flow"]["public"]))
            self.assertIn('role="img"', svg)
            for bad in ("href", "src=", "http", "url(", "<script", "xmlns", "<image", "<use", "@import"):
                self.assertNotIn(bad, svg)
            for box in [data["flow"]["internal"], *data["flow"]["public"]]:
                self.assertIn(html.escape(box["title"]), svg)
                self.assertIn(html.escape(box["sub"]), svg)
        self.assertIn('<title id="arch-t">', found[0])
        self.assertIn('<title id="arch-n">', found[1])

    def test_tc029_values_are_escaped(self):
        def edit(v):
            v["flow"]["public"][0].update(title=TRICKY[:10], sub=TRICKY)
            v["components"][0].update(role=TRICKY, description=TRICKY)
            v["technologies"][0] = TRICKY
            v["boundary"]["human"][0] = TRICKY
            v["safety"]["audit_log"] = TRICKY
            v["decisions"][0].update(title=TRICKY, reason=TRICKY)
        d = self._content(edit)
        # 製品名の語の点検は欄ごとに当たるので、このテストの値は一般の語だけにする（A・B・C は 1 文字）
        page = self._page(d)
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(page.count(ESCAPED), 9)
        for svg in SVG.findall(page):
            self.assertNotIn("<B", svg)

    def test_tc029_public_boxes_one_to_four_pass_and_five_fail(self):
        base = load(SAMPLE / "architecture.json")["flow"]["public"]
        self.assertEqual(len(base), 4)
        for n in (1, 4):
            with self.subTest(n=n):
                d = self._content(lambda v, n=n: v["flow"].update(public=base[:n]))
                page = self._page(d)
                for svg in SVG.findall(page):
                    self.assertEqual(len(BOX.findall(svg)), 1 + n)
        d = self._content(lambda v: v["flow"].update(public=base + [base[0]]))
        out = Path(tempfile.mkdtemp(prefix="ps076-")) / "dist"
        self.addCleanup(lambda: shutil.rmtree(out.parent, ignore_errors=True))
        code, err = run_build(d, out)
        self.assertEqual(code, 1)
        self.assertIn("architecture.json: $.flow.public: 生成", err)
        self.assertFalse(out.exists())

    def test_tc029_missing_audit_log_fails_schema_check(self):
        d = self._content(lambda v: v["safety"].pop("audit_log"))
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("architecture.json: $.safety: スキーマ", err)

    def test_tc029_long_box_text_fails_schema_check(self):
        d = self._content(lambda v: v["flow"]["internal"].update(title="あ" * 11))
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("architecture.json: $.flow.internal.title: スキーマ", err)
        d = self._content(lambda v: v["flow"]["internal"].update(sub="あ" * 15))
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("architecture.json: $.flow.internal.sub: スキーマ", err)


if __name__ == "__main__":
    unittest.main()
