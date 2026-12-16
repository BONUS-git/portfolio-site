# PS-067 M1 の FR ごとのテスト項目書を書く
状態: open
M: M1
種類: テスト項目

## 目的

`.ai/roadmap.md` の M1 の行（`- M1: FR-001〜FR-033, FR-035〜FR-039`）にある FR のそれぞれに、`.ai/tests/test-plan.md` の
TC を 1 つ以上置き、M1 の実装のチケットとテストの名前が TC-NNN で結びつくようにする。

## 範囲

- 作る: `.ai/tests/test-plan.md`。表の形は `| TC-001 | FR-001 | 単体 | 確かめること | 受け持つチケット |`
  （列: TC・FR・種別・確かめること・受け持つチケット）
- 作る: TC の行を置く同じ変更で、その TC を受け持つ M1 の実装のチケット（`M: M1`・`種類: 実装`・`状態: open`）が
  まだなければ切る（`.ai/tickets/PS-NNN-題.md`。番号は `.ai/tickets/` の最大の次から）
- 変える: `.ai/roadmap.md` 4. の表の、受け持つチケットの行の TC の列に TC の番号を書く（行がなければ足す。
  4. の前書きの「テスト項目書はまだなく、TC はまだない」の文を今の状態に書き直す）
- 変える: `.ai/INDEX.md`（`.ai/tests/test-plan.md` の行と、新しく切ったチケットの「チケット」の表の行）
- 変えない: テストのコード（`tests/`）と `scripts/check.sh`（実装のチケットで足す）・`.ai/mvp.md`・`.ai/design/`・
  `.ai/status.md`

## 依存

- 前に要るもの: `.ai/requirements.md`（1. 機能要件・3. F と FR の対応）と `.ai/roadmap.md` の M1 の行（どちらもすでにある）

## 受け入れ確認

- [ ] `.ai/tests/test-plan.md` があり、表の各行が `| TC-NNN | FR-NNN | 種別 | … |` の形で書かれている
- [ ] `.ai/roadmap.md` の `- M1:` の行に挙がる FR のそれぞれが、表の 2 列目に 1 回以上出る
- [ ] 表の各行の受け持つチケットの列に、`.ai/tickets/` にあるチケットの ID が書かれている
- [ ] `.ai/roadmap.md` 4. の表で、受け持つチケットの行にその TC の番号が書かれている
- [ ] `.ai/INDEX.md` に `.ai/tests/test-plan.md` と新しく切ったチケットの行がある
- [ ] `sh scripts/check.sh` が通る
