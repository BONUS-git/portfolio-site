# PS-004 R-003 拒否の一覧（実在の顧客名）の置き場を決める
状態: open
M: M1
種類: 指摘の対応

## 目的

公開前検証 F-03 の C3 で使う拒否の一覧（顧客名・取引先名・案件名の語）の置き場を、公開レポジトリの外と決める。
隠したい名前をレポジトリで公開しないようにし、構成の ADR（K-004）と更新の方式の ADR（K-005）の前提をそろえる
（秘書の段階の評価 `.ai/reviews/0001-phase-evaluation-2026-12-11.md` の R-003・E-006）。

## 範囲

- 作る: `.ai/adr/NNNN-<短い英語>.md`（本物の拒否の一覧はレポジトリの外（BONUS 側かマスターの手元）に置き、レポジトリには
  架空の偽の一覧だけを置く、の決定 1 つ。状態は「採用」）。ADR に次の 2 つを書く `[assumed]`
  - 偽の一覧を置く唯一のパス: `tests/fixtures/deny-list.fake.txt`（1 行に 1 語。空行と `#` で始まる行は数えない）
  - 偽の値の見分け方: すべての語が接頭辞 `FAKE-` で始まる（例: `FAKE-顧客X社`）
  - 拒否の一覧の形のファイル: ファイル名に `deny-list`・`denylist`・`deny_list` を含むファイル（大文字と小文字を区別しない）
- 作る: `tests/fixtures/deny-list.fake.txt`（`FAKE-` で始まる架空の語だけ）
- 変える: `scripts/check.sh`（次の 2 つの点検を足す。どちらもネットワークなしで、`git ls-files` の追跡中のファイルを対象にする）
  - 拒否の一覧の形のファイルが `tests/fixtures/deny-list.fake.txt` のほかにない
  - `tests/fixtures/deny-list.fake.txt` があり、数える行がすべて `FAKE-` で始まる
- 変える: `.ai/mvp.md` F-03 受け入れ条件 C3 の置き場の記述（`[assumed]` をこの ADR の参照に直し、受け入れ条件に
  `check.sh` の上の 2 つの点検を書く）
- `.ai/mvp.md` の直しは、マスターの確認が外れるので、`.ai/mvp.md` だけの変更で出す。その変更の説明に、確かめ直しが要ることを書く
- 地図（`.ai/INDEX.md`）があれば、足した ADR を載せる

## 依存

なし（K-004・K-005 の ADR より先に書いてよい。後で書く K-004・K-005 はこの ADR を前提にする）

## 受け入れ確認

- [ ] `.ai/adr/` に、本物の拒否の一覧の置き場をレポジトリの外と決めた ADR が 1 つあり、状態の行が「採用」の 1 行だけで、理由に公開レポジトリであることが書かれている
- [ ] その ADR に、ジョブの検査のテストは架空の偽の一覧で確かめること、偽の一覧の唯一のパス `tests/fixtures/deny-list.fake.txt`、
      偽の値の接頭辞 `FAKE-`、拒否の一覧の形のファイルの決め方（ファイル名に `deny-list`・`denylist`・`deny_list` を含む）が書かれている
- [ ] `tests/fixtures/deny-list.fake.txt` があり、数える行が 1 行以上あり、すべて `FAKE-` で始まる
- [ ] `.ai/mvp.md` F-03 C3 の置き場の記述が `[assumed]` でなく、その ADR を参照している
- [ ] `.ai/mvp.md` F-03 の受け入れ条件に、`scripts/check.sh` の下の 2 つの点検が書かれている
- [ ] `scripts/check.sh` が、`git ls-files` の中に拒否の一覧の形のファイルが `tests/fixtures/deny-list.fake.txt` のほかにないことを確かめ、
      ほかにあれば失敗する（例: `tests/fixtures/deny-list.txt` を足すと失敗することを手で確かめ、確かめた事実を変更の説明に書く）
- [ ] `scripts/check.sh` が、`tests/fixtures/deny-list.fake.txt` の数える行がすべて `FAKE-` で始まることを確かめ、
      `FAKE-` で始まらない行や、ファイルがないときに失敗する（同じく手で確かめ、変更の説明に書く）
- [ ] 上の 2 つの点検がネットワークなしで通る
- [ ] `.ai/mvp.md` を変えた変更が `.ai/mvp.md` だけを変えており、その説明に確かめ直しが要ることが書かれている
- [ ] 変えたファイルに、利用者のホームを指す絶対パスと実在の顧客名・取引先名が含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [ ] `sh scripts/check.sh` が通る
