# PS-157 G-058 入口で想定外の例外を受ける
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-058。公開前検証・ビルドの入口（`tools/verify/__main__.py`・`tools/build/__main__.py`）は、想定外の例外（`OSError`・`ValueError` 以外）が
出ると traceback をそのまま出し、実行の場の絶対パスがログに出る。入口で想定外の例外を受け、`<入口>: 想定外の失敗` の 1 行と終了の値 1 にする
（`.ai/security.md` 2. の「失敗のときも見つけた値を出さない」）。

## 範囲

- 変える: `tools/verify/__main__.py`・`tools/build/__main__.py`
- 変える: テスト（想定外の例外で 1 行だけが出て終了の値が 1・traceback とパスが出ない）・`tests/verify-tests.tsv` の行・`.ai/tests/test-plan.md` の部品の TC
  （確かめない TC の番号は付けない）。`.ai/roadmap.md` 4. の行に TC の番号を書く
- 変える: `.ai/gaps.md` G-058 の理由の受け持ちを PS-157 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行（TC の番号つき）を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh` の命令・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] 2 つの入口とも、想定外の例外で `<入口>: 想定外の失敗` の 1 行だけを出し、終了の値が 1 である（traceback と絶対パスが出ない）
- [ ] 入口ごとのテストがあり、`tests/verify-tests.tsv` に行がある
- [ ] `.ai/gaps.md` G-058 の理由の頭に `残りはない（PS-157）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行があり、TC の番号が書かれている
- [ ] `sh scripts/check.sh` が通る
