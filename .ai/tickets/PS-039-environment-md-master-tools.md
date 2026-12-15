# PS-039 R-025 environment.md がなく受け持つチケットもない
状態: open
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0006-phase-evaluation-2026-12-15.md` R-025（評価の ID E-022）の対応。設計（詳細）の達成の条件の
`.ai/environment.md`（スタックの計画・IaC の設計・最後の節「## マスターが用意するもの」の 5 列の表）を書き、秘書が表を
読んでマスターに用意を頼めるようにする。ファイルを作る中身は PS-038 が受け持つ。このチケットは、PS-038 の範囲にない
表の中身の行・ADR 0004 の参照・roadmap 4. の PS-039 の行を足す。

## 範囲

- PS-038 と同じ 1 回の変更で済ませ、PS-038 と一緒に done にする。ファイル・5 列の表の見出し・`scripts/check.sh` の点検と
  `tests/` のテスト・`.ai/INDEX.md` の environment.md の行・`.ai/roadmap.md` 4. の PS-038 の行は PS-038 の範囲と受け入れ確認に
  あり、このチケットでは重ねない。このチケットは次を足す
- 変える: `.ai/environment.md` の最後の節 `## マスターが用意するもの` の表に次の 2 行を書く
  - `python3`: 主版 `3.12`（ADR 0005）、場所はジョブと CI、確かめ方は `python3 --version`、待つチケットは M1-2 の最初の
    実装のチケット（`.ai/gaps.md` G-025）
  - `git`: 主版は `[assumed]` と理由（`scripts/check.sh` が `git ls-files`・`git rev-parse` を使う）、場所はジョブと CI、
    確かめ方は `git --version`
- 変える: `.ai/environment.md` のスタックの節から ADR 0004 を指す（ADR 0005 は PS-038 が指す）。IaC の設計の節に
  「適用しない」と書く
- 変える: `.ai/roadmap.md` 4. の表に PS-039 の行を足す
- 変える: `.ai/INDEX.md` の PS-039 の行の状態を今の状態にする
- 変えない: `.ai/mvp.md`・`.ai/brief.md`・`.ai/status.md`・自動の実行の定義。デプロイ・外部のサービスやアカウントの利用・
  費用のかかる操作はしない

## 依存

- PS-038 と同じ変更で取る（PS-038 は、このチケットと一緒にだけ done にする。PS-038 の依存にもこのことがある）

## 受け入れ確認

- [ ] PS-038 の受け入れ確認がすべて満たされ、PS-038 とこのチケットが同じ変更で `状態: done` になる
- [ ] `.ai/environment.md` の最後の節 `## マスターが用意するもの` の表に、`python3`（主版 `3.12`・確かめ方
  `python3 --version`・待つチケットに G-025）と `git`（主版に `[assumed]` と理由・確かめ方 `git --version`）の行がある
- [ ] `.ai/environment.md` のスタックの節に ADR 0004 の参照があり、IaC の設計の節に「適用しない」がある
- [ ] `.ai/roadmap.md` 4. の表に PS-039 の行がある
- [ ] 足した文に、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [ ] `sh scripts/check.sh` が通る
