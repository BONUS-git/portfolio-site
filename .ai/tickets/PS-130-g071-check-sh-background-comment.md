# PS-130 G-071 check.sh の背景の画像のコメントを今の状態に直す
状態: open
M: M1
種類: 指摘の対応
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-071。`scripts/check.sh` のデザインの点検の前のコメント（背景の画像 TC-063・TC-064 の 2 行）に
「`--require-background`（TC-064）は、マスターが置いたあと PS-093 が足す（G-057）」が残っている。背景の画像
`assets/background.jpg` は PS-093 で写され、TC-064 は `test_tc064_real_repo_background_matches_mock` が `run_tests`
から確かめるので、コメントが今の状態と食い違う。コメントを今の状態に直し、G-071 の残りをなくす。動きは変えない。

## 範囲

- 変える: `scripts/check.sh` の上のコメントの 2 行だけ（「背景の画像（TC-063）: assets/background.jpg があればモックの
  画像とバイトが同じ。TC-064（画像があること）は run_tests の test_tc064_real_repo_background_matches_mock が確かめる」の形）。
  コマンドの行・引数・順は変えない。`scripts/check.sh` の変更なので、マスターの承認を待つ（CLAUDE.md の「確かめを足す」）
- PS-099 が `--require-og-image` を check.sh に足す変更と同じときに出してよい（先に出たほうでコメントを直す）
- 変える: `.ai/gaps.md` G-071 の理由の受け持ちを PS-130 にする（`残りはない` は書かない。done のあと秘書が書く。AUT-87）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`tests/`・`tests/check_design.py`・`.github/workflows/check.yml`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）
- マスターの承認（`scripts/check.sh` の変更）

## 受け入れ確認

- [ ] `scripts/check.sh` のコメントに「マスターが置いたあと PS-093 が足す」がなく、TC-064 は run_tests から確かめると書かれている
- [ ] `scripts/check.sh` のコメントでない行に差分がない（`git diff` でコメントの行だけが変わる）
- [ ] `.ai/gaps.md` G-071 の理由の受け持ちが PS-130 になっている
- [ ] `sh scripts/check.sh` が通る
