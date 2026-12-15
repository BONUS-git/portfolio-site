# PS-049 G-017 mvp.md F-11 にモックとの比べを足す
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/gaps.md` G-017 の行の残り。`.ai/mvp.md` F-11 のジョブが作るものに、確かめたモックと実装の画面の比べを足す `[assumed]`。
直しは PS-020 の `.ai/mvp.md` だけの変更で入る。このチケットでは、PS-020 の変更で入った直しを確かめる。
行を閉じる印は PS-021 が書く。

## 範囲

- 変える: このチケットの状態の行だけ（PS-020 の変更がマージされたあと、受け入れ確認の箇所が `.ai/mvp.md` にあることを
  確かめて `done` にする）
- 変えない: `.ai/mvp.md`（直しは PS-020 の範囲）・`.ai/gaps.md`（行を閉じる印は PS-021 が書く）・`.ai/roadmap.md`・
  `.ai/status.md`

## 依存

- 前に要るもの: PS-020 が done（`.ai/roadmap.md` の「4. チケットと TC」の表の PS-020 の行）

## 受け入れ確認

- [x] `.ai/mvp.md` F-11 のジョブが作るものに、各ページについて確かめたモック（`.ai/design/mock/ac-timeline/`）と実装の画面を
      PC とスマートフォンの幅で比べた `compare.md` がある
- [x] `.ai/mvp.md` F-11 に、スクリーンショットの置き場 `design/shots/` がある
- [x] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
