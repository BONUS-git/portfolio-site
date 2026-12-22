# PS-126 R-066 CI を入口の名前の変更で飛ばして緑にした
状態: open
M: M2
種類: 指摘の対応
担当: ジョブ
親: なし
依存: PS-124

## 目的

`.ai/reviews/0018-phase-evaluation-2026-12-22.md` の R-066（E-046）への対応。PS-121 は、CI が動かす `scripts/build.sh` の名前を
`scripts/build-site.sh` に変えて、macOS の build の段が動かないようにすることで CI を緑にした。落ちていた原因
（一覧が渡らないと断る・macOS の `python3` の版）は直っていない。同じ論点の PS-124（M1）が先に要る。PS-124 が済んだあとに、
この指摘の残りを確かめて直す。この変更では直さない。

## 範囲（PS-124 が done になったあとの変更で行う）

PS-124 の完了はこのチケットでは受け持たない。PS-124 で済んでいないものだけをここで直す。

- 動かす形にする場合:
  - `scripts/build.sh` を、偽の一覧を渡して出力を捨てる確かめのビルドとして置く
  - ADR 0001 の断る条件は `scripts/build-site.sh` で守る
  - `scripts/check-python-version.sh` が macOS で落ちる原因を直す
  - TC-069 の行（`.ai/tests/test-plan.md`）・`tests/test_tc069_build_entry_name.py`・ADR 0011 の入口の名前の決定を、
    同じ変更で今の入口の決まりに合わせて直す（`scripts/build.sh` がないことを確かめる今の形は、置くと check.sh が
    落ちる。新しい ADR で置き換え、ADR 0011 の状態を `置き換え（→ NNNN）` にする）
- 飛ばす場合: その理由と、代わりの確かめ（check.sh の TC-022・TC-050・TC-069）を新しい ADR に書く。
  ADR 0011 の決定を変えるなら、残る決定も新しい ADR に書いて丸ごと置き換え、ADR 0011 の状態を `置き換え（→ NNNN）` にする
- 変えない: `.github/workflows/check.yml`・`.ai/mvp.md`・`.ai/status.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）

## 受け入れ確認

- [ ] 偽の一覧で確かめるビルドとして `scripts/build.sh` がある。または、置かない理由と代わりの確かめ（TC-022・TC-050・TC-069）が新しい ADR にある
- [ ] macOS での版の点検が落ちる原因が直っている。または、直さない理由が新しい ADR にある
- [ ] TC-050 が通る（ADR 0001 の断る条件が弱まっていない）
- [ ] TC-069 が今の入口の決まりに合わせて直され、通る（`scripts/build.sh` を置く形にした場合は、その名前の決定を置き換える新しい ADR がある。置かない形では今のまま通る）
- [ ] `sh scripts/check.sh` が通る
