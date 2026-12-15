# PS-058 地図 .ai/INDEX.md に PS-054 のあとに足された文書を載せ、切れたリンクを直す
状態: done
M: M1
種類: 地図と図

## 目的

受け入れ条件 7（地図の切れと漏れが 0 件）を、PS-054 のあとに `.ai/` に足されたファイル（PS-055〜PS-057 のチケット・
このチケット・`.ai/triage.md`・PS-057 が足した `.ai/reviews/0010-m1-sequence-design-review.md`）について確かめ直す。

develop（f58e53a）で調べた結果:

- 漏れ: `.ai/` 配下のファイルは、まだないこのチケットのほかは、どれも地図にバッククォートで出ていた。PS-055〜PS-057 の
  チケット・`.ai/triage.md`・`.ai/reviews/0009-phase-evaluation-2026-12-15.md`・`.ai/reviews/0010-m1-sequence-design-review.md`
  は PS-054 と PS-057 の変更で載せ済み。漏れは 1 件（このチケット）
- 切れ: 地図に Markdown のリンクはない。バッククォートの語のうちレポジトリにないものは `--version`・`[assumed]`・`open`・
  `done`・`状態:` だけで、どれもパスではない。直す切れは 0 件
- 段階の評価の記録: この変更は評価の記録を足さないので、評価ごとの行は足さない（AUT-57。地図の今の扱い）

## 範囲

- 作る: このチケット
- 変える: `.ai/INDEX.md`（「チケット」の表に PS-058 の行を足すだけ。ほかの行の並びと説明は変えない）
- 変えない: `.ai/mvp.md`・`.ai/design/`（モックと `.ai/design/notes.md`）・`.ai/roadmap.md`・`.ai/status.md`・ほかのすべての
  `.ai/` のファイル

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] 次のパスが、どれも `.ai/INDEX.md` にバッククォートかリンクで書かれている:
  `.ai/tickets/PS-055-triage-decide-now-item.md`・`.ai/tickets/PS-056-g046-ps020-ps048-adr-0006-refs.md`・
  `.ai/tickets/PS-057-r032-m1-design-review.md`・`.ai/tickets/PS-058-index-map-after-ps054.md`・`.ai/triage.md`・
  `.ai/reviews/0010-m1-sequence-design-review.md`
- [x] `.ai/INDEX.md` のリンクの先が、どれも develop にあるファイルを指す（リンクは 0 件。バッククォートのパスも、
  `--version`・`[assumed]`・`open`・`done`・`状態:` のようなパスでない語を除いて、どれもある）
- [x] `sh scripts/check.sh` が通る
