# PS-183 R-072 README が背景の画像とスクショを未配置と書く
状態: done
M: M3
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

R-072（C-010、`.ai/reviews/0021-code-review-2026-12-25.md`）に対応する。README.md の古い記述を、置かれている今に合わせる。
直すのは README.md だけ。

## 範囲

- 変える: README.md の「今の段階」の「まだないもの」から、背景の画像とスクリーンショットの項を消す。
  「構成」の表の `assets/` の中身を「CSS と背景の画像」にする
- 変えない: README.md のほかの行、コード、`scripts/check.sh`、テスト、`.ai/mvp.md`、`.ai/status.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] 「まだないもの」に `assets/background.jpg` とスクリーンショットの項がない
- [x] 「構成」の表の `assets/` の行の中身が「CSS と背景の画像」である
- [x] 範囲の外のファイルが変わっていない
- [x] `sh scripts/check.sh` が通る
