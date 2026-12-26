# PS-199 G-105 roadmap の M2 の行に FR-058 を足す
状態: open
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-105 の残り。`.ai/roadmap.md` の `- M2:` の行が `FR-042〜FR-057` で止まり、PS-196 が M2 で実装した
FR-058 がどの M の行にも出ない。行を `FR-042〜FR-058` にし、範囲を変えない帳簿の直しにする。

## 範囲

- 変える: `.ai/roadmap.md` の M2 の行と、M2 の FR の範囲を書いたほかの箇所（書き方を 1 通りにそろえる）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令

## 受け入れ確認

- [ ] M2 の行に FR-058 があり、ほかの M の行には出ない
- [ ] `.ai/roadmap.md` の中で M2 の FR の範囲の書き方が 1 通りにそろう
- [ ] `sh scripts/check.sh` が通る
