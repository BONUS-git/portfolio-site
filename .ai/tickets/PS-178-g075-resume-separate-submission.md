# PS-178 G-075 職務経歴書を別途出す一文と、置かない検査を足す
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-162
依存: なし

## 目的

REQ-076（FR-050）を、ビルドの結果の検査とテストで確かめる。正式な職務経歴書はレポジトリにもサイトにも置かず、
Developer のページに別途提出の一文と `https://` の連絡先のリンクを出す。

## 範囲

- 変える: `templates/`（Developer の一文が足りないときだけ）・`tools/build/` の検査（`dist`。職務経歴書のファイルがないこと・一文と連絡先のリンクがあること）
- 職務経歴書の名前の規則は `tools.verify.personal_docs.is_resume_name`（PS-207 の S-27 が持つ）を呼ぶ。規則を 2 つ持たない
- 変える: テスト `tests/test_tc081_resume_separate.py`。TC は `.ai/tests/test-plan.md` の TC-081
- 変える: `.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令
- 職務経歴書そのものは作らない・置かない（マスターが応募先ごとに別途出す）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-081（REQ-076）のテストが通り、`sh scripts/check.sh` から動く
- [x] 失敗の出力にページの中身を出さない
- [x] `sh scripts/check.sh` が通る
