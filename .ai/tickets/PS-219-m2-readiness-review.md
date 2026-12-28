# PS-219 M2 の終わりに準備書を見直す
状態: done
M: M2
種類: 設計の見直し
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/deploy/readiness.md` を M2 の FR・採用の ADR（0009・0014〜0020）・`.ai/gaps.md` の `[外待ち]` の行・マスターのチケット
（PS-211〜PS-216 の G-008・G-009・G-013・G-022・G-026・G-093）に照らして見直し、確かめた M を M2 にする。
要件: REQ-154・REQ-157・REQ-208。デプロイはしない。実際の値（アカウントの ID・ドメイン・鍵の場所など）は書かない。

## 範囲

- 変える: `.ai/deploy/readiness.md`（表の各行の状態と根拠・`- 確かめた M:` の行）・`.ai/security.md` 4.（配信に使う認証情報の行）・
  `.ai/INDEX.md`・`.ai/roadmap.md`・`.ai/tests/test-plan.md`（TC-107）・`tests/test_tc107_readiness_table.py`
- 秘書が ADR で決めたものは根拠に ADR の番号を、マスターの用意が要るものは根拠に受け持つチケットの ID か G-NNN を書く
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh`・`standards/`・PS-210〜PS-218

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] `.ai/deploy/readiness.md` に `- 確かめた M: M2` の行がある
- [x] 表のすべての行の状態が、未確認・秘書が決めた・マスターの用意が要る・用意済み のどれかである
- [x] 「マスターの用意が要る」の行の根拠に、チケットの ID か G-NNN がある
- [x] `sh scripts/check.sh` が通る
