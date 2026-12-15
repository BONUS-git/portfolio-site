# PS-060 R-034 `scripts/check.sh` が何を動かすかが文書でそろわない
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0010-m1-sequence-design-review.md` の中の指摘 R-034（区別は中）に対応する。

指摘の中身: `.ai/architecture.md` 2.1 は `scripts/check.sh` が公開前検証・ページの生成・ビルドの結果の検査を動かすとし、
`.ai/roadmap.md` M1-2 は版の点検を置くとするのに、図 `.ai/diagrams/sequence-m1-update-receive.md` と `.ai/async.md` 3.3 には
版の点検・ページの生成・ビルドの結果の検査がない。`.ai/async.md` 3.3 は「レポジトリの中には書かない」とするので、
生成の先も決まっていない。M1-2〜M1-4 の実装のチケットが、何をどの順に動かし、どこに書くかを文書から決められない。

M1 の中の文書どうしの食い違いで、マスターの判断は要らない。決める中身は ADR 0005 の決定の細部なので、
`.ai/open-questions.md`・`.ai/gaps.md`・ADR には足さず、`[assumed]` で書く。

決めた段の並び `[assumed]`（すべての文書で同じ語と順）:

- 今ある固定の点検（文書の点検・S-01・S-02・S-17）
- ① 版の点検（`.python-version`）→ ② `content/` の外の点検（`CHECK_PR_BASE` があるときだけ）→ ③ 公開前検証（偽の一覧）→
  ④ `mktemp -d` で作るレポジトリの外の一時の場所へのページの生成 → ⑤ その場所への `--dist` の検査 → ⑥ テスト
- 一時の場所は `trap` で消し、`dist/` は作らず消さない（`dist/` を作るのは `scripts/build.sh` だけ）

## 範囲

- 直す:
  1. `.ai/architecture.md` 2.1「入口の台本」の `scripts/check.sh` の行
  2. `.ai/async.md` 3.3（FR・入力と出力・冪等性・失敗とやり直し）
  3. `.ai/api.md` 3.2 の入口の表（`tools.build`・`tools.verify --dist`・`scripts/check.sh` の行）と 3.3 の表の「送るたびの実行」の行
  4. `.ai/diagrams/sequence-m1-update-receive.md`
  5. `.ai/roadmap.md` 2. の M1-4・M1-6
  6. `.ai/security.md` 6. の S-14 の「動かす場所」
- 変える: `.ai/roadmap.md` 4. の表（PS-060 の行）・`.ai/INDEX.md` の「チケット」の表（PS-060 の行。ほかの行は変えない）
- 読んで合うことを確かめ、変えない: `.ai/adr/0005-*`・`.ai/environment.md` の版の固定の行・`.ai/architecture.md` 2.3 と
  3. の版の固定の行・`.ai/db.md` 3.5
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/gaps.md`・`.ai/open-questions.md`・`.ai/reviews/`・
  R-035〜R-038 の箇所・`scripts/`・`tests/`（段を実装するのは M1-2〜M1-6）

## 依存

- 前に要るもの: なし（`.ai/roadmap.md` 4. の表のこのチケットの行）

## 受け入れ確認

- [x] `.ai/architecture.md` 2.1 の `scripts/check.sh` の行に、① 版の点検 → ② `content/` の外の点検 → ③ 公開前検証 →
  ④ 一時の場所へのページの生成 → ⑤ `--dist` の検査 → ⑥ テストの順と、`dist/` を作らないことが書かれ、「上の 3 つ」がない
- [x] `.ai/async.md` 3.3 の FR に FR-037、入力に `.python-version`・`content/`・`schema/`・`templates/`・`assets/`、「順」に
  ①〜⑥、「書くもの」に一時の場所を `mktemp` で作り `trap` で消すことと `dist/` を作らず消さないことが書かれている
- [x] `.ai/async.md` 3.3 の冪等性に生成の先も実行のたびに新しく作ることが、失敗とやり直しの `trap` の項に生成の先も消すことが
  書かれている
- [x] `.ai/api.md` 3.2 の入口の表の `tools.build` の行に出力先が 2 つめの引数であること、`tools.verify --dist` の行に
  `--dist` の値の場所を読むこと、`scripts/check.sh` の行に①〜⑥と一時の場所が書かれている
- [x] `.ai/api.md` 3.3 の表の「送るたびの実行」の行の動かすものに、版の点検・公開前検証・一時の場所への生成と `--dist` の検査・
  テストが書かれている
- [x] `.ai/diagrams/sequence-m1-update-receive.md` の `- FR:` に FR-037、`- ADR:` に 0005 があり、図が版の点検の分かれ →
  `CHECK_PR_BASE` の分かれ → 公開前検証 → 一時の場所の生成（失敗の分かれ）→ `--dist` の検査（分かれ）→ テスト →
  `check: ok` の順で、Note に一時の場所を `trap` で消すことがあり、Mermaid のブロックが 1 つである
- [x] `.ai/roadmap.md` 2. の M1-4 に「一時の場所にページを生成し、その場所にビルドの結果の検査を動かす（`dist/` を作らない）」、
  M1-6 の `content/` の外の点検の項目に「版の点検のあと・公開前検証の前に動かす」が書かれている
- [x] `.ai/security.md` 6. の S-14 の動かす場所に、`scripts/build.sh` から `dist/` に、`scripts/check.sh` から一時の場所に
  `--dist` を動かすことが書かれている
- [x] `.ai/roadmap.md` 4. の表に PS-060 の行がある
- [x] `.ai/INDEX.md` の「チケット」の表に PS-060 の行があり、ほかの行は変わっていない
- [x] `.ai/open-questions.md` と `.ai/gaps.md` に、この変更で足した行がない
- [x] 「変えない」に挙げたファイルが変わっていない
- [x] 変えたファイルに、ホームを指す絶対パスが 0 件である
- [x] `sh scripts/check.sh` が通る
