# PS-133 G-003 開発コストを金額で公開する（OQ-003 の決定）
状態: done
M: M2
種類: マスターの答えの反映
担当: ジョブ
親: なし
依存: PS-177

## 目的

`.ai/gaps.md` G-003。OQ-003 の決定（2026-12-25）: 開発コストは金額（月ごとの合計。単位は円で 100 円単位の 0 以上の整数）で公開する。
含める費用は開発に使った AI の利用料・ホスティング・ドメイン（答えになく `[assumed]`。ブリーフ 4.4・OQ-007・OQ-009 から）。
月ごとの値を用意する者は BONUS 側の生成（G-100。このチケットの外）。値が届くまでは「未計測」の注記を出す（FR-024・REQ-053）。
文書は決定の変更で直した。コードとテストをこのチケットで直す。

## 範囲

- 変える: `tools/build/metrics.py`（`UNPUBLISHED` を外し、開発コストの金額の決まりにする。決まりを破った欄は、欄のパスだけを出して
  断り、値は出さない。`.ai/api.md` 3.2）
- 変える: `content/metrics.json`（開発コストの定義（含める費用: 開発に使った AI の利用料・ホスティング・ドメイン。BONUS 側の更新の処理の費用と人の作業は入れない）・算出方法・取得元（請求の記録）を決定の言葉に書き直す。区分は `not-measured` のまま。サンプルは架空。架空の金額はテストの一時の content に置く（TC-006 が content の「数字 + 円」を断るため））
- 変える: `tests/test_tc028_development_cost.py`（`.ai/tests/test-plan.md` の TC-028 の文に合わせる。Overview の抜粋（`index.html`）も確かめる）
- 変える: `.ai/roadmap.md` 4. の表のこのチケットの行（TC は TC-028）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] 開発コストの `value` が 100 円単位の 0 以上の整数・`unit` が `円`・区分が `measured`・`estimated` のとき、`metrics.html` に金額が出る（TC-028）
- [x] 区分が `not-measured` のとき、値の代わりに「未計測」の注記が出る（TC-028）
- [x] 100 円単位でない・負・小数・`unit` が `円` でない・`trend` を持つ・区分が `manual`・`in-progress` のとき、生成が欄のパスだけで断り、値を出さず、`dist/` を残さない（TC-028）
- [x] 区分が measured・estimated のとき、metrics.html の <details> に含める費用の定義が出て、取得元（請求の記録）も出る（TC-028）
- [x] Overview の抜粋が metrics.html と同じ値・測定区分・注記を出す（not-measured では同じ「未計測」の注記。TC-028）
- [x] `.ai/gaps.md` G-003 の理由の頭に `残りはない（PS-133）` がある
- [x] `sh scripts/check.sh` が通る
