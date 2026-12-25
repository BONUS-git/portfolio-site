# PS-166 G-079 本物の中身・構成・ずっと守る約束の要件の番号を足す
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` のこの行が挙げる 14 件の要件（REQ-038・REQ-053・REQ-064・REQ-116・REQ-118・REQ-121・REQ-123・REQ-151・REQ-154・REQ-157・REQ-187・REQ-189・REQ-197・REQ-213）を、
既にある FR・NFR か gaps の行が受けていることを REQ の番号で数えられるようにする。

## 範囲

- 変える: `.ai/requirements.md`（REQ の番号だけの列がなければ足す。すでにある受ける FR・NFR の行に番号を足す）、`.ai/tests/test-plan.md`（TC の FR の列に REQ の番号）、`.ai/gaps.md` のこの行
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`standards/`。FR の中身は変えない（番号の対応だけ）

## 受け入れ確認

- [x] REQ ごとに、その番号を持つ FR か NFR があり、`.ai/allocation.md` と食い違わない
- [x] REQ ごとに、FR の列にその番号を持つ TC がある
- [x] `.ai/gaps.md` のこの行の理由が今の状態（PS-166 で済んだこと）に書き直され、根拠の列に PS-166 がある（`残りはない` は書かない。行は秘書が閉じる。AUT-87）
- [x] `sh scripts/check.sh` が通る
