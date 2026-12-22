# PS-101 R-046 背景の画像と content/ の守りのあとで、比べと公開の境界を確かめ直す
状態: open
M: M1
種類: 指摘の対応
担当: ジョブ

## 目的

`.ai/reviews/0013-phase-evaluation-2026-12-17.md` の R-046（E-032）への対応。PS-081・PS-082 は、背景の画像（PS-093）も
`content/` の守り（PS-095・PS-096）もない画面を相手に done になった。それらが済んだあとの画面で、
`.ai/design/compare.md` の比べと公開の境界を確かめ直す。

## 範囲

- 確かめる: `.ai/design/compare.md` の全行と「全ページに共通の違い」を、背景の画像と `content/` の守りが入った画面で読み直す。
  食い違う行・古くなった項は直す
- 確かめる: 公開の境界（TC-042・TC-043）を、PS-095・PS-096 の点検が入った `scripts/check.sh` で動かし直す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・done のチケット

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done

## 受け入れ確認

- [ ] `.ai/design/compare.md` の全行が、背景の画像のある画面を読んで確かめた内容になっている
- [ ] 「全ページに共通の違い」に、背景の画像がないことを理由にした項がない
- [ ] TC-042・TC-043 が、PS-095・PS-096 の点検が入った `sh scripts/check.sh` の中で通る
- [ ] `.ai/roadmap.md` 4. の表の PS-081・PS-082 の行と、チケットの状態に食い違いがない
- [ ] `sh scripts/check.sh` が通る
