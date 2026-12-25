# PS-165 G-078 BONUS の更新と送りの要件の番号を FR に足す
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` のこの行が挙げる要件のうち、REQ-087・REQ-096・REQ-156・REQ-166・REQ-190 の 5 件を、
FR-034・FR-040 が受けていることを REQ の番号で数えられるようにする。
REQ-079〜REQ-085 は、このレポジトリの中の変更を求めるので FR-034 に付けず、`.ai/gaps.md` G-101 が受ける FR・TC を決める。

## 範囲

- 変える: `.ai/requirements.md`（REQ の番号だけの列がなければ足す。すでにある受ける FR・NFR の行に番号を足す）、`.ai/tests/test-plan.md`（TC の FR の列に REQ の番号）、`.ai/gaps.md` のこの行と G-101
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`standards/`。FR の中身は変えない（番号の対応だけ）

## 受け入れ確認

- [x] REQ-079〜085 は、このレポジトリの中の変更（スキーマの `kind`・表示・更新履歴・テスト）を求めるので FR-034（BONUS 側）に付けない。受ける FR・TC を決めるのは G-101
- [x] REQ-087・096・156・166・190 は、`.ai/requirements.md` の「3.1」の表と FR-034・FR-040 の `要件:` が同じ組で、`.ai/allocation.md` と食い違わない
- [x] REQ-087・096・156・166・190 は、FR の列にその番号を持つ TC がある
- [x] `.ai/gaps.md` G-078 の理由が今の状態に書き直され、根拠の列に PS-165 がある（`残りはない` は書かない。行は秘書が閉じる。AUT-87）
- [x] `sh scripts/check.sh` が通る
