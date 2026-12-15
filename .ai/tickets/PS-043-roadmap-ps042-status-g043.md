# PS-043 roadmap.md 4. の PS-042 の状態をそろえる（G-043）
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/gaps.md` G-043 の対応。`.ai/roadmap.md` 4. の表で、PS-042 の行の状態の列が `open` のままになっている
（PS-042 のチケットは done）。表の状態をチケットの状態にそろえ、G-043 の行を済んだ形にする。

## 範囲

- 変える: `.ai/roadmap.md` 4. の表の PS-042 の行の状態の列（`open` → `done`）
- 変える: `.ai/gaps.md` G-043 の行の理由の列に `残りはない` と、このチケット（PS-043）で済んだことを書く
- 変えない: `.ai/roadmap.md` のほかの行と節・`.ai/gaps.md` のほかの行・`.ai/mvp.md`・`.ai/tickets/PS-042-check-environment-master-tools.md`

## 依存

なし

## 受け入れ確認

- [x] `.ai/roadmap.md` 4. の表の PS-042 の行の状態の列が `done` である
- [x] `.ai/gaps.md` G-043 の行の理由の列に `残りはない` と PS-043 がある
- [x] この変更で `.ai/roadmap.md` の PS-042 の行の状態の列のほか、`.ai/gaps.md` の G-043 のほかの行、`.ai/mvp.md` が変わっていない
- [x] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
