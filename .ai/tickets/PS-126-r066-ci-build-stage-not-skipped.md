# PS-126 R-066 CI を入口の名前の変更で飛ばして緑にした
状態: done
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

## 確かめた結果

PS-124 と PS-129 が R-066 の中身を済ませており、このチケットで直す残りはない。

- `scripts/build.sh` は、偽の一覧を渡し、一時の木で `scripts/build-site.sh` を動かして出力を捨てる確かめのビルドである。外の `DENY_LIST_FILE` は `unset` で使わない。ADR 0001 の断る条件は `scripts/build-site.sh` が守る（TC-050）。
- macOS での版の点検が落ちる原因は直っている。`build.sh` が `.python-version` の版の処理系を、PATH → `RUNNER_TOOL_CACHE` → CI のときだけ `brew` の順に探す（ADR 0013「処理系の選び方」、TC-070）。`check-python-version.sh` の点検は弱めていない。
- 入口の名前の決定は、ADR 0011 が `置き換え（→ 0012）`、ADR 0012 が `置き換え（→ 0013）`、ADR 0013 が `採用` である。飛ばす案を選ばなかった理由も ADR 0013 にある。
- TC-069（`.ai/tests/test-plan.md`・`tests/test_tc069_build_entry_name.py`）は、`build.sh` と `build-site.sh` の両方があり、`build.sh` が偽の一覧で `build-site.sh` を動かすことを確かめる。
- `.ai/architecture.md`・`.ai/environment.md`・`.ai/diagrams/component-site.md` は ADR 0013 と同じである。確かめの入口 `scripts/build.sh` と `scripts/build-site.sh` の注記も ADR 0013 を指す。
- `sh scripts/check.sh` は、ネットワークなしで最後の行が `check: ok`。`test-results/unittest.xml` は 418 件で failure・error・skipped が 0。
- CI の macOS の build の段が緑かは、ジョブからは確かめられない。08511ab の CI は機械が割り当てられず始まらなかったので、結果がない。この確かめは G-070（PS-128）が受け持つ。

## 受け入れ確認

- [x] 偽の一覧で確かめるビルドとして `scripts/build.sh` がある。または、置かない理由と代わりの確かめ（TC-022・TC-050・TC-069）が新しい ADR にある（`scripts/build.sh` がある。ADR 0013）
- [x] macOS での版の点検が落ちる原因が直っている。または、直さない理由が新しい ADR にある（ADR 0013・TC-070）
- [x] TC-050 が通る（ADR 0001 の断る条件が弱まっていない）（check.sh で通った）
- [x] TC-069 が今の入口の決まりに合わせて直され、通る（`scripts/build.sh` を置く形にした場合は、その名前の決定を置き換える新しい ADR がある。置かない形では今のまま通る）（ADR 0013 が置き換え、通った）
- [x] `sh scripts/check.sh` が通る（`check: ok`）
