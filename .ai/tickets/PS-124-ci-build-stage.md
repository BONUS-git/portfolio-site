# PS-124 CI の build の段を、飛ばすのでなく確かめとして動かす
状態: done
M: M1
種類: 指摘の対応
担当: ジョブ
親: なし
依存: PS-121

## 目的

PS-121 は、CI の決まった形（`.github/workflows/check.yml`。AUT-72）が `scripts/build.sh` を見つけたら macOS で動かす段を、
ビルドの入口の名前を `scripts/build-site.sh` に変えることで飛ばして、CI を緑に戻した。落ちていた原因（一覧が渡らないと断る・
macOS の `python3` の版）は直っておらず、macOS でのビルドは CI で確かめられなくなった。
飛ばしたままにするか、確かめとして動かすかを決め、動かすならその形にする。

## 範囲

- 確かめる: `check` ジョブ（ubuntu）の `sh scripts/check.sh` が、ビルドの入口を一時の木で動かすテスト（TC-022・TC-050・TC-069）で、
  ビルドの確かめを今どこまで持っているか。持っていない確かめ（macOS・版）を書き出す
- どちらかにする（`[assumed]`。決めたことを ADR 0012 に書く）:
  - 動かす: CI の決まった形の `scripts/build.sh` を、公開でない確かめのビルド（テスト用の偽の一覧を渡して、出力を捨てる）として置く。
    ADR 0001 の「一覧が渡らなければ断る」は本物のビルドの入口（`scripts/build-site.sh`）でそのまま守る
  - 飛ばす: macOS のビルドを CI で確かめないことと、その理由・代わりの確かめを ADR 0012 に書く
- `scripts/check-python-version.sh` が macOS の `python3` で落ちる件: CI の環境の版の決め方（`actions/setup-python` の有無）を確かめ、
  落ちるならその原因を直す
- 変えない: `.github/workflows/check.yml`（CI の決まった形は秘書の標準の写し）・ADR 0001 の断る条件

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）

## 確かめた結果

- 決めたこと: 「動かす」にした（`[assumed]`）。題と R-066 の直し方が「動かす」を指し、ジョブと BONUS 側も macOS で動くので、
  macOS でのビルドを確かめる意味がある。「動かす」は ADR 0011 の決定（`build.sh` という名前にしない・CI で偽の一覧を渡さない）を
  変えるので、ADR 0011 に足さず、新しい ADR 0012 で丸ごと置き換えた（CLAUDE.md の ADR の決まり。範囲と受け入れ確認の
  「ADR 0011」は「ADR 0012」に直した）
- `check.yml` に `actions/setup-python` はない。ubuntu の `check` ジョブはイメージの `python3`（3.12 系）で動いて通る。
  macOS の `build` ジョブはイメージの既定の新しい版の `python3` になり、版の点検で落ちる。原因は `scripts/build.sh` が
  `.python-version` の版の処理系を探して選ぶ形（PATH → `RUNNER_TOOL_CACHE` → CI のときだけ `brew`）で直した。版の点検は弱めない
- ubuntu の `check.sh` が持つ確かめ: 一時の木で `build-site.sh` を動かす（TC-022・TC-050）・入口のファイルの形（TC-069）。
  持たなかった確かめ: macOS の `sh`・`mktemp`・`cp` でビルドが通ること・macOS で 3.12 系を選べること（`build` の段が持つ。
  TC-070 が `build.sh` の処理系の選び方を ubuntu で確かめる）・本物の一覧でのビルド（M2・G-022。CI で確かめない）
- CI の `build` の段が緑かは、ジョブからは確かめられない（`check.yml` は秘書が持つ）。確かめは G-070 に向けた

## 受け入れ確認

- [x] ビルドの確かめが CI のどこで行われるか（ubuntu の `check.sh`・macOS の build の段・CI で確かめないもの）が ADR 0012 に書かれる
- [x] 動かす形にした: CI の build の段が `scripts/build.sh` を動かす形になっている（push のあとに段が緑になったかの確かめは G-070）。飛ばさないので、その理由の代わりに、飛ばす案を選ばなかった理由が ADR 0012 にある
- [x] `scripts/build.sh` の守りが `.ai/security.md`（S-12）と `.ai/environment.md`（3.・4.）に書かれ、TC-070 で確かめられる（外の `DENY_LIST_FILE` を使わない・`dist/` に触らない・パスを出さない・合う処理系がなければ版の点検で落ちる・`brew` は CI のときだけ）
- [x] ADR 0001 の断る条件が弱まっていない（TC-050 が通る）
- [x] `sh scripts/check.sh` が通る
