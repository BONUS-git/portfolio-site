# PS-116 G-002 Developer の連絡先の欄
状態: 取り下げ
M: M1
種類: 実装
担当: ジョブ
親: なし
依存: PS-077

## 取り下げ

2 回直しても workflow.md との突合を通らず、取り下げた（12-22）。G-002 は、要るなら新しいチケットで切り直す。
このチケットを前に要るものにしていたチケット（PS-097・PS-101）の `依存:` からは外した。

## 目的

`.ai/gaps.md` G-002。OQ-002 の決定（開発者はハンドル名で表示し、連絡先を載せる）と ADR 0010（連絡先は `https://` のリンクだけ。FR-041）を
`developer.json` の型・サンプル・`developer.html` に反映する。公開前検証 C2 の規則は変えない。

## 範囲

- 変える: `schema/developer.schema.json`（頂に `contacts` を必須で足す。`{label, url}` の配列で 1 件以上。`url` は `^https://` の `pattern`。
  すべての object が `additionalProperties: false`）
- 変える: `content/developer.json`（`contacts` に架空の 1 件。`url` は `https://example.invalid/contact`）
- 変える: `templates/` の Developer のテンプレートと `tools/build/developer.py`（`contacts` を `label` を文字にしたリンクで出す。
  値は HTML のエスケープを通す。メール・電話のリンクを出さない）。`assets/style.css` で足りなければ `.ai/design/notes.md` 9.「Developer」に書く
- 変える: TC-031・TC-032 のテスト（`tests/test_tc031_developer_page.py`・`tests/test_tc032_developer_schema.py`。連絡先が出ること、禁止の欄名から
  `contact` を外し `contacts` は頂の 1 件だけ）
- 足す: TC-068 のテスト `tests/test_tc068_developer_contacts.py` と `tests/verify-tests.tsv` の行（`mailto:`・`tel:`・`http:`・`javascript:` の
  `url` はスキーマで失敗する・`label` のメールの形は C2 で失敗する・`contacts` がない／0 件で失敗する）
- 変える: `.ai/design/compare.md` の Developer の行の「違い」、`.ai/INDEX.md`（G-002 の行は秘書が閉じる。AUT-87）
- 変えない: C2 の規則（`tools/verify/rules.py`）・`.ai/mvp.md`・`.ai/status.md`・`LICENSE`・`README.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）

## 受け入れ確認

- [ ] TC-031: `developer.html` に `https://example.invalid/contact` のリンクの連絡先が出て、`mailto:`・`tel:` が出ないテストがある
- [ ] TC-032: 欄名の禁止に `contact` がなく、`contacts` は頂の 1 件だけであることを確かめるテストがある
- [ ] TC-068: `mailto:`・`tel:`・`http:`・`javascript:` の `url`、`contacts` がない・0 件が失敗し、`label` のメールの形が C2 で失敗するテストがある
- [ ] 上のテストの名前に TC の番号が入り、`tests/verify-tests.tsv` の一覧と整合する
- [ ] C2 の規則を変えていない
- [ ] G-002 の残りが直っている（AUT-87: 行の `残りはない` はジョブが書かない。このチケットが done になったあと、秘書が書く）
- [ ] `sh scripts/check.sh` が通る
