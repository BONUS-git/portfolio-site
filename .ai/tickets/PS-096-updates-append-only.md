# PS-096 R-042 `content/updates.json` が追記だけであることの点検
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0012-m1-security-review.md` の R-042（中）への対応。更新の記録は追記だけで書き換えない（FR-029・FR-030・
`.ai/db.md` 3.2）が、これを確かめる実装もテストもない。取り込みの依頼で過去の記録が書き換わると止める。

## 範囲

- `scripts/check.sh` に点検 S-23 を足す: `CHECK_PR_BASE` があるとき、分かれ目の `content/updates.json` の記録の列が、今の記録の列の
  先頭に（順も中身も）残っていることを確かめる。分かれ目にファイルがなければ通る。失敗のときは `S-23: content/updates.json: 追記だけ`
  だけを出し、記録の中身は出さない
- テストは TC-060 で、`.ai/tests/test-plan.md` に行を足し、`scripts/check.sh` から動かす（一時のレポジトリで、追記は通り、書き換え・
  並べ替え・削除は失敗する）
- `.ai/security.md` 6. の表に S-23 の行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・done のチケット

## 依存

`.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。
5. のとおり、M1 の残りの実装より先に取る。

## G-032 との関係

載せてはいけない値が `content/updates.json` に入ったときに追記だけの決まりの例外にするかは、M2 で決める（`.ai/gaps.md` G-032、
`.ai/db.md` 3.2）。M1 では例外を置かず、S-23 は書き換え・削除をすべて止める `[assumed]`（M1 の `content/` は架空の値だけで、
消す理由がない）。M2 で例外を認めるときは、同じ変更で S-23 とこのチケットの範囲も直す（G-032 の行に書く）。

## 受け入れ確認

- [x] 追記だけの差分で S-23 が通り、記録の書き換え・並べ替え・削除で失敗する
- [x] `CHECK_PR_BASE` がないときは S-23 を動かさない
- [x] 失敗の出力に記録の中身が出ない
- [x] TC-060 が `.ai/tests/test-plan.md` にあり、テストの名前に TC-060 を含む
- [x] 部品の TC-062（ない・ディレクトリ・読めないパスを S-23 の 1 行で断る）が `.ai/tests/test-plan.md` にあり、テストの名前に TC-062 を含む
- [x] `.ai/security.md` 6. に S-23 の行がある
- [x] `sh scripts/check.sh` が通る
