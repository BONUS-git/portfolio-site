# PS-039 R-025 environment.md がなく受け持つチケットもない
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0006-phase-evaluation-2026-12-15.md` R-025（評価の ID E-022）の受け持ちを、PS-041 と PS-042 に移す。
このチケットと PS-038 は互いを前に要るとしていて進められないため、中身は持たない。

## 範囲

- `.ai/environment.md` の最後の節 `## マスターが用意するもの` の表の `python3` と `git` の行、スタックの節の ADR 0004 の参照、
  IaC の設計の節の「適用しない」は PS-041 が受け持つ
- `scripts/check.sh` の表の点検は PS-042 が受け持つ
- このチケットでは文書もコードも作らない

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] `.ai/tickets/PS-041-environment-plan-r025.md` があり、`.ai/environment.md` の表の行と「適用しない」を受け持つ
- [x] `.ai/tickets/PS-042-check-environment-master-tools.md` があり、`scripts/check.sh` の点検の範囲を受け持つ
