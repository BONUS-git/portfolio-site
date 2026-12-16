# PS-005 R-005 外待ちの BONUS 側の生成が M1 の完了にかかるか決める
状態: done
M: M1
種類: 指摘の対応

## 目的

BONUS 側の収集・生成と送る用の認証情報の発行（G-008・F-10 の外待ち）を、M1 の完了の条件に含めるかを決め、
M1 が外の作業で閉じられなくなるおそれをなくす（秘書の段階の評価 `.ai/reviews/0001-phase-evaluation-2026-12-11.md` の R-005・E-002）。

## 範囲

- 作る: `.ai/adr/NNNN-<短い英語>.md`（M1 の完了の条件に外待ちの項目を含めるかの決定 1 つと理由。状態は「採用」）。
  `.ai/roadmap.md` があれば、その M1 の受け入れ条件にも同じ決定を書く
- 変える: `.ai/gaps.md` G-008 の行（含めないなら、向かう M を次の M にする）
- `.ai/mvp.md` F-10 への反映は、このチケットでは変えない。`.ai/gaps.md` の行（G-014）にして、
  `.ai/tickets/PS-007-one-mvp-only-change.md` の `.ai/mvp.md` だけの変更に集める
- 地図（`.ai/INDEX.md`）があれば、足した ADR を載せる

## 依存

なし

## 受け入れ確認

- [x] `.ai/adr/` に、M1 の完了の条件に外待ち（BONUS 側の収集・生成と認証情報の発行）を含めるかを決めた ADR が 1 つあり、状態の行が「採用」の 1 行だけで、理由が書かれている（`.ai/adr/0003-external-waits-outside-m1-done.md`: 含めず M2 で確かめる）
- [x] `.ai/mvp.md` F-10 への ADR の反映が `.ai/gaps.md` G-014 の行になり、`.ai/tickets/PS-007-one-mvp-only-change.md` の範囲に入っている
- [x] `.ai/gaps.md` G-008 の向かう M が、その ADR の決定と食い違わない（含めないので次の M の M2）
- [x] `.ai/roadmap.md` があるなら、その M1 の受け入れ条件が同じ ADR の決定と食い違わない（`.ai/roadmap.md` はまだない。roadmap を書くときの扱いは ADR 0003 の影響の節）
- [x] この変更で `.ai/mvp.md` が変わっていない
- [x] 地図 `.ai/INDEX.md` の「決めたこと（ADR）」の節に ADR 0003 の行がある
- [x] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
