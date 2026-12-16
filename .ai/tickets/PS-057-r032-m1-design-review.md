# PS-057 R-032 M1 のシーケンス図を読んだ設計のレビューがない
状態: done
M: M1
種類: 指摘の対応

## 目的

中の指摘 R-032（評価の ID E-029。`.ai/reviews/0009-phase-evaluation-2026-12-15.md`「### R-032 — M1 のシーケンス図を読んだ
設計のレビューがない」。区別は中）に対応する。

指摘の中身: `.ai/reviews/` の 0001〜0008 は、どれも秘書の段階の評価か定期の点検を写した記録で、段階の手順 4（M1 の範囲の
設計の文書を、書いた変更とは別の変更で読む）として書かれたものがない。PS-050 が足したシーケンス図 2 枚
（`.ai/diagrams/sequence-m1-build-view.md`・`.ai/diagrams/sequence-m1-update-receive.md`）の FR の行・ADR の行・図の中身と、
PS-050 が決めた「状態遷移図と ER 図を作らない」は、どのレビューにも出てこない。

このチケットでは、PS-050 とは別の変更で M1 の範囲の設計の文書を読み、設計のレビューの記録を足す。見つけた指摘は
このチケットでは直さず、重大・中の指摘のチケットも切らない（次の変更で 1 件ずつ扱う）。M1 の外の指摘は `.ai/gaps.md` に
向かう M を付けた行（出どころにその R-NNN）として持ち越してよい。

レビューの記録の番号は、0009 が秘書の評価の記録で使われているので `0010` にする `[assumed]`。

## 範囲

- 作る: `.ai/reviews/0010-m1-sequence-design-review.md`
- 読む:
  - `.ai/diagrams/sequence-m1-build-view.md`・`.ai/diagrams/sequence-m1-update-receive.md`（`- FR:`・`- ADR:`・`- 確かめた M:`
    の行と、図の中身）
  - 図が参照する FR（`.ai/requirements.md`）と生きている ADR（`.ai/adr/`）
  - `.ai/architecture.md` 2.・`.ai/async.md` 3.・`.ai/api.md`・`.ai/db.md`・`.ai/roadmap.md` の M1 の行
  - PS-050 が決めた「状態遷移図と ER 図を作らない」理由（根拠の `.ai/async.md` 2.・`.ai/db.md` 2. に照らす）
- 照らす先: `.ai/requirements.md`・`.ai/roadmap.md` 1.・2.・`.ai/adr/` の各 ADR の状態の行
- 変える: `.ai/INDEX.md`（「段階の評価」の表に 0009 と 0010 の行。ほかの行は変えない）
- 変える: `.ai/roadmap.md` 4. の表（PS-057 の行。4. の前書きの決まりのとおり）
- 変えない: `.ai/diagrams/`・`.ai/architecture.md`・`.ai/async.md`・`.ai/api.md`・`.ai/db.md`・`.ai/requirements.md`・`.ai/adr/`・
  `.ai/reviews/` の 0001〜0009・`.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/triage.md`・`.ai/gaps.md`・ほかのチケット

## 依存

- 前に要るもの: なし（PS-050 は done）

## 受け入れ確認

- [x] `.ai/reviews/0010-m1-sequence-design-review.md` がある。冒頭に、段階の手順 4 の設計のレビュー（M1 の範囲）として、
  PS-050 とは別の変更で読んだことが書かれている
- [x] 0010 に、読んだ文書がパスと節の番号で挙がっている
- [x] 0010 に、2 枚のシーケンス図のそれぞれについて、次の 3 つを確かめた結果がある
  - `- FR:` の行の FR が `.ai/requirements.md` にあり、`.ai/roadmap.md` 1. の M1 の行の中にある（M2 の FR なら、図に M2 の
    印がある）
  - `- ADR:` の行の ADR の状態がすべて `採用` で、ADR 0002 がない
  - 図の参加者・入口・終了の値が `.ai/architecture.md` 2.・`.ai/async.md` 3. と食い違わない
- [x] 0010 に、作らない 2 つの図（状態遷移図・ER 図）の理由を `.ai/async.md` 2.・`.ai/db.md` 2. と照らした結果がある
- [x] 0010 の指摘は `### R-NNN — <題>` の見出しで、R-033 から続く番号である。各指摘に区別（`- 区別: 重大|中|軽微`）・場所・
  根拠・直し方の行がある（指摘が 0 件なら、0 件と書かれている）
- [x] 重大・中の指摘のチケットを、この変更で足していない
- [x] `.ai/INDEX.md` の「段階の評価」の表に 0009 と 0010 の行がある
- [x] `.ai/roadmap.md` 4. の表に PS-057 の行がある
- [x] 「変えない」に挙げたファイルが変わっていない
- [x] 変えたファイルに、ホームを指す絶対パスが 0 件である
- [x] `sh scripts/check.sh` が通る
