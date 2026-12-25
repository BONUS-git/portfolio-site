# PS-165 G-078 BONUS の更新と送りの要件の番号を FR に足す
状態: open
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` のこの行が挙げる 12 件の要件（REQ-079・REQ-080・REQ-081・REQ-082・REQ-083・REQ-084・REQ-085・REQ-087・REQ-096・REQ-156・REQ-166・REQ-190）を、
FR-034・FR-040 が受けていることを REQ の番号で数えられるようにする。

## 範囲

- 変える: `.ai/requirements.md`（REQ の番号だけの列がなければ足す。すでにある受ける FR・NFR の行に番号を足す）、`.ai/tests/test-plan.md`（TC の FR の列に REQ の番号）、`.ai/gaps.md` のこの行
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`standards/`。FR の中身は変えない（番号の対応だけ）

## 受け入れ確認

- [ ] REQ ごとに、その番号を持つ FR か NFR があり、`.ai/allocation.md` と食い違わない
- [ ] REQ ごとに、FR の列にその番号を持つ TC がある
- [ ] `.ai/gaps.md` のこの行の理由の頭に `残りはない（PS-165）` がある
- [ ] `sh scripts/check.sh` が通る
