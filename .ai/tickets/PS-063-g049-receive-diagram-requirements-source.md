# PS-063 受け取りの図と requirements.md の出どころをそろえる（G-049）
状態: done
M: M1
種類: 指摘の対応

## 目的

受け取りの図 `.ai/diagrams/sequence-m1-update-receive.md` と `.ai/requirements.md` 冒頭の、決定と食い違う記述を直す
（R-036・R-037・R-038・R-039）。決定の中身は変えない。

## 範囲

- 変える: `.ai/diagrams/sequence-m1-update-receive.md`
  - 公開前検証の終了の値 2 の alt の分かれを足す
  - 送る矢印に `at`・`summary`・`verification: passed` を書く
  - `- FR:` に FR-030 を足す
  - 「読み方」に FR-030・`.ai/db.md` 3.2 の参照つきの 1 項を足す
- 変える: `.ai/requirements.md` 冒頭の出どころを「採用の ADR 0001・0005・0006・0007」にする
- 変える: `.ai/roadmap.md` 4. の表に PS-063 の行を足す
- 変える: `.ai/gaps.md` の G-049 の理由に `残りはない` を書く
- 変える: `.ai/INDEX.md` の受け取りの図の行を図の見出しにそろえる（FR-015・FR-016・FR-030〜FR-033・FR-037、ADR 0007・0006・0001・0005）
- 変えない: `.ai/mvp.md`・ADR・ほかの図

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] 受け取りの図に、公開前検証の終了の値 2 の分かれがある
- [x] 送る矢印に `verification: passed` があり、`- FR:` に FR-030 がある
- [x] `.ai/requirements.md` 冒頭の出どころが「採用の ADR 0001・0005・0006・0007」になっている
- [x] 送る矢印に `at`・`summary`・`verification: passed` がある
- [x] 受け取りの図の「読み方」に FR-030 と `.ai/db.md` 3.2 を参照する項がある
- [x] `.ai/gaps.md` G-049 の理由に `残りはない` と PS-063 がある
- [x] `.ai/roadmap.md` 4. の表に PS-063 の行がある
- [x] `.ai/INDEX.md` の受け取りの図の行の FR・ADR が図の `- FR:`・`- ADR:` と同じ一覧である
- [x] `.ai/mvp.md` が変わっていない
- [x] 絶対パスがない
- [x] `sh scripts/check.sh` が通る
