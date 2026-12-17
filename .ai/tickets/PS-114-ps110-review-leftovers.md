# PS-114 PS-110 の見直しの残り（R3-F1・R3-F2）を直す
状態: open
M: M1
種類: 指摘の対応

## 目的

PS-110（G-062）は、見直しの 3 回目の指摘 2 件を残したままマスターの承認でマージされた。マスターの判断で、マージは進め、
残りをこのチケットで直す。

- R3-F1（重大）`tools/verify/texts.py`: 欄のパスは、1 つずつ『安全』とされたキーを `.` でつなぐので、つないだ結果が
  C4 の形（内部ホスト名など）になりうる。例: スキーマで落ちた JSON の型にない `{"db": {"internal": ...}}` が
  `$.db.internal` として標準エラーに出る。`corp.example.internal` も同じ。`.ai/security.md` 2.・`.ai/architecture.md` の
  「検査の失敗の出力」・`.ai/api.md` 3.2（キーの値を出さない）に反する
- R3-F2（軽微）`tests/verify-tests.tsv`: TC-066 の行の項目がすべて `C1`（`tests/check_test_list.py` の TC_ITEM）。
  C4 を確かめるテストや、外すもの（読めない JSON・深すぎる JSON・記号リンク・layout）のテストと合わない

## 範囲

- 変える: `tools/verify/texts.py`（つないだ欄のパス全体も C1〜C6 に照らし、当たれば欄のパスを出さない。または型にないキーの
  パスは出さず、位置の目印だけにする）。どちらにしたかを `.ai/api.md` 3.2 に書く
- 変える: `tests/test_tc066_schema_failed_texts.py`（`db.internal`・`corp.example.internal` の形のキーで、出力に
  つないだパスが出ないテスト。名前に TC-066）
- 変える: `tests/verify-tests.tsv`・`tests/check_test_list.py`（TC-066 の行の項目をテストの中身に合わせる）
- 変える: `.ai/tests/test-plan.md` TC-066 の行（項目が変わるなら）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`assets/`

## 依存

- PS-110 が done（済み）

## 受け入れ確認

- `tests/test_tc066_schema_failed_texts.py` に、キー `db` の下の `internal` を持つスキーマで落ちた JSON を検証にかけ、
  標準エラーに `db.internal` が出ないことを確かめるテストがある
- `tests/verify-tests.tsv` の TC-066 の行の項目の列が、C1 だけでなく、各テストが確かめる項目になっている
- `.ai/api.md` 3.2 に、つないだ欄のパスの扱いが書かれている
- `sh scripts/check.sh` が通る
