# PS-111 G-063 repo_scan が UTF-8 でない名前を点検から外さない
状態: open
M: M1
種類: 指摘の対応
担当: ジョブ
親: なし
依存: PS-129

## 目的

`.ai/reviews/0014-code-review-2026-12-17.md` の R-057。`tools/verify/repo_scan.py` は UTF-8 でない名前のファイルを
S-16 の点検から黙って外し、失敗の行の名前を `layout.clean` に通さないので改行を含む名前で偽の行も作れる。
git の一覧をバイトで受けて `os.fsdecode` で開き、出すパスは `layout.clean` に通す。

## 範囲

- 変える: `tools/verify/repo_scan.py`
- 変える: `.ai/security.md` 6. の S-16（名前の扱いを書く）
- 足す: TC-067 の行（`.ai/tests/test-plan.md`）・`tests/test_tc067_repo_scan_names.py`・`tests/verify-tests.tsv` の行・
  `.ai/roadmap.md` 4. の表のこのチケットの行（TC-067）
- 変えない: `.ai/mvp.md`・`.ai/status.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）

## 受け入れ確認

- [ ] UTF-8 でない名前のファイルが点検から外れず、C1 の形の値があれば失敗の行が出る
- [ ] 改行を含む名前でも失敗の行は 1 行で、名前は `layout.clean` を通っている
- [ ] TC-067 のテストは、git の一覧（`-z` のバイト列）にファイルの仕組みを通さず UTF-8 でない名前を入れ、
  `repo_scan` の読み込みを差し替えて確かめる。どの環境（APFS を含む）でも動き、skip は 0 件（`tests/check_test_list.py`
  の TC-018 が通る）`[assumed]`
- [ ] 既存の TC-046・TC-047・TC-054・TC-055 が通る
- [ ] `.ai/security.md` 6. の S-16 に名前の扱いがある
- [ ] G-063 の残りが直っている（AUT-87: 行の `残りはない` はジョブが書かない。このチケットが done になったあと、秘書が書く）
- [ ] `sh scripts/check.sh` が通る
