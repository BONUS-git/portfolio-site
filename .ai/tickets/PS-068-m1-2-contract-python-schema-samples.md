# PS-068 M1-2 公開用データの契約: 版の固定・型・サンプル
状態: done
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-2（F-02。FR-003〜FR-005）。処理系の版の固定（ADR 0008）、各セクションの公開用データの型 `schema/`、
架空のサンプル `content/` を作り、`sh scripts/check.sh` がサンプルを型で確かめるようにする。受け持つ TC は
`.ai/tests/test-plan.md` の TC-003・TC-004・TC-005・TC-006・TC-049・TC-053。

## 範囲

- 作る: `.python-version`（中身は `3.12` の 1 行）。`scripts/check.sh` に版の点検（Python のコードを動かす前に `python3` の版を
  `.python-version` と比べ、ないか違えば失敗。台本は `scripts/check-python-version.sh`）を足す
- 作る: `schema/<セクション>.schema.json`（overview・development・metrics・architecture・developer・updates）。
  `metrics.json` の各指標は `id`（`^[a-z][a-z0-9-]*$`）、`overview.json` は `metric_highlights`（1 件以上）を持つ（`.ai/db.md` 2.・3.1）
- 作る: `content/` の 6 つの JSON と `content/text/` の Markdown。値は架空だけ（`example.invalid`・「プロジェクト A」）で、
  システムの役割・機能・開発の進め方だけを書き、私生活・金額・実名・連絡先・絶対パス・名前の由来を書かない
- 作る: サンプルを型で確かめる標準ライブラリだけの検査（`tools/verify/schema.py`）と、通る形・失敗する形のテスト
  （`tests/`。台本は `tests/run_tests.py`、結果は JUnit XML で `test-results/` に。`scripts/check.sh` から動く）。
  型の検査の入口の形（`python3 -m tools.verify`）は PS-069 が作る。この変更では、PS-069 が引き継ぐ関数として置く `[assumed]`
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・`standards/`・外の依存

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-2 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [x] TC-003: `content/` に 6 つの JSON があり UTF-8 で読め、長い本文は `content/text/` だけにあることをテストが確かめる
- [x] TC-004: `schema/` に 6 つの型があり、`sh scripts/check.sh` が `content/` の各 JSON を対応する型で確かめる
- [x] TC-005: 必須の欄がない・型が違う・型にない欄がある一時のデータで失敗するテストと、通る形のテストがある
- [x] TC-006: サンプルの URL のホストが `example.invalid` だけで、実在の人・団体・連絡先の欄がなく、私生活・金額・名前の由来・絶対パスの語がないことを点検が確かめる
- [x] TC-049: `.python-version` が `3.12` の 1 行で、版の不一致・ファイルなしで失敗し一致で通るテストがある
- [x] TC-053: テストの台本が、通るテストで 0・落ちるテストで 1 になり、JUnit XML を書くことをテストが確かめる
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
