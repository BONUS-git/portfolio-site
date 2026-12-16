# PS-095 R-041 `content/` の知らないファイルと記号リンクを断る
状態: open
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0012-m1-security-review.md` の R-041（重大）への対応。公開前検証が読むのは `content/` の 6 つの JSON と
`content/text/` の下だけで、それ以外のファイルは C1〜C7 にかからない。`content/` に置けるものを決まった形に限り、
知らないファイルと記号リンクを断る。

## 範囲

- `tools/verify/` に、`content/` の下のファイルの点検を足す: 置けるのは 6 つの JSON（`overview.json`・`development.json`・
  `metrics.json`・`architecture.json`・`developer.json`・`updates.json`）と `content/text/*.md` だけ。それ以外のファイルと、
  記号リンク（JSON 本体も含む）は項目 `スキーマ` で断る（出力は `<パス>: $: スキーマ` だけで、値は出さない）
- テストは TC-059 で、`.ai/tests/test-plan.md` に行を足し、`scripts/check.sh` から動かす
- `.ai/roadmap.md` 4. の表にこのチケットの行（TC-059）を足す。`.ai/security.md` の S-11 と `.ai/api.md` 3.5 の断る条件を同じ変更でそろえる
- 変えない: `.ai/mvp.md`・`.ai/status.md`・done のチケット・C1〜C7 の規則

## 依存

なし（公開前検証 `tools/verify/` を作った PS-068〜PS-072 はすべて done）。

`.ai/roadmap.md` 4. の表のこのチケットの行は、この実装の変更で足す（上の範囲）。足す行の「前に要るもの」は「なし」。
M1-7 の全体の確かめ（PS-081・PS-082）より前に済ませる `[assumed]`: 同じ表の PS-081 の行の「前に要るもの」にこのチケットを
入れる（重大の指摘なので、確かめる前に直す）。

## 受け入れ確認

- [ ] `content/` の直下と `content/text/` の下に知らないファイルを置いた一時のデータで、`python3 -m tools.verify content` が終了の値 1・項目 `スキーマ` で失敗し、サンプルは通る
- [ ] 記号リンクの JSON・記号リンクの本文で同じく失敗する
- [ ] 失敗の出力にファイルの中身が出ない
- [ ] TC-059 が `.ai/tests/test-plan.md` にあり、テストの名前に TC-059 を含む
- [ ] `.ai/security.md` の S-11 と `.ai/api.md` 3.5 がそろっている
- [ ] `sh scripts/check.sh` が通る
