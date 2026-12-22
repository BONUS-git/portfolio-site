# PS-105 R-050 test-plan の「答えを待つ」表が TC と FR の数えを崩さないようにする
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0013-phase-evaluation-2026-12-17.md` の R-050（E-036）への対応。`.ai/tests/test-plan.md` の
「マスターの答えで変わる TC」の表は、1 列目に TC-024・TC-028・TC-019・TC-041 を再び書き、`| TC-001 | FR-001 |` と
同じ形の行になる。固定コードが本表の TC の FR を上書きして読み、『FR の TC 34/38』になっている。

## 範囲

- 変える: `.ai/tests/test-plan.md` のその表の列を `G / OQ / TC / 暫定 / 変わる箇所` に並べ替える（1 列目を G-NNN にし、TC は後ろの列）。
  中身の事実は変えない
- 変えない: 本表の TC の行・`.ai/mvp.md`・`.ai/status.md`・コード

## 依存

なし。

## 受け入れ確認

- [x] `.ai/tests/test-plan.md` で `| TC-` で始まる行が、本表だけにある
- [x] 並べ替えた表の各行が、元の G・OQ・TC・暫定・変わる箇所をすべて持つ
- [x] 本表の TC-024 は FR-020、TC-028 は FR-024、TC-041 は FR-036 のままである
- [x] `sh scripts/check.sh` が通る
