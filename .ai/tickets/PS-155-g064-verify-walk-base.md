# PS-155 G-064 検証の走査の土台を 1 か所にまとめる
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-064。`tools/verify/texts.py` と `tools/verify/check_c4_c6.py` が、JSON の文字列を欄のパスつきで返す `_strings` と、
loaded と本文のファイルを回す走査の形をほぼ同じに写している。走査の土台を 1 か所（例 `tools/verify/walk.py`）にまとめ、
2 つは項目の関数だけを渡す形にする。ふるまいは変えない（C1〜C6 の結果・欄のパスの形・読む範囲）。

## 範囲

- 変える: `tools/verify/` の走査の土台（新しい小さなモジュール）と、`texts.py`・`check_c4_c6.py`
- 変える: テスト（土台の部品のテスト）と `.ai/tests/test-plan.md` の部品の TC の行（確かめない TC の番号は付けない）。`.ai/roadmap.md` 4. の行に TC の番号を書く
- 変える: `.ai/gaps.md` G-064 の理由の受け持ちを PS-155 にする（理由の「チケットは切らない」の文を消す）
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行（TC の番号つき）を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh` の命令・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] `_strings` と走査の形が 1 か所にあり、`texts.py` と `check_c4_c6.py` の両方がそれを使う
- [ ] 今の C1〜C6 のテストが、変えずに通る
- [ ] 土台の部品のテストがあり、テスト項目書の部品の TC の番号が付いている
- [ ] `.ai/gaps.md` G-064 の理由の頭に `残りはない（PS-155）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行があり、TC の番号が書かれている
- [ ] `sh scripts/check.sh` が通る
