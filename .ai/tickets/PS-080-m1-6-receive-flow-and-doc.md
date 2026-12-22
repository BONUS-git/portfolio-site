# PS-080 M1-6 更新の受け取りの一続きと BONUS 側の手順の文書
状態: done
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-6（F-10。FR-016・FR-031・FR-033）。契約に合う架空の更新データが公開前検証 → ページの生成 → 更新履歴への記録まで
一続きに通り、通らない更新データは反映されないことをテストで確かめ、BONUS 側の手順を `docs/bonus-update.md` に書く。
受け持つ TC は `.ai/tests/test-plan.md` の TC-019・TC-035・TC-038。

## 範囲

- 作る: 一続きのテスト（一時の `content/` に架空の更新を追記し、`scripts/build.sh` を動かす）。通らない更新データでは失敗し
  `dist/` が残らず、更新履歴に出ない
- 作る: `docs/bonus-update.md`（置き場・形・検査の動かし方・作業の枝 `bonus/update-<YYYYMMDD-HHMM>` と取り込みの依頼・
  `updates.json` は追記だけ・マスターが差分で確かめる項目と範囲）。実在のホスト名・認証情報・絶対パスを書かない
- 作る: 文書の見出しを `scripts/check.sh` から確かめる点検
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・外の依存。BONUS 側の収集と生成・送り（FR-034・FR-040）は M2

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-6 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [x] TC-035: 通る更新で `updates.html` に記録が出て最終更新日時が変わり、通らない更新で `scripts/build.sh` が失敗し反映されないテストがある
- [x] TC-038: `docs/bonus-update.md` の 4 つの節を点検が確かめ、文書に実在のホスト名・認証情報・絶対パスがない
- [x] TC-019: `docs/bonus-update.md` にマスターの確かめる項目（C3・C6・C7）と範囲（暫定: すべての更新。OQ-005）の節があることを点検が確かめる
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
