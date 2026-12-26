# PS-191 G-099 開発コストの FR と TC を見直した REQ-053 にそろえる
状態: done
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

REQ-053 は、見直した仕様（`.ai/allocation.md` の REQ-053・PRE-095〜098）で次の 3 つを求める。FR-024・TC-028・PS-133 の受け入れ確認は、まだどれも持たない。

- 含める費用の定義と取得元（請求の記録）を `<details>` で開けること
- Overview の抜粋が `metrics.html` と同じ値を使うこと
- 受け入れで「含める費用の定義が出る」こと

FR-024・TC-028・PS-133 の受け入れ確認を、この仕様にそろえる。コードとテストは PS-133 が直すので、このチケットでは直さない。

## 範囲

- 変える: `.ai/requirements.md` の FR-024、`.ai/tests/test-plan.md` の TC-028、PS-133 の受け入れ確認、`.ai/gaps.md` の G-099 の理由（今の状態に書き直す）
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`（中身も参照も）・`.ai/status.md`・`scripts/check.sh`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] FR-024 に `<details>` と、Overview の抜粋が同じ値を使うことが書いてある（REQ-053）
- [x] TC-028 の文に「含める費用の定義が出る」「Overview の抜粋が `metrics.html` と同じ値を出す」があり、FR の列に REQ-053 がある
- [x] PS-133 の受け入れ確認が、TC-028 と同じ向きの項目を持つ
- [x] G-099 の理由が今の状態に書き直してある
- [x] `sh scripts/check.sh` が通る
