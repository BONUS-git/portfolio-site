# PS-062 地図 .ai/INDEX.md に PS-058 のあとに足された文書を載せ、切れたリンクを直す
状態: done
M: M1
種類: 地図と図

## 目的

PS-058 のあとに PS-059・PS-060・PS-061 が足され、文書の節も直されたため、地図 `.ai/INDEX.md` に `.ai/` のすべての
文書と図が載り、リンクが切れていないことをもう一度そろえる。

develop（e214f49）で調べた結果:

- 漏れ: `.ai/` 配下のファイル（`.ai/design/mock/` と `.ai/design/mock/master-images/` の画像を含む）は、まだないこの
  チケットのほかは、どれも地図にバッククォートで出ていた。PS-059・PS-060・PS-061 のチケットと
  `.ai/reviews/0010-m1-sequence-design-review.md` は載せ済み。漏れは 1 件（このチケット）
- 切れ: 地図に Markdown のリンクはない。バッククォートの語のうちレポジトリにないものは `--version`・`[assumed]`・`open`・
  `done`・`状態:` だけで、どれもパスではない。直す切れは 0 件
- 段階の評価の記録: この変更は評価の記録を足さないので、評価ごとの行は足さない。この決まりで地図から除いたファイルはない。
  地図に状態の写しの列は作らない

## 範囲

- 作る: このチケット
- 変える: `.ai/INDEX.md`（「チケット」の表に PS-062 の行を足すだけ。ほかの行の並びと説明は変えない）
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/roadmap.md`・`.ai/status.md`・ほかのすべての `.ai/` のファイル

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] 次のパスが、どれも `.ai/INDEX.md` に 1 回以上書かれている:
  `.ai/tickets/PS-059-r033-review-finding.md`・`.ai/tickets/PS-060-r034-review-finding.md`・
  `.ai/tickets/PS-061-r035-review-finding.md`・`.ai/reviews/0010-m1-sequence-design-review.md`・
  `.ai/tickets/PS-062-index-map-after-ps058.md`
- [x] `.ai/INDEX.md` に書かれた `.ai/` のパスとリンクの先が、どれも develop に実在する（リンクは 0 件。
  `--version`・`[assumed]`・`open`・`done`・`状態:` のようなパスでない語を除く）
- [x] `.ai/` の下のファイルで `.ai/INDEX.md` に出てこないものが 0 件（評価の記録の決まりで除いたファイルはない）
- [x] `sh scripts/check.sh` が通る
