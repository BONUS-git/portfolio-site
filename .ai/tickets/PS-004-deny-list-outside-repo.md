# PS-004 R-003 拒否の一覧（実在の顧客名）の置き場を決める
状態: done
M: M1
種類: 指摘の対応

## 目的

公開前検証 F-03 の C3 で使う拒否の一覧（顧客名・取引先名・案件名の語）の置き場を、公開レポジトリの外と決める。
隠したい名前をレポジトリで公開しないようにし、構成の ADR（K-004）と更新の方式の ADR（K-005）の前提をそろえる
（秘書の段階の評価 `.ai/reviews/0001-phase-evaluation-2026-12-11.md` の R-003・E-006）。
仕分け（`.ai/triage.md` 仕分け 1）の K には当たらない（R-003 は仕分けに上がっていない）。K-004・K-005 の前提になる。

## 範囲

- 作る: `.ai/adr/0001-deny-list-outside-repo.md`（本物の拒否の一覧はレポジトリの外（BONUS 側かマスターの手元）に置き、
  レポジトリには架空の偽の一覧だけを置く、の決定 1 つ。状態は「採用」）。ADR に次を書く `[assumed]`
  - 偽の一覧を置く唯一のパス: `tests/fixtures/deny-list.fake.txt`（1 行に 1 語。空行と `#` で始まる行は数えない）
  - 偽の値の見分け方: すべての語が接頭辞 `FAKE-` で始まる（例: `FAKE-顧客X社`）
  - 拒否の一覧の形のファイル: ファイル名に `deny-list`・`denylist`・`deny_list` を含むファイル（大文字と小文字を区別しない。
    数えないのは、題としてこの語を含む ADR `.ai/adr/NNNN-*deny-list*.md` とチケット `.ai/tickets/PS-NNN-*deny-list*.md` と、
    この点検のテスト `tests/check-deny-list.test.sh` だけ）
- 作る: `tests/fixtures/deny-list.fake.txt`（`FAKE-` で始まる架空の語だけ）
- 変える: `scripts/check.sh`（次の 2 つの点検を足す。どちらもネットワークなしで、`git ls-files` の追跡中のファイルと、
  無視されていない未追跡のファイルを対象にする）
  - 拒否の一覧の形のファイルが `tests/fixtures/deny-list.fake.txt` のほかにない
  - `tests/fixtures/deny-list.fake.txt` があり、数える行が 1 行以上で、すべて `FAKE-` で始まる
- 作る: `tests/check-deny-list.test.sh`（上の 2 つの点検の通る形と失敗する形を、一時のレポジトリで確かめる。`check.sh` から動く）
- 変える: `.ai/gaps.md`（G-012・G-013 を足す）
- `.ai/mvp.md` はこの変更では直さず、G-012 にする: F-03 C3 の置き場の記述（`[assumed]`）を ADR 0001 の参照にし、
  受け入れ条件に `check.sh` の 2 つの点検と、本物の一覧が渡らない公開のための実行は失敗にすることを書く。マスターの確認が外れるので、`.ai/mvp.md` だけの変更で出し、その説明に
  確かめ直しが要ることを書く
- 本物の一覧の中身は、マスターがレポジトリの外で用意する（G-013、[外待ち]）
- 地図（`.ai/INDEX.md`）はまだないので、ADR を載せる先がない（地図を作る K-001 の変更で載せる）

## 依存

なし（K-004・K-005 の ADR より先に書いてよい。後で書く K-004・K-005 はこの ADR を前提にする）

## 受け入れ確認

- [x] `.ai/adr/` に、本物の拒否の一覧の置き場をレポジトリの外と決めた ADR が 1 つあり、状態の行が「採用」の 1 行だけで、理由に公開レポジトリであることが書かれている
- [x] その ADR に、ジョブの検査のテストは架空の偽の一覧で確かめること、偽の一覧の唯一のパス `tests/fixtures/deny-list.fake.txt`、
      偽の値の接頭辞 `FAKE-`、拒否の一覧の形のファイルの決め方（ファイル名に `deny-list`・`denylist`・`deny_list` を含む）が書かれている
- [x] `tests/fixtures/deny-list.fake.txt` があり、数える行が 1 行以上あり、すべて `FAKE-` で始まる
- [x] `.ai/gaps.md` G-012 に、`.ai/mvp.md` F-03 C3 の置き場の記述を ADR 0001 の参照にし、受け入れ条件に `check.sh` の 2 つの点検と本物の一覧が渡らない公開のための実行は失敗にすることを書く直しと、
      `.ai/mvp.md` だけの変更で出し確かめ直しが要ることが書かれている
- [x] `.ai/gaps.md` G-013 に、本物の一覧の中身をマスターがレポジトリの外で用意すること（[外待ち]、向かう M は M1）が書かれている
- [x] `scripts/check.sh` が、`git ls-files` の中に拒否の一覧の形のファイルが `tests/fixtures/deny-list.fake.txt` のほかにないことを確かめ、
      ほかにあれば失敗する（`tests/check-deny-list.test.sh` が `tests/fixtures/deny-list.txt`・`DenyList.csv`・`.ai/deny-list.md`・`.ai/design/deny-list.md` などを足すと失敗することを確かめる）
- [x] `scripts/check.sh` が、`tests/fixtures/deny-list.fake.txt` の数える行がすべて `FAKE-` で始まることを確かめ、
      `FAKE-` で始まらない行や、ファイルがないとき、数える行がないときに失敗する（同じテストで確かめる）
- [x] 上の 2 つの点検がネットワークなしで通る
- [x] この変更は `.ai/mvp.md` を変えていない
- [x] 変えたファイルに、利用者のホームを指す絶対パスと実在の顧客名・取引先名が含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
