# PS-037 G-040 拒否の一覧の点検のテストを利用者の git の設定から切り離す
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-040（R-023）。`tests/check-deny-list.test.sh` は、`scripts/check.sh` の拒否の一覧の点検（FR-009・NFR-002）を
一時のレポジトリで確かめる。点検は `git ls-files --others --exclude-standard` で未追跡のファイルを数えるので、利用者の全体の
除外の設定（`core.excludesFile`）や、それが無いときに git が読む既定の全体の除外のファイル（`$XDG_CONFIG_HOME/git/ignore`・
`$HOME/.config/git/ignore`）で失敗するはずのケースが通ってしまう。また「git の作業ツリーでない」のケースは、`TMPDIR` が
git の作業ツリーの中にあると `rev-parse` が通ってしまう。テストの結果を手元と確認の環境の作りから切り離す。

## 範囲

- 変える: `tests/check-deny-list.test.sh` の中で `GIT_CONFIG_GLOBAL=/dev/null`・`GIT_CONFIG_NOSYSTEM=1` を設定し、
  `GIT_CEILING_DIRECTORIES` を一時のディレクトリの親にし、`GIT_DIR`・`GIT_WORK_TREE`・`GIT_INDEX_FILE` などを外す。
  既定の全体の除外のファイルも読ませないため、`HOME` と `XDG_CONFIG_HOME` をテストの一時のディレクトリに向ける
  （`GIT_CONFIG_GLOBAL=/dev/null` だけでは既定の `git/ignore` は読まれる）`[assumed]`
- 変える: `.ai/gaps.md` G-040 の理由の列に `残りはない` とこのチケットを書く
- 変えない: `scripts/check.sh` の点検の中身・`.ai/mvp.md`・`.ai/status.md`・自動の実行の定義

## 依存

- なし（あとで変えても安い直しなので、ほかのチケットの前に要るものに入れない）

## 受け入れ確認

- [ ] TC-048: 外から全体の除外の設定（`*.csv`・`*.txt`・`*.json` を除外する `core.excludesFile`）を与えても、テストの結果が変わらない
- [ ] TC-048: `core.excludesFile` を設定せず、既定の全体の除外のファイル（`$XDG_CONFIG_HOME/git/ignore` と `$HOME/.config/git/ignore`）に
  同じ型を書いても、テストの結果が変わらない
- [ ] TC-048: `TMPDIR` を git の作業ツリーの中にしても、「git の作業ツリーでない」のケースを含めテストの結果が変わらない
- [ ] テストの名前（出力の行）に TC-048 が入っている
- [ ] `.ai/gaps.md` G-040 の理由に `残りはない` がある
- [ ] `sh scripts/check.sh` が通る
