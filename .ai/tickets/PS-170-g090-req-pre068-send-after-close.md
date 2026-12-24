# PS-170 G-090 次の送りを両方の依頼が閉じたあとにそろえる
状態: done
M: M2
種類: 設計の文書
担当: 秘書
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-090。要件の漏れ REQ-090・REQ-094・REQ-208（PRE-079 を指す REQ-002・REQ-007・REQ-077・REQ-119）。`.ai/allocation.md` の PRE-079 は、PS-139 の決定にそろっている。G-031 の決定（PS-139）は、置き場と公開レポジトリの両方の依頼が閉じ、置き場の主の枝を合わせ直すまで、次の枝を切らない。

ジョブが書く文書（`.ai/api.md` 3.3・`docs/bonus-update.md`・`.ai/requirements.md`・`.ai/tests/test-plan.md`・`.ai/roadmap.md`）は、すでに PS-139 と同じで、前の取り込みが済む前に送る記述はない（確かめ済みの事実）。G-090 に残っているのは、秘書が書く `.ai/allocation.md` の PRE-079 を PS-139 の決定にそろえることだけで、その直しは秘書が済ませた。中身は PS-139 のままにし、REQ の受け入れ条件は変えない `[assumed]`。これらの REQ は仕様の見直しを待つ要件なので、新しい FR・TC は作らない。

## 範囲

- 変える: `.ai/allocation.md` の PRE-079（秘書が書く）・`.ai/gaps.md` G-090 の理由
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`

## 受け入れ確認

- [x] `.ai/allocation.md` の PRE-079 が、両方の依頼が閉じて置き場の主の枝を合わせ直したあとに次の枝を切る形になっている
- [x] `.ai/gaps.md` G-090 の理由に `残りはない` がある
