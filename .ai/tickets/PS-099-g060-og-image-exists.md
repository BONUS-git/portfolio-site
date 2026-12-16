# PS-099 G-060 `og:image` のファイルの実在の点検を `--dist` に足す
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-060。TC-041（FR-036）は実在する `og:image` を求めるが、PS-082 では画像 `assets/background.jpg`（G-057）が
まだないため、`og:image` の欄・同じホスト・名前の形の点検までしか足していない。画像が入ったあとに、`og:image` の名前の
ファイルが `dist` にあることの点検とテストを `tools/verify/dist.py` に足し、PS-082 の TC-041 の項目を満たす。

## 範囲

- 変える: `tools/verify/dist.py`（`og:url` のフォルダから見た `og:image` の名前のファイルが `--dist` の場所にあること。
  失敗の行は項目 `dist` とファイル名だけで、値を出さない。`DENY_LIST_FILE` を読まない）
- 変える: `tests/test_tc041_ogp.py`（画像を消した一時の出力で終了の値 1・項目 `dist` になるテスト。名前に TC-041）
- 変える: `.ai/gaps.md` G-060 の理由の担当を PS-099 にし（PS-082 は PS-099 を前に要るものに持ち、PS-099 が done になってから done にする）、
  点検とテストを足したあと理由に `残りはない` を書く。PS-082 の TC-041 の項目を済みにし、受け入れ確認がすべて済めば `状態: done`
- 変える: `.ai/roadmap.md` 4. の表に PS-099 の行（M1-7（F-12）・前に要るもの PS-093・TC-041）を足し、PS-082 の行の前に要るものに PS-099 を足す
- 変える（G-060 を「未実装」と書く記述を今の状態に直す）: `.ai/tests/test-plan.md` TC-041・`.ai/security.md` S-14・
  `.ai/api.md`・`.ai/architecture.md` の SEO・OGP の行・`.ai/INDEX.md` の `tools/verify/dist.py` の行・
  `tools/verify/dist.py` と `tests/test_tc041_ogp.py` の docstring
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`assets/`・`templates/`・自動の実行の定義・外の依存

## 依存

- `.ai/gaps.md` G-060 の行が挙げる画像のチケット PS-093（G-057）が done（`assets/background.jpg` がレポジトリにある）

## 受け入れ確認

- [ ] `python3 -m tools.verify --dist` が、`og:image` の名前のファイルが `dist` にないとき終了の値 1・項目 `dist` で失敗し、
      サンプルのビルドの出力では通る
- [ ] `tests/test_tc041_ogp.py` に、ビルドの一時の出力から `background.jpg` を消すと失敗するテストがあり、名前に TC-041 が入っている
- [ ] PS-082 の TC-041 の項目が済みになっている
- [ ] `.ai/gaps.md` G-060 の理由の担当が PS-099 で、`残りはない` がある
- [ ] `.ai/roadmap.md` 4. の表に PS-099 の行があり、PS-082 の行の前に要るものに PS-099 がある
- [ ] `sh scripts/check.sh` が通る
