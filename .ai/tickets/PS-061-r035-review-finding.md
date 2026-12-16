# PS-061 R-035 Overview のメトリクスの抜粋の出どころが決まっていない
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0010-m1-sequence-design-review.md` の中の指摘 R-035（区別は中）に対応する。

指摘の中身: FR-017・FR-018 は Overview にメトリクスの抜粋（測定区分と未計測の注記つき）を出すとするが、その値を
`overview.json` に写して持つのか、`metrics.json` の指標を指すのかが、どの文書にもない。M1-2 のスキーマと M1-4 の生成が
抜粋の形を決められず、PS-050 の「作らない: ER 図」の理由（セクションの JSON どうしは互いを参照しない）にも裏付けがなかった。

M1 の中の文書どうしの食い違いで、マスターの判断は要らない。決める中身は ADR 0005 の決定の細部なので、
`.ai/open-questions.md`・`.ai/gaps.md`・ADR には足さず、`[assumed]` で書く。

決めたこと `[assumed]`:

- `metrics.json` の各指標は `id` を持つ（ファイルの中で一意・形は `^[a-z][a-z0-9-]*$`）
- `overview.json` は抜粋する指標の ID だけを `metric_highlights` に持つ（1 件以上・同じ ID は 2 度書かない）。
  値・測定区分・注記は持たない
- `tools.build` は ID で `metrics.json` から引き、Metrics のページと同じ値・測定区分・注記で出す
- セクションをまたぐ参照はこの 1 つだけ（`overview.json` から `metrics.json` への一方向）
- 公開前検証のスキーマの検査は、`metrics.json` の `id` の重なり・`metric_highlights` の重なり・`metrics.json` にない ID で
  失敗（終了の値 1・項目は `スキーマ`）にする
- 理由: 値を 1 か所に置けば、抜粋と Metrics のページがずれない。C7 も `metrics.json` だけを見れば足り、OQ-003 の
  答えで変わるのも `metrics.json` だけになる

## 範囲

- 直す:
  1. `.ai/db.md` 2.・3.1
  2. `.ai/api.md` 3.1・3.5・4.
  3. `.ai/architecture.md` 2.1・3.
  4. `.ai/requirements.md` FR-018
  5. `.ai/security.md` 6. の S-11
  6. `.ai/diagrams/sequence-m1-build-view.md`
  7. `.ai/roadmap.md` 2. の M1-2・M1-3・M1-4
  8. `.ai/tickets/PS-050-m1-scope-diagrams.md` の「作らない: ER 図」の理由
- 変える: `.ai/roadmap.md` 4. の表（PS-061 の行）・`.ai/INDEX.md` の「チケット」の表（PS-061 の行。ほかの行は変えない）
- 読んで合うことを確かめ、変えない: `.ai/async.md` 3.1・`.ai/adr/0005-*`・`.ai/gaps.md` の G-003・
  `.ai/open-questions.md` の OQ-003
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/gaps.md`・`.ai/open-questions.md`・`.ai/reviews/`・
  R-036〜R-038 の箇所・`scripts/`・`tests/`（検査を実装するのは M1-2〜M1-4）

## 依存

- 前に要るもの: なし（`.ai/roadmap.md` 4. の表のこのチケットの行）

## 受け入れ確認

- [x] `.ai/db.md` 2. に、参照が `metric_highlights` から `metrics.json` の `id` への 1 つだけであること、値・測定区分・注記を
  写さないこと、その理由が書かれている
- [x] `.ai/db.md` 3.1「作る」に `id` と `metric_highlights` の形、「消す」に同じコミットで ID も消すことが書かれている
- [x] `.ai/api.md` 3.5「データ → 生成」の断る条件に、ない ID と ID の重なりがある。3.1 に参照の決めごと、4. の FR-017・FR-018 の
  行に ID で引くことが書かれている
- [x] `.ai/architecture.md` 2.1 の「公開用データ」「公開前検証」の行と、3.「スキーマの検査」の行に、ID の参照とその点検が
  書かれている
- [x] `.ai/requirements.md` FR-018 に、Metrics の同じ指標と同じにすることが書かれている
- [x] `.ai/security.md` S-11 に、ない ID と ID の重なりで失敗することが書かれている
- [x] `.ai/diagrams/sequence-m1-build-view.md` の `- FR:` に FR-018 がある。図に参照の点検（検証の自分への矢印）と ID で引く
  生成の矢印があり、Mermaid のブロックが 1 つである
- [x] `.ai/roadmap.md` 2. の M1-2 に型、M1-3 に失敗のテスト、M1-4 に ID で引く抜粋が書かれている
- [x] PS-050 の「作らない: ER 図」の理由に、この 1 つの参照と、図にしない理由が書かれている
- [x] `.ai/roadmap.md` 4. の表に PS-061 の行がある
- [x] `.ai/INDEX.md` の「チケット」の表に PS-061 の行があり、ほかの行は変わっていない
- [x] `.ai/open-questions.md` と `.ai/gaps.md` に、この変更で足した行がない
- [x] 「変えない」に挙げたファイルが変わっていない
- [x] 変えたファイルに、ホームを指す絶対パスが 0 件である
- [x] `sh scripts/check.sh` が通る
