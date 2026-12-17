# PS-081 M1-7 モックとの比べと M1-1 の点検
状態: done
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-7（F-11。FR-035）と M1-1（F-01。FR-001・FR-002）。各ページを PC とスマートフォンの幅で確かめたモックと比べて
`.ai/design/compare.md` に残し、モックと合意の記述を `scripts/check.sh` から点検する。受け持つ TC は
`.ai/tests/test-plan.md` の TC-001・TC-002・TC-061・TC-040。TC-039（12 枚のスクリーンショットの実在）は PS-097 が受け持つ。

## 範囲

- 作る: `.ai/design/compare.md`（全ページ × PC・スマートフォンの行。スクリーンショットは `.ai/design/shots/`）。ジョブが
  動かせる範囲の比べ（生成した HTML と CSS の確かめ）を書き、画像を撮れない部分は撮れないと書く。マスターが見て判断する部分は
  マスターが確かめるものに残す
- 作る: M1-1 の点検（モックのファイルがそろい、`design/notes.md` と `style.css` にダークテーマと合意の記述がある）と、
  幅の定義の点検（`<meta name="viewport"`・3 段の幅の区切り・`aria-current="page"`・「本文へ」）。`scripts/check.sh` から動かす
- 変える: `.ai/INDEX.md` に `compare.md` と `shots/` の行
- 変える: `.ai/gaps.md`（G-059 を足す）・`.ai/roadmap.md` 4. の PS-097 の行・`.ai/design/notes.md` 9.・
  `.ai/tests/test-plan.md` の TC-039・TC-061・`scripts/check.sh` の段を書く文書（`.ai/api.md`・`.ai/architecture.md`・`.ai/async.md`）
- 順: PS-092 は `.ai/roadmap.md` 4. のこのチケットの行の「前に要るもの」に入っている。PS-093・PS-095・PS-096 の
  あとの確かめは 4. の表の PS-097・PS-101 の行で待つ。比べの表の Overview の行と「全ページに共通の違い」は、PS-092・PS-093 がそれぞれの範囲で直す
  （このチケットでは直さない）。スクリーンショットは撮れない（G-059）ので、PS-097 が受け持つ
- 変えない: `.ai/mvp.md`・モック（`.ai/design/mock/`）・`.ai/status.md`・自動の実行の定義

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-7 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [x] TC-001: モックの 5 画面と `style.css` があり、ダークテーマの記述があることを点検が確かめる
- [x] TC-002: `notes.md` の合意の記述と、`compare.md` の比べの基準が `ac-timeline` であることを点検が確かめる
- [x] TC-061: `compare.md` に全ページ × 2 つの幅の行があり、各行が決まった名前のスクリーンショットを指す形（「撮った」が
  `済み` の行は実在する PNG）を点検が確かめる。12 枚の実在を求める TC-039 は PS-097（G-059）
- [x] TC-040: 生成した全ページの viewport・3 段の幅の区切り・`aria-current="page"`・「本文へ」を点検が確かめる
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
- [x] `compare.md` の比べの表が、生成した今の画面の HTML と CSS と合っている（前に要るものが done になるごとに、PS-092・PS-093 が
  該当の行を直す）
