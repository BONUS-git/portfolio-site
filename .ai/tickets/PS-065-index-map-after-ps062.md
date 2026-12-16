# PS-065 地図 .ai/INDEX.md に PS-062 のあとに足された文書を載せ、切れたリンクを直す
状態: done
M: M1
種類: 地図と図

## 目的

受け入れ条件 7（`.ai/INDEX.md` に `.ai/` のすべての文書と図が載り、リンクが切れていない）のため。PS-063・PS-064 の
あとで地図の点検を動かしていないので、0 件だと確かめられていない。

develop（f938e9f）で調べた結果:

- 漏れ: `.ai/` 配下のファイルは、まだないこのチケットのほかは、どれも地図にバッククォートで出ていた。
  PS-062 のあとに足された `.ai/tickets/PS-063-g049-receive-diagram-requirements-source.md`・
  `.ai/tickets/PS-064-roadmap-replaced-note.md`・`.ai/reviews/0011-phase-evaluation-2026-12-16.md` は載せ済み。
  漏れは 1 件（このチケット）
- 切れ: 地図に Markdown のリンクはない。バッククォートの語のうちレポジトリにないものは `--version`・`[assumed]`・`open`・
  `done`・`状態:` だけで、どれもパスではない。直す切れは 0 件
- 段階の評価の記録: この変更は評価の記録を足さないので、評価ごとの行は足さない。この決まりで地図から除いたファイルはない。
  地図に状態の写しの列は作らない

## 範囲

- 作る: このチケット
- 変える: `.ai/INDEX.md`（「チケット」の表に PS-065 の行を足すだけ。ほかの行の並びと説明は変えない）
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/roadmap.md`・`.ai/status.md`・ほかのすべての `.ai/` のファイル

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] 次のパスが、どれも `.ai/INDEX.md` に 1 回以上書かれている:
  `.ai/tickets/PS-063-g049-receive-diagram-requirements-source.md`・`.ai/tickets/PS-064-roadmap-replaced-note.md`・
  `.ai/reviews/0011-phase-evaluation-2026-12-16.md`・`.ai/tickets/PS-065-index-map-after-ps062.md`
- [x] `.ai/` の下のファイルで `.ai/INDEX.md` に出てこないものが 0 件（評価の記録の決まりで除いたファイルはない）
- [x] `.ai/INDEX.md` に書かれた `.ai/` のパスとリンクの先が、どれも develop に実在する（リンクは 0 件。
  `--version`・`[assumed]`・`open`・`done`・`状態:` のようなパスでない語を除く）
- [x] `sh scripts/check.sh` が通る
