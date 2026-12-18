# PS-124 CI の build の段を、飛ばすのでなく確かめとして動かす
状態: open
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
- どちらかにする（`[assumed]`。決めたことを ADR 0011 に足す）:
  - 動かす: CI の決まった形の `scripts/build.sh` を、公開でない確かめのビルド（テスト用の偽の一覧を渡して、出力を捨てる）として置く。
    ADR 0001 の「一覧が渡らなければ断る」は本物のビルドの入口（`scripts/build-site.sh`）でそのまま守る
  - 飛ばす: macOS のビルドを CI で確かめないことと、その理由・代わりの確かめを ADR 0011 に書く
- `scripts/check-python-version.sh` が macOS の `python3` で落ちる件: CI の環境の版の決め方（`actions/setup-python` の有無）を確かめ、
  落ちるならその原因を直す
- 変えない: `.github/workflows/check.yml`（CI の決まった形は秘書の標準の写し）・ADR 0001 の断る条件

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）

## 受け入れ確認

- [ ] ビルドの確かめが CI のどこで行われるか（ubuntu の `check.sh`・macOS の build の段）が ADR 0011 に書かれる
- [ ] 動かす形にしたなら、CI の build の段が緑で動く。飛ばすなら、その理由と代わりの確かめが ADR 0011 にある
- [ ] ADR 0001 の断る条件が弱まっていない（TC-050 が通る）
- [ ] `sh scripts/check.sh` が通る
