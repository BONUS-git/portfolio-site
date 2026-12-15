# PS-042 environment.md のマスターが用意するものの表を check.sh で確かめる
状態: open
M: M1
種類: 基盤構築

## 目的

`.ai/environment.md` の最後の節 `## マスターが用意するもの` の表は、秘書が読んでマスターに道具の用意を頼む入力（DLG-20）。
表の形が崩れると秘書が読めないので、形を `scripts/check.sh` の固定の点検で確かめる。親は PS-041。

## 範囲

- 変える: `scripts/check.sh` に、`.ai/environment.md` があるとき次の 3 点を確かめる点検を足す
  1. 最後の `## ` の見出しが `## マスターが用意するもの` である
  2. その節の表の見出しの行が `` | 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット | `` と一致する
  3. データの行が 1 行以上あり、確かめ方の列がどの行も `--version` を含む
- 失敗のときはファイル名と項目だけを出す
- 足す: `tests/check-environment.test.sh`。一時のディレクトリで通る形と失敗する形（最後の見出しが違う・見出しの行が違う・
  データの行がない・`--version` のない行がある）を確かめ、既存の `CHECK_SELFTEST` の形で `scripts/check.sh` から動かす
- 変える: `.ai/security.md` 6. の固定の点検の表に、この点検の行を足す
- 変える: `.ai/INDEX.md` と `.ai/roadmap.md` 4. の表の PS-042 の状態を今の状態にする
- 変えない: `.ai/mvp.md`・`.ai/brief.md`・`.ai/status.md`・自動の実行の定義

## 依存

- `.ai/roadmap.md` 4. の表の PS-042 の行の前に要るものが done

## 受け入れ確認

- [ ] 上の 3 点を確かめる点検が `scripts/check.sh` にある
- [ ] `tests/check-environment.test.sh` が通る形と失敗する形を確かめ、`scripts/check.sh` から動く
- [ ] `.ai/security.md` 6. の表にこの点検の行がある
- [ ] `sh scripts/check.sh` が通る
