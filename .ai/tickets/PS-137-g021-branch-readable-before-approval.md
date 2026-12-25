# PS-137 G-021 承認の前の枝が読めてよいかの答えの反映
状態: done
M: M2
種類: マスターの答えの反映
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-021。承認の前の更新が読めてよいかは OQ-026 でマスターに聞き、答え（2026-12-24）は「読めてはいけない。非公開の置き場で受けて
確かめ、承認したものだけを公開レポジトリへ移す」だった。新しい OQ は立てず、答えを反映し、ADR 0007 を新しい ADR 0014 で置き換える。

## 範囲

- 変える: `.ai/open-questions.md` OQ-026（決定へ）・OQ-005 と ADR 0007 を指す OQ の参照
- 変える: `.ai/adr/` に ADR 0014 を足し、ADR 0007 の状態を `置き換え（→ 0014）` にする
- 変える: 答えで変わる今の文書（`.ai/requirements.md`・`.ai/architecture.md`・`.ai/security.md`・`.ai/db.md`・`.ai/api.md`・`.ai/async.md`・
  `.ai/environment.md`・`.ai/features.md`・`.ai/deploy/readiness.md`・`.ai/roadmap.md`・`.ai/tests/test-plan.md`・`.ai/diagrams/`・`.ai/gaps.md`・`.ai/INDEX.md`）
- 変える: `.ai/gaps.md` G-021 の理由の受け持ち（残る `docs/bonus-update.md` の書き直しは PS-169）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`・`.ai/allocation.md`（秘書の文書。G-082）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）
- マスターの答え（OQ-026。2026-12-24）

## 受け入れ確認

- [x] 新しい OQ は立てず、OQ-026 の答えを決定として反映した（一覧の表の状態も `決定`）
- [x] 答えで変わる文書・図を同じ変更で今の状態に書き直した。ADR 0007 を置き換える ADR 0014 を足し、ADR 0007 の状態は `置き換え（→ 0014）` の 1 行
- [x] `.ai/gaps.md` G-021 の理由が、決定と残りの受け持ち（PS-169）を書いている
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
