# PS-010 K-002 ブリーフの見出しを F か「入れない」に対応させる
状態: done
M: M1
種類: 設計の文書 `[assumed]`

## 目的

仕分け 1（`.ai/triage.md`・2026-12-11）の「今決める」の K-002 を決める。ブリーフ `.ai/brief.md` の見出し 39 件に対応がなく、
M1 の F（F-01〜F-13）と入れない機能の根拠が辿れない。ブリーフの読み落としは出戻りが大きいので、ブリーフの対応
brief-map.md を作り、各見出しを `.ai/mvp.md` の F か「入れない」と理由に対応させる
（秘書の段階の評価 `.ai/reviews/0002-phase-evaluation-2026-12-12.md` の R-013）。

## 範囲

- 作る: `.ai/` 直下の brief-map.md。ブリーフの見出しを 1 件 1 行で載せ、対応する `.ai/mvp.md` の F（F-01〜F-13）か、
  「入れない」とその理由（`.ai/mvp.md`「入れない機能」の項目）を書く
- 変える: 地図 `.ai/INDEX.md`（「構想と MVP」の節に brief-map.md の行を足し、「まだないもの」から外す）
- 変えない: `.ai/mvp.md`（参照するだけ）・`.ai/brief.md`

## 依存

- PS-006（K-001 地図 `.ai/INDEX.md`）

## 受け入れ確認

- [x] `.ai/` 直下に brief-map.md があり、`.ai/brief.md` の見出し 39 件のすべてが、`.ai/mvp.md` の F か「入れない」と理由のどちらかに対応している
- [x] brief-map.md が名指す F が、どれも `.ai/mvp.md` にある
- [x] この変更で `.ai/mvp.md` と `.ai/brief.md` が変わっていない
- [x] 作った文書を地図 `.ai/INDEX.md` に載せ、「まだないもの」から外している
- [x] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
