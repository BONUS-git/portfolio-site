# PS-174 G-095 検証の欄のパスが C4 の形のとき標準エラーに出さない
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: PS-155

## 目的

`.ai/gaps.md` G-095・G-096。PS-110 の見直しの R3-F1（重大）・R3-F2（軽微）。検証の出力の「欄のパス」が C4 の形（内部ホスト名など）のとき、そのまま標準エラーに出る。`tools/verify/walk.py` の `strings()` は、キーを `$.db.internal` のようにつないで欄のパスにする。キーを 1 つずつ C4 に照らす（`hit`）だけで、つないだパス全体は照らしていない。`.ai/security.md` 2.・`.ai/api.md` 3.2 に合わせて、つないだパスが C4 の形に当たるときは、パスを出さず親のパスと項目だけを出す。その扱いを `.ai/api.md` 3.2 に書く（今の 3.2 にはキーの 1 つずつの扱いしかない）。あわせて `tests/verify-tests.tsv` の TC-066 の行の項目を、テストごとの確かめる項目に合わせる。

## 範囲

- 変える: `tools/verify/` の欄のパスを出す箇所・そのテスト（今の `scripts/check.sh` が動かす置き場）・`tests/verify-tests.tsv` の TC-066 の行・`tests/check_test_list.py`（`TC_ITEM` の TC-066 を `C1` だけから、`C1` か `C4` のどちらかを認める形に直す。ほかの TC の対応は変えない）・`.ai/api.md` 3.2（つないだパスの扱い）・`.ai/tests/test-plan.md` の TC の行（足りなければ）・`.ai/gaps.md` G-095・G-096
- TC-066 の項目の決め方 `[assumed]`: C4 を確かめる行（`test_tc066_schema_failure_and_c4_reported`・`test_tc066_c1_shaped_key_with_c4_value_is_not_echoed`、足すテスト）は `C4`。外すものを確かめる行（読めない JSON・深すぎる JSON・記号リンク・layout・未知のキー）は、C 行が出ないことを確かめ、C1・C4 の区別がないので、今のまま `C1` にする（`tests/check_test_list.py` の「C1〜C7 のすべてに失敗と通るの行」の点検にも `C1` が要る）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`・`.github/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）。表（`.ai/roadmap.md` 4.）で前に要るものが done

## 受け入れ確認

- [ ] C4 の形の欄のパス（例: `db.internal` の形のキーをつないだ `$.db.internal`）を持つ一時の入力で、標準エラーにそのパスが出ず、ファイル名と項目だけが出る（テストで確かめる）
- [ ] `.ai/api.md` 3.2 に、つないだパスが C4 の形に当たるときの扱いが書かれている
- [ ] `tests/verify-tests.tsv` の TC-066 の行の、C4 を確かめるものの項目が `C4` で、外すものを確かめる行は範囲の決め方のとおり `C1` である。`tests/check_test_list.py` がその対応で通る
- [ ] `.ai/gaps.md` G-095・G-096 の理由の頭が `残りはない（PS-174）` である
- [ ] `sh scripts/check.sh` が通る
