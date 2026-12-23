# PS-135 G-018 モックの点検を scripts/checks/ に足す
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-018。`.ai/design/mock/` の点検（`<script`・`on*=`・`javascript:`・外への URL を読む src/href/`@import`/`url()` がなく、
CSS の `url(` が相対のパス）を `scripts/checks/` に 1 ファイルで足し、`scripts/check.sh` からそこのファイルをすべて動かす行を
最初の 1 回だけ足す（CLAUDE.md の「確かめを足す」。足すだけなので承認は待たない）。モックは変えない。

## 範囲

- 変える: `scripts/checks/` に点検のファイルを 1 つ足す
- 変える: `scripts/check.sh` に `scripts/checks/` のファイルをすべて動かす行を足す（既にあれば足さない。既存の命令は変えない）
- 変える: テスト（通る形と、各禁止の失敗する形）と `.ai/tests/test-plan.md` の TC の行（番号を `.ai/roadmap.md` 4. の行に書く）
- 変える: `.ai/gaps.md` G-018 の理由の受け持ちを PS-135 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行（TC の番号つき）を足す
- 変えない: `.ai/design/mock/`・`.ai/mvp.md`・`.ai/status.md`・`.github/workflows/check.yml`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] `scripts/checks/` に点検が 1 ファイルあり、今のモックで通る
- [ ] 上の各禁止の形ごとに、一時のディレクトリで失敗するテストがあり、通る形のテストもある
- [ ] `.ai/gaps.md` G-018 の理由の頭に `残りはない（PS-135）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行があり、TC の番号が書かれている
- [ ] `sh scripts/check.sh` が通る
