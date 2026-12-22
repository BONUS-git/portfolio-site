# PS-084 環境の計画の表の点検（S-17・S-18）に TC の番号を付ける
状態: done
M: M1
種類: 実装

## 目的

`.ai/tests/test-plan.md` の部品の TC-051・TC-052。環境の計画の表の点検（`scripts/check.sh` の S-17）とその自己テスト
`tests/check-environment.test.sh`（S-18）は実装済みで、どの TC にも結びついていない。テストの名前（出力の行）に TC の番号を入れ、
TC と結びつける。

## 範囲

- 変える: `tests/check-environment.test.sh` のケース名（出力の行）に TC-051（S-17 の通る形・失敗する形）と TC-052（自己テストが
  `scripts/check.sh` から動き、利用者の git の設定によらないこと）を入れる。TC-052 のケース（`scripts/check.sh` から動くこと・外の設定の対照・外の設定つきの動かし直し）と、結果の JUnit XML の書き出し
  （`test-results/tc-051-052-check-environment.xml`）を足す。点検の中身は変えない
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・外の依存・`.ai/environment.md` の表

## 依存

- なし（あとで変えても安い直しなので、ほかのチケットの前に要るものに入れない）

## 受け入れ確認

- [x] TC-051: 通る形と、`.ai/tests/test-plan.md` の TC-051 に書いた失敗する形のそれぞれが、TC-051 を名前に持つケースで確かめられている
- [x] TC-052: 自己テストが `scripts/check.sh` から動き、利用者の git の設定によらず結果が変わらないことが、TC-052 を名前に持つケースで確かめられている
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
