# PS-171 G-083 REQ-127 の点検の場所を S-24 にそろえる
状態: done
M: M2
種類: 設計の文書
担当: 秘書
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-083。要件の漏れ REQ-127。`.ai/allocation.md` の REQ-127 の受け入れ条件は、モックに外への読み込みがないことを `tests/check_design.py` で確かめると書く。実際の点検は S-24 の `scripts/checks/mock-safety.sh`（PS-135・G-018・TC-074）にある。

ジョブが書く文書（`.ai/architecture.md`・`.ai/api.md`・`.ai/async.md`・`.ai/tests/test-plan.md`・`.ai/INDEX.md`）は、すでにモックの外への読み込みの点検を S-24 の `scripts/checks/mock-safety.sh`（TC-074）で指していて、REQ-127 の点検として `tests/check_design.py` を指す箇所はない（確かめ済みの事実）。G-083 に残っているのは、秘書が書く `.ai/allocation.md` の直しだけで、その直しを秘書が行う。中身は変えず、確かめる場所だけをそろえる `[assumed]`。REQ-127 は答えを待つ要件なので、新しい FR・TC は作らない。

## 範囲

- 変える: `.ai/allocation.md` の REQ-127 の受け入れ条件（秘書が書く）・`.ai/gaps.md` G-083 の理由
- 変えない: `.ai/mvp.md`・モック・`tests/check_design.py`・`scripts/`・`.ai/status.md`・`standards/`

## 受け入れ確認

- [x] `.ai/allocation.md` の REQ-127 の受け入れ条件が、外への読み込みの点検として `scripts/checks/mock-safety.sh`（S-24・TC-074）を指す
- [x] `.ai/gaps.md` G-083 の理由に `残りはない` がある
