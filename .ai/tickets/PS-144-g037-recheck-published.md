# PS-144 G-037 拒否の一覧を変えたときの照合のやり直しを決める
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: PS-143

## 目的

`.ai/gaps.md` G-037。本物の拒否の一覧（ADR 0001）を変えたとき、公開中の `content/` を新しい一覧で照合し直す手順を書く。
一覧を変えたマスターが取り込みのあとの実行（G-035）を主の枝の今のコミットで手で動かし直し、失敗したら前の配信の写しを残さず
公開を下げる。公開中のものを取り下げるかは、`.ai/allocation.md` の PRE-086・PRE-091・PRE-117（REQ-198・REQ-208）が
「安全な側に倒し、マスターの答えを待たずに進める」と決めているので、`要回答` を立てず、`決定`（OQ-027）と ADR 0018 に書く。

## 範囲

- 変える: `.ai/async.md` 2.・3.2・4.（照合のやり直しの手順）
- 変える: `.ai/adr/0018-recheck-on-deny-list-change.md`・`.ai/adr/README.md`（決定）
- 変える: `.ai/open-questions.md`（OQ-027 `決定`）
- 変える: `.ai/security.md` 5.・7.、`.ai/db.md` 3.6・4.、`.ai/api.md` 5.、`.ai/requirements.md` FR-009、`.ai/features.md`、
  `.ai/deploy/readiness.md`（戻し方）（ADR 0018 に合わせる）
- 変える: `.ai/gaps.md` G-037 の理由
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す・`.ai/INDEX.md` に ADR 0018 の行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`・コード・`scripts/check.sh`・テスト（マスターの手順で、機械で確かめるものはない）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）。表（`.ai/roadmap.md` 4.）で前に要るものが done

## 受け入れ確認

- [x] `.ai/async.md` に、一覧を変えたときの照合のやり直しの手順（手で動かし直す・失敗なら配信しない・読むだけで何度でも同じ結果）が書かれている
- [x] 取り下げの問いは、PRE-086・PRE-091・PRE-117 で方針が決まり M2 を止めないので `要回答` にせず、`.ai/open-questions.md` に OQ-027（`決定`）と ADR 0018 がある
- [x] 決定を反映した（async.md・security.md・db.md・api.md・requirements.md・features.md・deploy/readiness.md を直した）
- [x] `.ai/gaps.md` G-037 の理由の頭に `残りはない（PS-144）` がある
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
