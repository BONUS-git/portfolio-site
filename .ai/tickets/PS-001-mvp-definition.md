# PS-001 MVP の定義の案を書く
状態: done
M: M1
種類: 設計の文書

## 目的

構想（`.ai/brief.md`）から、ポートフォリオサイトの MVP の定義の案（中心の体験・M1 に入れる機能・入れない機能）を
`.ai/mvp.md` に書き、マスターにしか決められないことを `.ai/open-questions.md` に「要回答」としてまとめる。
マスターが MVP を確かめ、次のデザインのモック（`.ai/design/mock/`）に進めるようにする。

## 範囲

- 作る: `.ai/tickets/PS-001-mvp-definition.md`（このチケット）・`.ai/mvp.md`・`.ai/open-questions.md`
- 変えない: 上の 3 ファイル以外のすべて（`.ai/brief.md`・`.ai/status.md`・`.ai/README.md`・`LICENSE`・
  `CLAUDE.md`・`standards/`・CI の設定・`scripts/`）
- 地図（`.ai/INDEX.md`）・図・`.ai/gaps.md` は、まだ無く、このチケットでは作らない

## 依存

なし

## 受け入れ確認

- [x] `.ai/mvp.md` に「中心の体験」「M1 に入れる機能」「入れない機能」の節があり、各 F と入れない項目にブリーフの見出し名が書かれている
- [x] 各 F に依存と受け入れ条件がある
- [x] `.ai/open-questions.md` の各 OQ に「要回答」と影響の範囲がある
- [x] 変えたファイルに、利用者のホームを指す絶対パス（macOS と Linux の利用者のディレクトリの接頭辞）が含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
