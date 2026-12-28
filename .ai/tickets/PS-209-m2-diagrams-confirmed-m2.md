# PS-209 M2 の FR にかかわる図を作り、確かめた M を M2 にする
状態: done
M: M2
種類: 地図と図
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/roadmap.md` 1. の M2 の行（FR-034・FR-040・FR-042〜FR-058）を、`.ai/diagrams/` のどれかの図の `- FR:` の行に載せ、
その図の `- 確かめた M:` を M2 にする。今の 4 図は M1 の FR だけを載せ、FR-042〜FR-058 を表す図がなかった。

## 範囲

- 今の 4 図（component-site・sequence-m1-build-view・sequence-m1-update-receive・usecase-site）が M2 の FR を表しているかを確かめ、
  表している図は `- FR:` に M2 の FR を足して `確かめた M: M2` にする。ずれた中身は同じ変更で直す
- 表す図のない M2 の FR を、5 図（送りと承認・ページの構成・Metrics の指標・Development の履歴・デザインレビュー）として 1 図 1 ファイルで足す。
  各図に `- FR:`・`- ADR:`・`- 確かめた M: M2` の行と Mermaid のブロック 1 つを置く
- 足した図の行を `.ai/INDEX.md` に足す（ほかの行は変えない）。この変更のチケットの行を INDEX と `.ai/roadmap.md` 4. に足す
- 図と食い違う `.ai/architecture.md`・`.ai/async.md` を直す
- 変えない: `.ai/mvp.md`・モック・`.ai/status.md`・`.ai/retros.md`・`.ai/deploy/readiness.md`・コード・`scripts/`・
  PS-204・PS-181・PS-180・PS-178・PS-153

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] M2 の FR（FR-034・FR-040・FR-042〜FR-058）のそれぞれが、どれかの図の `- FR:` の行に載っている
- [x] それらの図の `- 確かめた M:` が M2 になっている
- [x] 足した 5 図に `- FR:`・`- ADR:`・`- 確かめた M: M2` の行と Mermaid のブロックがちょうど 1 つある
- [x] 足した図が `.ai/INDEX.md` に載っている（足したのは図の行とこのチケットの行だけ）
- [x] 図の `- ADR:` の行が指す ADR はどれも `採用`
- [x] `.ai/architecture.md`・`.ai/async.md` が図と食い違わない
- [x] 範囲の外のファイルは変わっていない
- [x] `sh scripts/check.sh` が通る
