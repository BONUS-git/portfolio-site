# PS-161 G-074 ポートフォリオの構成と Metrics の要件を FR と TC にする
状態: open
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` のこの行が挙げる REQ-004・REQ-015・REQ-047・REQ-048・REQ-049・REQ-050・REQ-051・REQ-052 を、
`.ai/allocation.md` のその行の仕様と受け入れ条件のとおりに FR・NFR と TC で受ける。その TC を受け持つ実装のチケットも M2 に切る。

## 範囲

- 変える: `.ai/requirements.md`（REQ の番号だけの列がなければ足す。すでにある FR・NFR が REQ を満たしていればその行に番号を足す）、
  `.ai/tests/test-plan.md`（新しい TC は TC-071 から順に付ける）、`.ai/roadmap.md` 1. の M2 の行と 4. の表、子のチケットと地図、`.ai/gaps.md` のこの行
- 手がかり: REQ-004 → NFR-003・NFR-004。REQ-015 → FR-036 とページどうしの導線。REQ-047〜052 → FR-022・FR-023・C7。
  REQ-047 の仕様には、今のサンプル `autonomous-execution-rate` の定義の直しも入っている。
  REQ-048 の人の承認の扱いは、OQ-005 の決定（すべての更新に承認）から `[assumed]` で決める
- BONUS 側で値を集める・生成する処理はこのレポジトリの外にある（FR-034・FR-040）。ここでは型・検査・表示・注記の決まりだけを FR にする
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] REQ ごとに、その番号を持つ FR か NFR があり、`.ai/allocation.md` と食い違わない
- [ ] REQ ごとに、FR の列にその番号を持つ TC がある
- [ ] マスターが確かめる部分は、FR の行で「ジョブが作るもの」と分けて書いてある
- [ ] 新しい TC はどれも、同じ変更で切ったチケットが受け持ち、そのチケットの行と TC の番号が `.ai/roadmap.md` 4. の表にある
- [ ] 新しい FR は `.ai/roadmap.md` の M2 の行に 1 回だけ出る
- [ ] `.ai/gaps.md` のこの行の理由の頭に `残りはない（PS-161）` がある
- [ ] 足したファイルの行が `.ai/INDEX.md` にある
- [ ] `sh scripts/check.sh` が通る
