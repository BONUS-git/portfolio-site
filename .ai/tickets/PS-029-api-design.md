# PS-029 API 設計方針を api.md に書き FR を割り当てる
状態: done
M: M1
種類: 設計の文書

## 目的

目標の条件 6 と条件 13 を進める（マスターの指示の言葉のまま）。`.ai/architecture.md` と ADR 0002・0004・0005 を前提に、
API 設計方針を `.ai/api.md` に書く。静的サイトで外に開く API がないことを明記し、責務を データ・生成の処理・
定時・バッチの処理 の層に分けて各層の境界と入出力を書き、FR-001〜FR-040 のすべてに受け持つ層を割り当てる。
設計の段階の `.ai/` の文書だけのチケットなので、同じ変更で切って done にする。

## 範囲

- 作る: `.ai/api.md`（1. 前提・2. 外に開く API・3. 層ごとの責務・4. FR と受け持つ層・5. あとで決めるもの）。
  ADR 0002 は `置き換え（→ 0005）` なので、その決定は ADR 0005 に引き継がれたものとして 0005 を引く
- 変える: 地図 `.ai/INDEX.md`（「設計」に `.ai/api.md` の行、「チケット」に PS-029 の行）
- 変える: `.ai/gaps.md` の末尾に G-031（M2。BONUS 側で送りを始めるきっかけと、作業の枝が重なったときの扱い）を足す。
  既存の行は変えない
- 変える: `.ai/architecture.md` 3. の「拒否の一覧の渡し方」の行。`DENY_LIST_FILE` を必須にする入口（公開前検証の
  `python3 -m tools.verify content` と、それを呼ぶ `scripts/build.sh`・`scripts/check.sh`）と、公開のためでない実行でも
  必須にする `[assumed]` の細部を書き、`.ai/api.md` 3.2 を指す
- 変えない: `.ai/mvp.md`・`.ai/roadmap.md`（承認待ちの PS-026 と重なる）・`.ai/brief.md`・ADR・図・`.ai/requirements.md`・
  `.ai/status.md`
- 食い違い: ADR 0004（公開用 API は作らない）・ADR 0005・`.ai/architecture.md`・図 `.ai/diagrams/component-site.md` と
  照らした。`DENY_LIST_FILE` を公開のためでない実行でも必須にする細部は architecture.md の行と条件が違って読めるので、
  上のとおり同じ変更で architecture.md をそろえる。ほかの `[assumed]` の細部（UTF-8・Markdown のパスの制限・
  `updates.json` の追記だけ・入口 `python3 -m tools.build`・終了の値・時刻を読まない生成・M1 で時刻で動く処理を置かない）は、
  既存の決定を狭めず細かくするものなので、ほかの文書は直さない
- FR-031（M1 の F-10 の受け取り側の一続き）は、M1 で満たす処理が `scripts/build.sh` なので「生成」に割り当てる。
  取り込みのあとの自動の実行（G-022・M2）は定時の処理

## 依存

なし（PS-027 の `.ai/requirements.md` と PS-028 の `.ai/architecture.md` は done）

## 受け入れ確認

- [x] `.ai/api.md` に、層ごとの責務の節がある
- [x] FR-001〜FR-040 の 40 件の番号が、それぞれ表の行として `.ai/api.md` に出てくる
- [x] `.ai/INDEX.md` に `.ai/api.md` の行がある
- [x] `sh scripts/check.sh` が通る

## 備考

- 秘書への問い: 「目標の条件 6・13」が指すものはレポジトリの中で見つけられなかったので、目的には指示の言葉をそのまま書いた
- 地図の「足し方」の決まりに従い、`.ai/INDEX.md` の「チケット」に PS-029 の行も足した
- M1 の外の細部（BONUS 側で送りを始めるきっかけ・作業の枝が重なったときの扱い）は G-031 に置いた
