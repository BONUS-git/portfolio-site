# PS-218 G-036 BONUS の送りの冪等性とやり直しを docs/bonus-update.md に決めて書く
状態: done
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

BONUS 側の収集・生成・送り（検証の 1 を含む）の冪等性とやり直しを、G-036 の暫定と G-031 の決定（PS-139）に合わせて決め、`docs/bonus-update.md` に書く。
BONUS 側の処理そのものはこのレポジトリの外で、秘書の分。このチケットには含めない。

## 範囲

- `docs/bonus-update.md` に、同じ作業の区切りを送り直すときの扱い（同じ作業の枝の上に新しいコミットを足す・履歴は書き換えない・`content/updates.json` に同じ更新の記録を 2 件足さない）と、検証の 1 で止まったときの扱い（送らずに作り直す）を書く
- 決めたことが `.ai/async.md`・`.ai/api.md`・`.ai/db.md`・ADR 0009・ADR 0014 と食い違うなら、同じ変更でそろえる
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] `docs/bonus-update.md` に、送り直しの扱いと検証の 1 で止まったときの扱いが書いてある
- [x] `.ai/db.md` 3.2 の追記だけの決まりと矛盾しない
- [x] 関係する文書と食い違わない
- [x] `sh scripts/check.sh` が通る
