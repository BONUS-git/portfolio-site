"""デザインのモックと比べの点検（TC-001・TC-105・TC-002・TC-061・TC-039・TC-040・TC-082・TC-083。標準ライブラリだけ）。

使い方: python3 -m tests.check_design --repo <根> [--dist <出力先>] [--require-shots] [--require-shots-once-placed] [--require-background]
（`--require-shots` と `--require-shots-once-placed` は両方を渡せ、そのときは `--require-shots` が勝つ `[assumed]`）
終了の値: 通れば 0、見つけたら 1（読めないファイルも問題の行として 1）、2 は引数の誤りと `--repo`/`--dist` がディレクトリでないとき。
出力は 1 件 1 行（標準エラー）: `TC-0NN: <相対パス>: <項目>`。値は出さない。

- TC-001 `check_mock`: モックの 5 画面と style.css があり空でなく、ダークテーマの記述がある
- TC-105 `check_screens`: モックの 6 画面（index・architecture・development・metrics・developer・updates）があり空でない
- TC-002 `check_agreement`: notes.md に確かめ済みの状態と合意の節があり、compare.md の基準がモック ac-timeline を指す
- TC-061 `check_compare`: compare.md の比べの表が全ページ × 2 つの幅の行を持ち、各行が決まった形のスクリーンショットを指す
  （「撮った」が済みの行は、実在する PNG であること。未（G-059）の行は通す）
- TC-039 `check_compare(require_shots=True)`（`--require-shots`）: 全行が実在する PNG を指す（未の行は失敗。12 枚が置かれた今、
  check.sh の `--require-shots-once-placed` はこれと同じ点検になる）
- TC-065 `shots_placed`・`--require-shots-once-placed`（部品。TC-039 の部品）: 12 枚のどれも置かれていなければ TC-061 と同じ点検、
  1 枚でも置かれていれば TC-039 と同じ点検（記号リンクも置かれたものとして数える）
- TC-063 `check_background`: `assets/background.jpg` があればモックの画像とバイトが同じ（ないときは通す。記号リンク・ファイルでないものは失敗）
- TC-064 `check_background(require=True)`（`--require-background`）: 上に加えて、ないときも失敗（本物のレポジトリは TC-064 のテストが require=True で確かめる）
- TC-082 `check_review`: compare.md の M2 のデザインレビューの観点の表が REQ-134〜REQ-139 をちょうど 1 回ずつ持ち、判定が 未・よい・直す のどれか
- TC-083 `check_revisions`: 同じ節の直しの指示の表の形（行 0 は通す。行があれば実在する PNG と 未・済み の記録）
- TC-040 `check_pages`: 生成した全ページの viewport・本文へ・aria-current・3 段の幅の区切り・390px で 1 列の定義（--dist があるとき）
"""
import argparse
import re
import sys
from pathlib import Path

MOCK_DIR = ".ai/design/mock/ac-timeline"
MOCK_REF = f"`{MOCK_DIR}/`"
NOTES = ".ai/design/notes.md"
COMPARE = ".ai/design/compare.md"
BACKGROUND = "assets/background.jpg"
BACKGROUND_SOURCE = ".ai/design/mock/master-images/20261211-948c3381-01.jpg"
MOCK_FILES = ("index.html", "development.html", "metrics.html", "architecture.html", "developer.html", "style.css")
MOCK_SCREENS = ("index.html", "architecture.html", "development.html", "metrics.html", "developer.html", "updates.html")

# (ページ, 目印の名前, 生成したページ)。目印の名前はスクリーンショットの名前に使う
PAGES = (
    ("Overview", "overview", "index.html"),
    ("Development", "development", "development.html"),
    ("Metrics", "metrics", "metrics.html"),
    ("Architecture", "architecture", "architecture.html"),
    ("Developer", "developer", "developer.html"),
    ("更新履歴", "updates", "updates.html"),
)
WIDTHS = (("PC", "pc"), ("スマートフォン", "sp"))
HEADER = ("ページ", "幅", "モック", "生成したページ", "スクリーンショット", "撮った", "ジョブが確かめたこと", "違い")
DONE = "済み"
PENDING = "未（G-059）"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# M2 のデザインレビュー（TC-082・TC-083）
REVIEW_SECTION = "## M2 のデザインレビュー"
VIEWPOINT_HEADING = "### 観点"
REVISION_HEADING = "### 直しの指示"
REVIEW_HEADER = ("観点", "REQ", "見る画面", "notes.md 3. の応え", "判定")
VERDICTS = ("未", "よい", "直す")
REVISION_HEADER = ("指示", "直した画面", "スクリーンショット", "確かめた記録")
RECORDS = ("未", "済み")
VIEWPOINTS = {
    "REQ-134": "コンセプト・世界観が伝わるか",
    "REQ-135": "必要な情報を短時間で把握できるか",
    "REQ-136": "技術情報とビジュアルのバランス",
    "REQ-137": "メトリクスが誤解なく読めるか",
    "REQ-138": "開発進捗が時系列で理解できるか",
    "REQ-139": "Developer が採用用途として成立するか",
    "REQ-141": "装飾過多にならず、信頼感・完成度があるか",
}
# REQ-140 は `## 比べ` の表で受け、この表には足さない。REQ-141 の行は G-076（PS-188）が足す
REQUIRED_REQS = tuple(f"REQ-{n}" for n in range(134, 140))

_MEDIA = re.compile(r"@media\s*\(\s*max-width:\s*(\d+)px\s*\)\s*\{")
_ONE_COL = r"\{[^}]*grid-template-columns:\s*minmax\(0,\s*1fr\)"


def _read(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError:
        return None


def _sections(text):
    """{見出しの行: [本文の文字列, ...]}。コードの囲みの中の `## ` は見出しに数えない。"""
    found, current, fence = {}, None, False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            current = line.rstrip()
            found.setdefault(current, []).append([])
            continue
        if current is not None:
            found[current][-1].append(line)
    return {k: ["\n".join(b) for b in v] for k, v in found.items()}


def check_mock(repo):
    """TC-001。問題の行の list。"""
    repo = Path(repo)
    problems = []
    for name in MOCK_FILES:
        rel = f"{MOCK_DIR}/{name}"
        text = _read(repo / rel)
        if text is None:
            problems.append(f"TC-001: {rel}: ファイルがない")
        elif not text.strip():
            problems.append(f"TC-001: {rel}: 空")
        elif name == "style.css" and "color-scheme: dark" not in text:
            problems.append(f"TC-001: {rel}: ダークテーマの記述がない")
    notes = _read(repo / NOTES)
    if notes is None:
        problems.append(f"TC-001: {NOTES}: ファイルがない")
    elif "ダーク" not in notes:
        problems.append(f"TC-001: {NOTES}: ダークテーマの記述がない")
    return problems


def check_screens(repo):
    """TC-105。モックの 6 画面（updates.html を含む）があり空でない。問題の行の list。"""
    repo = Path(repo)
    problems = []
    for name in MOCK_SCREENS:
        rel = f"{MOCK_DIR}/{name}"
        text = _read(repo / rel)
        if text is None:
            problems.append(f"TC-105: {rel}: ファイルがない")
        elif not text.strip():
            problems.append(f"TC-105: {rel}: 空")
    return problems


def check_agreement(repo):
    """TC-002。問題の行の list。"""
    repo = Path(repo)
    problems = []
    notes = _read(repo / NOTES)
    if notes is None:
        problems.append(f"TC-002: {NOTES}: ファイルがない")
    else:
        if not any(line.startswith("状態: 確かめ済み") for line in notes.splitlines()):
            problems.append(f"TC-002: {NOTES}: 状態の行がない")
        bodies = _sections(notes).get("## 6. 合意した見た目の選択", [])
        if len(bodies) != 1:
            problems.append(f"TC-002: {NOTES}: 合意の節がちょうど 1 つでない")
        elif "合意" not in bodies[0]:
            problems.append(f"TC-002: {NOTES}: 合意の記述がない")
    compare = _read(repo / COMPARE)
    if compare is None:
        problems.append(f"TC-002: {COMPARE}: ファイルがない")
    else:
        lines = [x for x in compare.splitlines() if x.startswith("基準:")]
        if len(lines) != 1:
            problems.append(f"TC-002: {COMPARE}: 基準の行がちょうど 1 つでない")
        elif MOCK_REF not in lines[0]:
            problems.append(f"TC-002: {COMPARE}: 基準が ac-timeline を指さない")
        elif not (repo / MOCK_DIR).is_dir():
            problems.append(f"TC-002: {COMPARE}: 基準のモックが実在しない")
    return problems


def _cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def check_compare(repo, require_shots=False):
    """比べの表の点検。問題の行の list。

    require_shots=False（TC-061。部品）: 表の形と、「撮った」が済みの行の PNG を確かめ、未（G-059）の行を通す。
    require_shots=True（TC-039）: 上に加えて、全行が実在する PNG を指す（未の行は失敗）。
    """
    repo = Path(repo)
    tc = "TC-039" if require_shots else "TC-061"
    text = _read(repo / COMPARE)
    if text is None:
        return [f"{tc}: {COMPARE}: ファイルがない"]
    bodies = _sections(text).get("## 比べ", [])
    if len(bodies) != 1:
        return [f"{tc}: {COMPARE}: 比べの節がちょうど 1 つでない"]
    table = [x for x in bodies[0].splitlines() if x.lstrip().startswith("|")]
    if len(table) < 2 or tuple(_cells(table[0])) != HEADER:
        return [f"{tc}: {COMPARE}: 表の見出しが決まった列でない"]
    problems, seen = [], {}
    for line in table[2:]:
        cells = _cells(line)
        if len(cells) != len(HEADER):
            problems.append(f"{tc}: {COMPARE}: 行の列の数が違う")
            continue
        page, width, mock, gen, shot, taken = cells[:6]
        known = [p for p in PAGES if p[0] == page]
        wid = [w for w in WIDTHS if w[0] == width]
        if not known or not wid:
            problems.append(f"{tc}: {COMPARE}: 知らないページか幅の行がある")
            continue
        _, slug, gen_file = known[0]
        key = (page, width)
        seen[key] = seen.get(key, 0) + 1
        label = f"{page}・{width}"
        if mock.strip("`") != f"{MOCK_DIR}/{gen_file}" or not (repo / mock.strip("`")).is_file():
            problems.append(f"{tc}: {COMPARE}: {label}: モックのパスが違うか実在しない")
        if gen.strip("`") != gen_file:
            problems.append(f"{tc}: {COMPARE}: {label}: 生成したページの名前が違う")
        shot_path = shot.strip("`")
        if shot_path != f"shots/{slug}-{wid[0][1]}.png":
            problems.append(f"{tc}: {COMPARE}: {label}: スクリーンショットの名前が違う")
        elif taken == DONE:
            data = _read_bytes(repo / ".ai" / "design" / shot_path)
            if data is None:
                problems.append(f"{tc}: {COMPARE}: {label}: スクリーンショットが実在しない")
            elif not data.startswith(PNG_MAGIC):
                problems.append(f"{tc}: {COMPARE}: {label}: スクリーンショットが PNG でない")
        elif taken == PENDING:
            if require_shots:
                problems.append(f"{tc}: {COMPARE}: {label}: スクリーンショットが未")
        else:
            problems.append(f"{tc}: {COMPARE}: {label}: 「撮った」の値が違う")
    for page, _, _ in PAGES:
        for width, _ in WIDTHS:
            n = seen.get((page, width), 0)
            if n == 0:
                problems.append(f"{tc}: {COMPARE}: {page}・{width}: 行が欠けている")
            elif n > 1:
                problems.append(f"{tc}: {COMPARE}: {page}・{width}: 行が重なっている")
    return problems


def shots_placed(repo):
    """12 個の名前のどれかが置かれていれば True（TC-065。記号リンクも置かれたものとして数える）。"""
    shots = Path(repo) / ".ai" / "design" / "shots"
    return any((shots / f"{slug}-{mark}.png").is_symlink() or (shots / f"{slug}-{mark}.png").exists()
               for _, slug, _ in PAGES for _, mark in WIDTHS)


def _read_bytes(path):
    try:
        return Path(path).read_bytes()
    except OSError:
        return None


def check_background(repo, require=False):
    """背景の画像の点検。問題の行の list。バイトの中身も大きさも出さない。

    require=False（TC-063。部品）: `assets/background.jpg` があれば、モックの画像とバイトが同じこと。ないときは通す。
    require=True（TC-064）: 上に加えて、ないときも失敗にする（`--require-background`。本物のレポジトリは TC-064 のテストが確かめる）。
    """
    repo = Path(repo)
    tc = "TC-064" if require else "TC-063"
    source = _read_bytes(repo / BACKGROUND_SOURCE)
    if source is None:
        return [f"{tc}: {BACKGROUND_SOURCE}: ファイルがない"]
    target = repo / BACKGROUND
    if not target.is_symlink() and not target.exists():
        return [f"{tc}: {BACKGROUND}: ファイルがない"] if require else []
    if target.is_symlink():  # git の中で同じ blob を求めるため、記号リンクは断る [assumed]
        return [f"{tc}: {BACKGROUND}: 記号リンク"]
    if not target.is_file():
        return [f"{tc}: {BACKGROUND}: ファイルでない"]
    data = _read_bytes(target)
    if data is None:
        return [f"{tc}: {BACKGROUND}: ファイルでない"]
    if data != source:
        return [f"{tc}: {BACKGROUND}: モックの画像とバイトが違う"]
    return []


def _media_blocks(css):
    """[(幅, 塊の中身)]。波括弧の対応で塊の終わりを求める。"""
    blocks = []
    for m in _MEDIA.finditer(css):
        depth, i = 1, m.end()
        while i < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[i], 0)
            i += 1
        blocks.append((int(m.group(1)), css[m.end():i - 1]))
    return blocks


def check_pages(dist):
    """TC-040。生成した出力先を見る。問題の行の list。"""
    dist = Path(dist)
    problems = []
    for _, _, name in PAGES:
        rel = f"dist/{name}"
        html = _read(dist / name)
        if html is None:
            problems.append(f"TC-040: {rel}: ファイルがない")
            continue
        if not re.search(r'<meta name="viewport" content="[^"]*width=device-width', html):
            problems.append(f"TC-040: {rel}: viewport の meta がない")
        if '<a class="skip" href="#main">本文へ</a>' not in html:
            problems.append(f"TC-040: {rel}: 本文への飛び先のリンクがない")
        if 'id="main"' not in html:
            problems.append(f"TC-040: {rel}: 本文への飛び先がない")
        hrefs = re.findall(r'<a href="([^"]*)" aria-current="page"', html)
        if not hrefs or html.count('aria-current="page"') != len(hrefs):
            problems.append(f"TC-040: {rel}: aria-current がない")
        elif any(h != name for h in hrefs):
            problems.append(f"TC-040: {rel}: aria-current が別のページを指す")
    css = _read(dist / "style.css")
    if css is None:
        return problems + ["TC-040: dist/style.css: ファイルがない"]
    blocks = _media_blocks(css)
    if sorted(w for w, _ in blocks) != [639, 1079]:
        problems.append("TC-040: dist/style.css: 幅の区切りが 1079px と 639px の 2 つでない")
        return problems
    body = dict(blocks)
    if not re.search(r"\.side\s*\{\s*display:\s*none;\s*\}", body[1079]):
        problems.append("TC-040: dist/style.css: 1079px 以下でサイドナビを隠す規則がない")
    if not re.search(r"\.dash\s*" + _ONE_COL, body[639]):
        problems.append("TC-040: dist/style.css: 639px 以下で .dash が 1 列の規則がない")
    if not re.search(r"\.features,\s*\.bound,\s*\.two\s*" + _ONE_COL, body[639]):
        problems.append("TC-040: dist/style.css: 639px 以下で特徴・境界・2 段が 1 列の規則がない")
    return problems


def _subsections(text):
    """{`### ` の見出しの行: [本文の文字列, ...]}。コードの囲みの中は数えない。"""
    found, current, fence = {}, None, False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("### "):
            current = line.rstrip()
            found.setdefault(current, []).append([])
            continue
        if current is not None:
            found[current][-1].append(line)
    return {k: ["\n".join(b) for b in v] for k, v in found.items()}


def _table_rows(body):
    """表の行（見出し・区切りの行を除く）。見出しの行も返す: (見出しの行の cells, [行の cells])。"""
    table = [x for x in body.splitlines() if x.lstrip().startswith("|")]
    if len(table) < 2:
        return None, []
    return tuple(_cells(table[0])), [_cells(x) for x in table[2:]]


def _real_png(repo, shot_path):
    """`shots/<名前>.png`（`.ai/design/shots/` の直下）が実在する PNG（記号リンクでない）なら True。"""
    if not re.fullmatch(r"shots/[A-Za-z0-9_-][A-Za-z0-9_.-]*\.png", shot_path) or ".." in shot_path:
        return False
    path = Path(repo) / ".ai" / "design" / shot_path
    if path.is_symlink() or not path.is_file():
        return False
    data = _read_bytes(path)
    return data is not None and data.startswith(PNG_MAGIC)


def _review_subsection(repo, tc, heading):
    """(問題の list, 小節の本文)。節か小節がちょうど 1 つでなければ本文は None。"""
    text = _read(Path(repo) / COMPARE)
    if text is None:
        return [f"{tc}: {COMPARE}: ファイルがない"], None
    bodies = _sections(text).get(REVIEW_SECTION, [])
    if len(bodies) != 1:
        return [f"{tc}: {COMPARE}: M2 のデザインレビューの節がちょうど 1 つでない"], None
    subs = _subsections(bodies[0]).get(heading, [])
    if len(subs) != 1:
        return [f"{tc}: {COMPARE}: {heading[4:]}の小節がちょうど 1 つでない"], None
    return [], subs[0]


def check_review(repo):
    """TC-082。M2 のデザインレビューの観点の表。問題の行の list。値は出さない。"""
    problems, body = _review_subsection(repo, "TC-082", VIEWPOINT_HEADING)
    if body is None:
        return problems
    header, rows = _table_rows(body)
    if header != REVIEW_HEADER:
        return [f"TC-082: {COMPARE}: 観点の表の見出しが決まった列でない"]
    seen = {}
    for cells in rows:
        if len(cells) != len(REVIEW_HEADER):
            problems.append(f"TC-082: {COMPARE}: 観点の行の列の数が違う")
            continue
        name, req, screen, answer, verdict = cells
        if req not in VIEWPOINTS:
            problems.append(f"TC-082: {COMPARE}: 知らない REQ の行がある")
            continue
        seen[req] = seen.get(req, 0) + 1
        if name != VIEWPOINTS[req]:
            problems.append(f"TC-082: {COMPARE}: {req}: 観点と REQ が合わない")
        if verdict not in VERDICTS:
            problems.append(f"TC-082: {COMPARE}: {req}: 判定が未・よい・直すのどれでもない")
        if not answer:
            problems.append(f"TC-082: {COMPARE}: {req}: notes.md 3. の応えが空")
        if req == "REQ-139" and "公開前検証" not in screen:
            problems.append(f"TC-082: {COMPARE}: {req}: 見る画面に公開前検証がない")
        for shot in re.findall(r"`(shots/[^`]*\.png)`", screen):  # [assumed] PS-181 が置く PNG の実在
            if not _real_png(repo, shot):
                problems.append(f"TC-082: {COMPARE}: {req}: 見る画面の PNG が実在しない")
    for req in VIEWPOINTS:
        n = seen.get(req, 0)
        if n == 0 and req in REQUIRED_REQS:
            problems.append(f"TC-082: {COMPARE}: {req}: 行が欠けている")
        elif n > 1:
            problems.append(f"TC-082: {COMPARE}: {req}: 行が重なっている")
    return problems


def check_revisions(repo):
    """TC-083。M2 のデザインレビューの直しの指示の表。行 0 は通る。問題の行の list。値は出さない。"""
    problems, body = _review_subsection(repo, "TC-083", REVISION_HEADING)
    if body is None:
        return problems
    header, rows = _table_rows(body)
    if header != REVISION_HEADER:
        return [f"TC-083: {COMPARE}: 直しの指示の表の見出しが決まった列でない"]
    for cells in rows:
        if len(cells) != len(REVISION_HEADER):
            problems.append(f"TC-083: {COMPARE}: 直しの指示の行の列の数が違う")
            continue
        shot, record = cells[2].strip("`"), cells[3]
        if not _real_png(repo, shot):
            problems.append(f"TC-083: {COMPARE}: スクリーンショットが決まった形でないか実在する PNG でない")
        if record not in RECORDS:
            problems.append(f"TC-083: {COMPARE}: 確かめた記録が未・済みのどちらでもない")
    return problems


def main(argv):
    parser = argparse.ArgumentParser(prog="python3 -m tests.check_design")
    parser.add_argument("--repo", required=True)
    parser.add_argument("--dist")
    parser.add_argument("--require-shots", action="store_true")  # 12 枚の実在も求める（TC-039。PS-097 から）
    # 1 枚でも置かれていれば 12 枚の実在を求める（TC-065。置かれるまでは TC-061 と同じ）
    parser.add_argument("--require-shots-once-placed", action="store_true")
    parser.add_argument("--require-background", action="store_true")  # 背景の画像の実在も求める（TC-064）
    args = parser.parse_args(argv)  # 引数の誤りは終了の値 2
    if not Path(args.repo).is_dir() or (args.dist is not None and not Path(args.dist).is_dir()):
        print("デザインの点検: 場所が読めない", file=sys.stderr)
        return 2
    require_shots = args.require_shots or (args.require_shots_once_placed and shots_placed(args.repo))
    problems = check_mock(args.repo) + check_screens(args.repo) + check_agreement(args.repo) + check_compare(args.repo, require_shots)
    problems += check_background(args.repo, args.require_background)
    problems += check_review(args.repo) + check_revisions(args.repo)
    if args.dist is not None:
        problems += check_pages(args.dist)
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
