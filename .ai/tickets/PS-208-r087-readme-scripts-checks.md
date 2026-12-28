# PS-208 R-087 README の構成と今動くものに scripts/checks/ がない
状態: open
M: M3
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

`scripts/check.sh` は `scripts/checks/` の点検をすべて動かすが、README の構成の表と「今動くもの」にはそれが載っていない（`.ai/reviews/0024-code-review-2026-12-28.md` R-087）。README を実際の状態に合わせる。直すのは文書だけ。

## 範囲

- `README.md` の構成の表に `scripts/checks/` の行を足す（1 つ 1 ファイルの点検。check.sh が名前の順にすべて動かす）
- `README.md` の「今動くもの」の check.sh の項に、css-rules・spacing-scale・infra-safety・no-control-or-search（S-26）の点検を足す
- 上のほかは変えない（コード・`scripts/`・テスト・`.ai/mvp.md`・`.ai/status.md`）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [ ] README の構成の表に `scripts/checks/` の行があり、check.sh がそこのファイルをすべて動かすと書いてある
- [ ] README の check.sh の項に、上の 4 つの点検が載っている
- [ ] 範囲の外のファイルは変わっていない
- [ ] `sh scripts/check.sh` が通る
