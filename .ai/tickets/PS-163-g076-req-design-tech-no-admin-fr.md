# PS-163 G-076 デザインの表現と管理機能を持たない要件を FR と TC にする
状態: open
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` のこの行が挙げる REQ-141・REQ-145・REQ-146・REQ-147・REQ-148・REQ-153・REQ-171・REQ-172 を、
`.ai/allocation.md` のその行の仕様と受け入れ条件のとおりに FR・NFR と TC で受ける。その TC を受け持つ実装のチケットも M2 に切る。

## 範囲

- 変える: `.ai/requirements.md`（REQ の番号だけの列がなければ足す。すでにある FR・NFR が REQ を満たしていればその行に番号を足す）、
  `.ai/tests/test-plan.md`（新しい TC は、前のチケットが使った番号の続きから付ける）、`.ai/roadmap.md` 1. の M2 の行と 4. の表、子のチケットと地図、`.ai/gaps.md` のこの行
- 手がかり: REQ-141・REQ-147・REQ-148 は `scripts/checks/` の点検（CSS の影・角丸・色の値・`animation`）を TC にする。
  REQ-153 → ADR 0013・NFR-013。REQ-171 → NFR-003・NFR-013。REQ-172 → C5・FR-014・FR-021
- 見た目の判定（デザインレビュー）はマスターがする。FR の行で「ジョブが作るもの」と分けて書く
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] REQ ごとに、その番号を持つ FR か NFR があり、`.ai/allocation.md` と食い違わない
- [ ] REQ ごとに、FR の列にその番号を持つ TC がある
- [ ] マスターが確かめる部分は、FR の行で「ジョブが作るもの」と分けて書いてある
- [ ] 新しい TC はどれも、同じ変更で切ったチケットが受け持ち、そのチケットの行と TC の番号が `.ai/roadmap.md` 4. の表にある
- [ ] 新しい FR は `.ai/roadmap.md` の M2 の行に 1 回だけ出る
- [ ] `.ai/gaps.md` のこの行の理由の頭に `残りはない（PS-163）` がある
- [ ] 足したファイルの行が `.ai/INDEX.md` にある
- [ ] `sh scripts/check.sh` が通る
