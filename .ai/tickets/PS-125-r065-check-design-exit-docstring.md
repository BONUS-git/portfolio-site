# PS-125 R-065 check_design の終了の値の説明が実装と違う
状態: open
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/reviews/0017-code-review-2026-12-22.md` の R-065（C-009）に対応する。`tests/check_design.py` のモジュールの docstring が
書く終了の値と使い方を、実装に合わせる。直すのは docstring（文書）だけ。

## 範囲

- 変える: `tests/check_design.py` のモジュールの docstring だけ。
  - 終了の値の行を「通れば 0、見つけたら 1（読めないファイルも問題の行として 1）、2 は引数の誤りと `--repo`/`--dist` が
    ディレクトリでないとき」に直す
  - 使い方の行を `[--require-shots] [--require-shots-once-placed]` にし、両方を渡すと `--require-shots` が勝つことを書く `[assumed]`
  - argparse を排他にする変更はしない（種類が文書の更新のため）
- 変えない: docstring より下のコード・`scripts/check.sh`・テスト・`.ai/api.md`・`.ai/architecture.md`・`.ai/async.md`・
  `.ai/tests/test-plan.md`・`.ai/mvp.md`・`.ai/status.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）。なし

## 受け入れ確認

- [ ] docstring の終了の値の行に「読めないファイルは 2」の記述がなく、2 は引数の誤りと `--repo`/`--dist` がディレクトリでないときだと書いてある
- [ ] 使い方の行に `--require-shots | --require-shots-once-placed` の `|` がなく、両方を渡したときに `--require-shots` が勝つと書いてある
- [ ] この変更で、docstring の外・`scripts/check.sh`・テスト・`.ai/mvp.md` が変わっていない
- [ ] `sh scripts/check.sh` が通る
