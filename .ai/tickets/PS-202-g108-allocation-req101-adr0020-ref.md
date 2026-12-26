# PS-202 G-108 allocation の REQ-101 の ADR 0001 の参照を ADR 0020 にする
状態: done
M: M2
種類: 設計の文書
担当: 秘書
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-108 の残り。`.ai/allocation.md`（秘書が書く）の REQ-101 の仕様が、置き換え済みの ADR 0001 を
今の決定として指している（`FR-009・ADR 0001`）。今の決定の ADR 0020 にそろえる。
REQ の意味は変えず、新しい FR・TC は作らない（仕様の見直しを待つ要件）。

## 範囲

- 変える: `.ai/allocation.md` の REQ-101 の仕様・`.ai/gaps.md` G-108 の理由
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`・`.github/`

## 受け入れ確認

- [x] `.ai/allocation.md` の REQ-101 の行に、置き換え済みの ADR 0001 の参照が残っていない
- [x] REQ-101 の仕様の拒否の一覧の決定の参照が ADR 0020 になっている（ほかの参照 FR-009・G-013・ADR 0014・FR-016 は変えない）
- [x] G-108 の理由が今の状態に書き直してある
- [x] `sh scripts/check.sh` が通る
