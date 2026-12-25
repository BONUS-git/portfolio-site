# PS-192 G-101 Development の履歴の種類と整合の FR・TC・実装のチケットを決める
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

次の要件を受ける FR と TC を決め、同じ変更で実装のチケットを切る。

- REQ-079〜085
- REQ-187 の `feature`・`intervention` の部分
- REQ-087 の C5・C6 の失敗

仕様は `.ai/allocation.md` のその行と PRE-055〜057 にある。FR-034 は BONUS 側の生成だけを受けるので、これらの REQ は付けない。
今は、スキーマの `history[].kind` が `done`・`issue` だけで（`schema/development.schema.json`）、受ける FR も TC も実装のチケットもない。

## 範囲

- 変える: `.ai/requirements.md`
  - FR-020・FR-021 を直すか、新しい FR を足す（どちらかはこのチケットで決め、`[assumed]` を付ける）
  - FR の `要件:` の行と「3.1」の表の該当する行を直す
  - REQ-187 の「受けない」の注記を外す
- 変える: `.ai/tests/test-plan.md` に TC-094 から始まる行を足す。少なくとも次を受ける
  - `feature`・`intervention` の札の表示と、要約のない `intervention` の失敗
  - `status: done` で `progress` が 100 でないときの失敗
  - `project` の名前が一致しないときの失敗
  - `resolution` のない `issue` の失敗と、`resolution` の中の C6
  - カードの「次の予定」が先頭の `next` を出すことと、`docs/bonus-update.md` の過ぎた予定の決まり
  - `section: metrics` の記録（このレポジトリで確かめられる部分だけ）
  - REQ-087 の C5・C6（TC-071 を広げるか、新しい TC にする）
  - 既にある TC（TC-005・TC-025 など）で済む部分は新しい行にせず、その TC の FR の列に REQ の番号を足す
- 同じ変更で: 実装のチケットを切る（`種類: 実装`、題に G-101 だけ）。`.ai/roadmap.md` §4 にそのチケットの行と TC の番号を足し、`.ai/INDEX.md` にその行を足す。G-101 の理由を今の状態に書き直す
- 変えない: `schema/`・`templates/`・`tools/`・`tests/`（実装のチケットが直す）、`.ai/allocation.md`・`.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] REQ-079〜085・REQ-187 が、「3.1」の表と FR の `要件:` の行で FR に付いている。FR-034 には付いていない
- [x] 各 REQ の受け入れ条件を受ける TC の行が test-plan にある（FR の列に REQ の番号）。REQ-087 の C5・C6 を受ける TC もある
- [x] その TC を受け持つ実装のチケットがあり、roadmap §4 と INDEX に行がある
- [x] G-101 の理由が今の状態に書き直してある
- [x] `sh scripts/check.sh` が通る
