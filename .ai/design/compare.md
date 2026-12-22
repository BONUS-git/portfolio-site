# 生成したページとモックの比べ

基準: `.ai/design/mock/ac-timeline/`（マスターが確かめたモック。`.ai/design/notes.md` 6. の合意）
幅: PC は 1280px、スマートフォンは 390px `[assumed]`（`.ai/design/notes.md` 1. の見方と同じ）
対象: `scripts/build-site.sh` が作る `dist/` の 6 ページ（`index.html`・`development.html`・`metrics.html`・`architecture.html`・
`developer.html`・`updates.html`）。点検は `tests/check_design.py`（TC-061・TC-040・TC-065。`scripts/check.sh` から動く。TC-065 は 12 枚のどれも置かれていなければ TC-061 と同じ点検、
1 枚でも置かれていれば 12 枚の実在と全行の `済み`（TC-039）を求める。`--require-shots` への替えは PS-097）

## 読み方

- 「ジョブが確かめたこと」は、ジョブが動かせる範囲の確かめ。生成した HTML と `assets/style.css` の構造を、モックの HTML と
  `style.css` と読み比べた結果で、画面は見ていない。構造の一部は `tests/check_design.py` が毎回確かめる（TC-040: viewport・
  「本文へ」・`aria-current="page"`・3 段の幅の区切り・390px で 1 列になる規則）
- 全行の「ジョブが確かめたこと」は、背景の画像（TC-063・TC-064）と `content/` の守り（S-11・TC-059、S-23・TC-060）が入った
  `scripts/check.sh` の生成（`dist/` の 8 ファイル）を読んだ結果
- 背景の規則（`body::after`・4:3 の境・mask）は、モックとは画像のパスが違うだけ
- 見た目（面の並び・背景の画像の見え方・mask の境・文字の折り返し）は、ジョブがブラウザを動かせず画像を撮れないので確かめていない。
  マスターが `.ai/design/notes.md` 1. の見方で確かめるものに残す。スクリーンショットを撮る作業は G-059（M1）。
  撮るまで「撮った」は `未（G-059）` で、撮ったら `済み` にする。1 枚でも置くと TC-065 が全行の `済み` と 12 枚の実在を求めるので、
  12 枚と全行の `済み` は同じコミットで置く（`.ai/design/shots/README.md` の手順 3.）
- 「違い」は `.ai/design/notes.md` 9. のそのページの節の要点。9. にない違いが見つかったら、理由と一緒に 9. へ足す

## 全ページに共通の違い

- モックの印（`.mockbar`・`.mock-note`）は出さない。生成したページはモックでないため
- 殻（viewport の meta・「本文へ」・`id="main"`・上のバーと `<details>` のメニュー・サイドナビ・本文の下の最近の更新）は
  `templates/layout.html` から全ページに同じ形で出る

## 比べ

| ページ | 幅 | モック | 生成したページ | スクリーンショット | 撮った | ジョブが確かめたこと | 違い |
|---|---|---|---|---|---|---|---|
| Overview | PC | `.ai/design/mock/ac-timeline/index.html` | `index.html` | shots/overview-pc.png | 未（G-059） | 1080px 以上で幅 248px の固定のサイドナビ（ナビ・稼働の点・最近の更新の rail）と本文の 2 段。`.dash` は 6 列の格子、`.facts` は 5 列。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`）。概要の幅 36em の右に画像の横顔が見える規則 | 「いまの動き」は `development.json` の `history` の新しい順の先頭 4 件（モックと同じ件数）で、0 件なら Development と同じ空の文を出す（モックに空の状態はない）。プロジェクトの panel は `projects` を全部出す（モックは 3 件、今は 1 件）。名前に「（このサイト）」は付けない。メトリクスの tile は分子と分母の代わりに期間と注記。ナビと導線は `site.json` から作る |
| Overview | スマートフォン | `.ai/design/mock/ac-timeline/index.html` | `index.html` | shots/overview-sp.png | 未（G-059） | 1079px 以下でサイドナビを隠し、上のバーと `<details>` のメニューに替わる。最近の更新は本文の下。639px 以下で `.dash`・`.features`・`.mini-projects` は 1 列、`.facts` は 2 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
| Development | PC | `.ai/design/mock/ac-timeline/development.html` | `development.html` | shots/development-pc.png | 未（G-059） | サイドナビと rail の構造は Overview と同じ。タイムラインと `.projects`（幅 260px 以上で並ぶ自動の列）。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`） | プロジェクトは 1 件（モックは 3 件）。名前の添え書きなし。0 件の空の文を足した。履歴は新しい順に並べ替える |
| Development | スマートフォン | `.ai/design/mock/ac-timeline/development.html` | `development.html` | shots/development-sp.png | 未（G-059） | 上のバーとメニュー、rail が本文の下。`.projects` は 358px の本文の幅に 260px の列が 2 つ入らず 1 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
| Metrics | PC | `.ai/design/mock/ac-timeline/metrics.html` | `metrics.html` | shots/metrics-pc.png | 未（G-059） | サイドナビと rail の構造は Overview と同じ。指標のカードは `.mgrid`（幅 260px 以上で並ぶ自動の列）、凡例と推移の図。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`） | 分母と分子の代わりに算出方法の文。折りたたみは 4 項目。凡例に「計測中」を足し 5 区分。見出しの期間は出さない。制約に未計測の指標ごとの 1 文を足す |
| Metrics | スマートフォン | `.ai/design/mock/ac-timeline/metrics.html` | `metrics.html` | shots/metrics-sp.png | 未（G-059） | 上のバーとメニュー、rail が本文の下。`.mgrid` は 1 列、`.tiles` は 2 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
| Architecture | PC | `.ai/design/mock/ac-timeline/architecture.html` | `architecture.html` | shots/architecture-pc.png | 未（G-059） | サイドナビと rail の構造は Overview と同じ。横の構成図（`.arch-wide`）と、承認の境界 `.bound` の 2 列。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`） | 構成図はデータから描く（箱は内部 1 つと公開側 1〜4 件）。要約の本文を図の下に足す。使用技術は役割の名前 |
| Architecture | スマートフォン | `.ai/design/mock/ac-timeline/architecture.html` | `architecture.html` | shots/architecture-sp.png | 未（G-059） | 上のバーとメニュー、rail が本文の下。639px 以下で横の図を隠して縦の図（`.arch-narrow`）に替え、`.bound` は 1 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
| Developer | PC | `.ai/design/mock/ac-timeline/developer.html` | `developer.html` | shots/developer-pc.png | 未（G-059） | サイドナビと rail の構造は Overview と同じ。`.profile` は横並び、`.two`（強みと関心）は 2 列。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`） | 開発経験の 1 件に「技術」の行を足す。技術スタックの添え書きは役割の名前の文。頭文字は表示名から作る |
| Developer | スマートフォン | `.ai/design/mock/ac-timeline/developer.html` | `developer.html` | shots/developer-sp.png | 未（G-059） | 上のバーとメニュー、rail が本文の下。639px 以下で `.profile` は縦並び、`.two` と `.stack` の行は 1 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
| 更新履歴 | PC | `.ai/design/mock/ac-timeline/updates.html` | `updates.html` | shots/updates-pc.png | 未（G-059） | サイドナビと rail の構造は Overview と同じ。更新の縦のタイムライン。背景の画像は 1280px の横長の画面で右寄せ、左の端を mask（`min-aspect-ratio: 4/3`） | 「マスター確認済み」の札と導入の文は出さない（OQ-005 の決定。G-068）。`datetime` は時差つき。件数はサンプルの 5 件。rail の下のリンクは「更新履歴を見る」 |
| 更新履歴 | スマートフォン | `.ai/design/mock/ac-timeline/updates.html` | `updates.html` | shots/updates-sp.png | 未（G-059） | 上のバーとメニュー、rail が本文の下。タイムラインは本文の幅いっぱいの 1 列。背景の画像は 390px の縦長の画面で上下の中央、上下の端を mask（`max-aspect-ratio: 4/3`） | PC と同じ |
