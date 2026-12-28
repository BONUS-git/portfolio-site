import html
import re
import unittest

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_dist, run_verify, temp_content

TRICKY = 'A < B & "C"'
SECTIONS = ("BONUS での役割", "担当工程", "開発経験", "推進とリードの経験", "技術スタック", "強み", "関心")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


class Tc031DeveloperPage(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "developer.json")
        edit(v)
        dump(d / "developer.json", v)
        return d

    def _page(self, d):
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        return (out / "developer.html").read_text(encoding="utf-8")

    def test_tc031_sample_flows_through_verify_build_and_dist_check_with_eight_frames(self):
        page = self._page(CONTENT)
        data = load(CONTENT / "developer.json")
        e = html.escape
        self.assertIn("<h1>Developer</h1>", page)
        self.assertIn('<a href="developer.html" aria-current="page">Developer</a>', page)
        self.assertIn(e(load(CONTENT / "overview.json")["status"]["state"]), page)
        # 枠 8 つ: 表示名・年数・領域の枠と、h2 の 7 つ
        self.assertEqual(re.findall(r"<h2>(.*?)</h2>", page), list(SECTIONS))
        self.assertIn(f'<p class="profile-name">{e(data["name"])}</p>', page)
        self.assertIn(f"<strong>{data['years']} 年</strong>・{e('・'.join(data['areas']))}", page)
        for r in data["bonus_role"]:
            self.assertIn(f"<h3>{e(r['title'])}</h3><p>{e(r['text'])}</p>", page)
        for p in data["phases"]:
            self.assertIn(
                f'<th scope="row">{e(p["phase"])}</th><td class="num">{p["years"]} 年</td><td>{e(p["summary"])}</td>', page)
        for x in data["experience"]:
            self.assertIn(f"<h3>{e(x['summary'])}</h3>", page)
            for label, key in (("担当", "scope"), ("技術", "tech"), ("規模", "scale"), ("成果", "result")):
                self.assertIn(f"<div><dt>{label}</dt><dd>{e(x[key])}</dd></div>", page)
        for x in data["leadership"]:
            self.assertIn(f"<h3>{e(x['summary'])}</h3>", page)
            self.assertIn(f"<div><dt>規模</dt><dd>{e(x['scale'])}</dd></div>", page)
            self.assertIn(f"<div><dt>成果</dt><dd>{e(x['result'])}</dd></div>", page)
        for s in data["stack"]:
            self.assertIn(f"<div><dt>{e(s['category'])}</dt><dd>{e(s['text'])}</dd></div>", page)
        for t in data["strengths"] + data["interests"]:
            self.assertIn(f"<li>{e(t)}</li>", page)

    def test_tc031_real_name_avatar_and_contacts_follow_the_data(self):
        page = self._page(CONTENT)
        data = load(CONTENT / "developer.json")
        e = html.escape
        initial = data["name"].split()[-1][0]
        self.assertIn(f'<div class="avatar" aria-hidden="true">{e(initial)}</div>', page)
        links = "・".join(f'<a href="{e(c["url"])}">{e(c["label"])}</a>' for c in data["contacts"])
        self.assertIn(f"<p>連絡先: {links}</p>", page)

    def test_tc031_fixture_display_name_is_developer_a_and_contact_is_example_link(self):
        page = self._page(SAMPLE)
        data = load(SAMPLE / "developer.json")
        self.assertEqual(data["name"], "Developer A")
        self.assertIn('<p class="profile-name">Developer A</p>', page)
        self.assertIn('<div class="avatar" aria-hidden="true">A</div>', page)
        main = page.split('<main id="main" class="main">')[1].split("</main>")[0]
        self.assertIn(
            '<p>連絡先: <a href="https://example.invalid/contact">連絡用のページ</a></p>', main)

    def test_tc031_contacts_are_https_links_only(self):
        for root in (SAMPLE, CONTENT):
            with self.subTest(root=root.name):
                page = self._page(root)
                main = page.split('<main id="main" class="main">')[1].split("</main>")[0]
                hrefs = re.findall(r'href="([^"]*)"', main)
                self.assertTrue(any(h.startswith("https://") for h in hrefs))
                for h in hrefs:
                    self.assertTrue(
                        h.startswith("https://") or h in ("architecture.html", "development.html", "index.html"), h)
                for bad in ("mailto:", "tel:"):
                    self.assertNotIn(bad, main)
                self.assertIsNone(EMAIL.search(main))

    def test_tc031_values_are_escaped(self):
        def edit(v):
            v["name"] = "Dev " + TRICKY
            v["areas"][0] = TRICKY
            v["bonus_role"][0].update(title=TRICKY, text=TRICKY)
            v["phases"][0].update(phase=TRICKY, summary=TRICKY)
            v["experience"][0].update(summary=TRICKY, scope=TRICKY, tech=TRICKY, scale=TRICKY, result=TRICKY)
            v["leadership"][0].update(summary=TRICKY, scale=TRICKY, result=TRICKY)
            v["stack"][0].update(category=TRICKY, text=TRICKY)
            v["strengths"][0] = TRICKY
            v["interests"][0] = TRICKY
            v["contacts"][0].update(label=TRICKY, url="https://example.invalid/contact?x=" + TRICKY)
        page = self._page(self._content(edit))
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(page.count("A &lt; B &amp; &quot;C&quot;"), 19)
        self.assertIn('href="https://example.invalid/contact?x=A &lt; B &amp; &quot;C&quot;"', page)

    def test_tc031_missing_frame_fails_schema_check(self):
        code, err = run_verify(self._content(lambda v: v.pop("interests")))
        self.assertEqual(code, 1)
        self.assertIn("developer.json: $: スキーマ", err)
        code, err = run_verify(self._content(lambda v: v["phases"][0].update(years="12")))
        self.assertEqual(code, 1)
        self.assertIn("developer.json: $.phases[0].years: スキーマ", err)


if __name__ == "__main__":
    unittest.main()
