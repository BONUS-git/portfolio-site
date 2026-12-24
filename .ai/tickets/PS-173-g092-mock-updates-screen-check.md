# PS-173 G-092 モックの updates.html の点検を足す
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-092。モックには `updates.html` を含めて 6 画面ある。しかし `tests/check_design.py` の `MOCK_FILES`（TC-001）は、5 画面と `style.css` しか数えていない。REQ-127 の受け入れ条件は TC-001 が確かめる 5 画面と `style.css`（と TC-074）に言い直し済みなので、REQ-127 は直さない。新しい TC（今ある最後の次の番号）で、6 画面があることを確かめる。6 画面があることは REQ-128 の受け入れ条件にあたるが、REQ-128 は「答えか仕様の見直しを待つ要件」で、`.ai/allocation.md` でもまだ作らない扱いなので、TC の FR の列は FR-001 だけにし、REQ-128 の番号は見直しのあとに足す。TC-001 の文（PS-081。M1 で確かめ済み）とモックの中身は変えない。

## 見直しのあとの部分（新しい G-NNN に移す）

REQ-128 を FR・TC の受け持ちに結ぶ部分（TC の FR の列に REQ-128 を足す）は、このチケットの変更で `.ai/gaps.md` に新しい行 G-094（M2。理由に「要件の漏れ REQ-128」と、見直しのあとに TC の FR の列へ REQ-128 を足すと書く。出どころは REQ-128・G-092・PS-173）を足して移す。

## 範囲

- 変える: `tests/check_design.py`・その点検のテスト（今の `scripts/check.sh` が動かす置き場）・`.ai/tests/test-plan.md` に TC の行（FR の列は FR-001 だけ）・`.ai/roadmap.md` 4.・`.ai/gaps.md` G-092 と新しい行 G-094・`.ai/INDEX.md`
- 変えない: `.ai/mvp.md`・モックのファイル・TC-001 の文・`.ai/allocation.md`（秘書が書く）・`.ai/status.md`・`standards/`

## 受け入れ確認

- [ ] `.ai/tests/test-plan.md` に、6 画面（index・architecture・development・metrics・developer・updates）を確かめる TC の行がある。FR の列は FR-001 だけ（REQ-127・REQ-128 は書かない）で、受け持つチケットが PS-173 である
- [ ] `updates.html` を消すか空にした写しでは、その TC の番号を付けた行が出て失敗する。本物のモックでは通る
- [ ] `.ai/roadmap.md` 4. の表のこのチケットの行に、その TC の番号がある
- [ ] `.ai/gaps.md` に新しい行 G-094（M2。要件の漏れ REQ-128。見直しのあとに TC の FR の列へ REQ-128 を足す。出どころは REQ-128・G-092・PS-173）がある
- [ ] `.ai/gaps.md` G-092 の理由が `残りはない（PS-173）` で始まり、REQ-128 の分は G-094 にあると書く
- [ ] `sh scripts/check.sh` が通る
