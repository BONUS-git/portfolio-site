# 0010 — M1 のシーケンス図の設計のレビュー（2026-12-15・M1）

段階の手順 4 の設計のレビュー（M1 の範囲）。図と作らない図の理由を書いた PS-050 とは別の変更（PS-057）で、M1 の範囲の
設計の文書を読んだ。秘書の評価 0009 の R-032 への対応。指摘は R-033 から続く番号で書き、この変更では直さない。

## 読んだ範囲

- `.ai/diagrams/sequence-m1-build-view.md`（`- FR:`・`- ADR:`・`- 確かめた M:` の行・図・「読み方」・「図で自分で決めた細部」）
- `.ai/diagrams/sequence-m1-update-receive.md`（同じ）
- `.ai/requirements.md` 冒頭の出どころと 1.（FR-001〜FR-040）
- `.ai/adr/` の生きている ADR 0001・0005・0006・0007（状態はすべて `採用`）と、ADR 0002〜0004 の状態の行
  （`置き換え（→ 0005）`・`置き換え（→ 0006）`・`置き換え（→ 0007）`）
- `.ai/architecture.md` 1.・2.（2.1 部品と入口の台本・2.2 データの流れ・2.3 置き場）・3.（技術選定）
- `.ai/async.md` 2.（処理の一覧と共通の決め）・3.1〜3.3
- `.ai/api.md` 3.1〜3.5・4.
- `.ai/db.md` 2.・3.1・3.2
- `.ai/roadmap.md` 1.（M の一覧）・2.（M1 の段）
- `.ai/tickets/PS-050-m1-scope-diagrams.md` の範囲の「作らない」の 2 項目（状態遷移図・ER 図）

## 確かめた結果

| 確かめること | sequence-m1-build-view | sequence-m1-update-receive |
|---|---|---|
| `- FR:` の行の FR が `.ai/requirements.md` にあり、`.ai/roadmap.md` 1. の M1 の行の中にある | すべてある（FR-006〜FR-037 のうちの各 FR。どれも M1 の行の中） | すべてある（FR-015・FR-016・FR-031〜FR-033。どれも M1 の行の中）。M2 の FR-040 は `- FR:` の行に入れず、図の中の矢印と注記にだけ「M2」の印つきで出る |
| `- ADR:` の行の ADR の状態がすべて `採用` で、ADR 0002 がない | 0005・0001。どちらも `採用`。0002 はない | 0007・0006・0001。すべて `採用`。0002 はない |
| 参加者・入口・終了の値が `.ai/architecture.md` 2.・`.ai/async.md` 3. と食い違わない | 参加者（`scripts/build.sh`・`tools.verify`・`tools.build`・`dist/`）・入口（`tools.verify content`・`tools.build content dist`・`tools.verify --dist dist`）・終了の値（0・1・2）と順（版の点検 → 公開前検証 → 生成 → 検査）は合う。ただしビルドの結果の検査の中身が文書どうしでそろわない（R-033） | 参加者（`scripts/check.sh`・`tools.verify`）・`CHECK_PR_BASE` の点検の分かれ・偽の一覧の渡し方は合う。ただし `scripts/check.sh` が動かす段（R-034）・終了の値 2 の分かれ（R-036）・`verification` の記録（R-037）がそろわない |

作らない 2 つの図:

- 状態遷移図: PS-050 の理由（どの処理も途中の状態・キュー・ロック・再開を持たず、終了の値で返るだけ。状態を持つ作業の枝 →
  取り込みの依頼 → 承認は FR-040・M2）は、`.ai/async.md` 2. の共通の決め（途中からの再開・キュー・ロックを持たない。
  結果はコミットと環境変数で決まる）と、2. の表で取り込みのあとの実行が M2 であることに合う。理由は成り立つ
- ER 図: PS-050 の理由のうち「DB サーバーと CMS を持たず、データは種類ごとのファイル」は `.ai/db.md` 2. と合う。一方、
  「セクションの JSON どうしは互いを参照しない」は `.ai/db.md` 2.・3.1 のどこにも書かれておらず、Overview のメトリクスの
  抜粋（FR-017・FR-018）の出どころ次第で崩れうる（R-035）。この前提が決まるまで、理由は文書の裏付けを持たない

## 指摘

### R-033 — ビルドの結果の検査に OGP が入るかが文書でそろわない

- 区別: 中
- 場所: `.ai/diagrams/sequence-m1-build-view.md` の図（ビルドの結果の検査の分かれ）・`.ai/architecture.md` 2.1 の表の
  「ビルドの結果の検査」の行・3. の「ビルドの結果の検査」の行と「SEO・OGP」の行・`.ai/api.md` 4. の FR-036 の行
- 根拠: 図の分かれは「内部への接続先・外への読み込み・スクリプト・OGP の欠け」を検査で見つけるとし、`.ai/architecture.md` 3.
  「SEO・OGP」と `.ai/api.md` 4. の FR-036 も「ビルドの結果の検査で確かめる」と書く。一方、`.ai/architecture.md` 2.1 の
  「ビルドの結果の検査」の行の FR の列に FR-036 がなく、3.「ビルドの結果の検査」の行の確かめる一覧にも OGP（タイトル・説明・
  `og:*`）がない。また 2.1 と 3. は拡張子を `.html`・`.css`・`.jpg`・`.png`・`.svg` に限ると書くが、図の分かれにはファイルの
  種類の検査がない
- 何が: M1-4・M1-7 で `tools/verify/` の `--dist` を作るチケットが、どの文書を正本にするかで、OGP の検査を作るか、
  拡張子の検査を作るかが変わる
- 直し方: `.ai/architecture.md` 2.1 の「ビルドの結果の検査」の行の FR の列に FR-036 を足し、3.「ビルドの結果の検査」の行の
  一覧に「各 HTML に `<title>`・`<meta name="description">`・`og:title`・`og:description`・`og:image`・`og:url` がある」を
  足す。図の分かれの括弧に「許さないファイルの種類」を足す

### R-034 — `scripts/check.sh` が何を動かすかが文書でそろわない

- 区別: 中
- 場所: `.ai/diagrams/sequence-m1-update-receive.md` の図（`check` の段）・`.ai/async.md` 3.3「入力と出力」「冪等性」・
  `.ai/architecture.md` 2.1「入口の台本」・`.ai/roadmap.md` 2. M1-2 の受け入れ条件・`.ai/api.md` 3.2 の入口の表
- 根拠: `.ai/architecture.md` 2.1 は `scripts/check.sh` が「偽の拒否の一覧で上の 3 つ（公開前検証・ページの生成・ビルドの結果の
  検査）を動かし、それぞれのテストと `content/` の外の点検を動かす」とし、`.ai/roadmap.md` M1-2 は「`scripts/check.sh` が
  Python のコードを動かす前に `python3` の版を比べる」とする。一方、図と `.ai/async.md` 3.3 は、`content/` の外の点検・
  公開前検証・テストだけを描き、版の点検・ページの生成・ビルドの結果の検査がない。さらに `.ai/async.md` 3.3 は
  「レポジトリの中には書かない」とし、ページの生成を `dist/` に書くと、この決めと食い違う
- 何が: M1-2〜M1-4 の実装のチケットが、`scripts/check.sh` に版の点検と生成と検査を入れるか、入れるなら出力をどこに書くかを
  文書から決められない
- 直し方 `[assumed]` の案: `scripts/check.sh` の段を「版の点検 → `content/` の外の点検（`CHECK_PR_BASE` があるとき）→
  公開前検証 → `mktemp -d` で作る場所へのページの生成 → その場所への `--dist` の検査 → テスト」の順に決め、
  `.ai/async.md` 3.3・`.ai/api.md` 3.2 の `scripts/check.sh` の行・図をそろえる（生成の先をレポジトリの外の一時の場所に
  すれば、「レポジトリの中に書かない」を崩さない）

### R-035 — Overview のメトリクスの抜粋の出どころが決まっていない

- 区別: 中
- 場所: `.ai/requirements.md` FR-017・FR-018・`.ai/db.md` 2.・3.1・`.ai/api.md` 3.5・`.ai/tickets/PS-050-m1-scope-diagrams.md` の
  「作らない: ER 図」の理由
- 根拠: FR-017・FR-018 は Overview にメトリクスの抜粋（測定区分と未計測の注記つき）を出すとするが、その値を `overview.json`
  に写して持つのか、`metrics.json` の指標を指すのかが、`.ai/db.md`・`.ai/api.md`・`.ai/architecture.md` のどこにもない。
  写すなら同じ値が 2 か所にあり、ずれたときの扱いが要る。指すなら、ER 図を作らない理由の前提（セクションの JSON どうしは
  互いを参照しない）が崩れ、`.ai/api.md` 3.5 の「データ → 生成」の断る条件に、指す先がない場合がない
- 何が: M1-2 のスキーマ（`schema/overview.schema.json`）と M1-4 の生成が、抜粋の形を決められない
- 直し方の案: `overview.json` は抜粋する指標の ID だけを持ち、値と測定区分は `metrics.json` から読む形にする。`.ai/db.md` 2. に
  「セクションの JSON どうしの参照はこの 1 つだけ」と書き、`.ai/api.md` 3.5 の「データ → 生成」の断る条件に
  「`metrics.json` にない指標の ID」を足す。ER 図を作らない理由は、この 1 つの参照を書いたうえで保つ

### R-036 — 受け取りの図に公開前検証の終了の値 2 の分かれがない

- 区別: 軽微
- 場所: `.ai/diagrams/sequence-m1-update-receive.md` の図（`verify` の分かれ）
- 根拠: `.ai/async.md` 3.1 と `.ai/api.md` 3.2 は終了の値を 0・1・2 とし、ビルドの図は 2（使い方の誤り）の分かれを描く。
  受け取りの図は「検証で見つけた（1）」と「通る（0）」の 2 つだけで、偽の一覧が読めないときなどの 2 の分かれがない
- 直し方: 図の `alt` に「使い方の誤り（終了の値 2）→ 0 でない終了の値」の分かれを足す

### R-037 — 受け取りの図に更新の記録の `verification`（FR-030）がない

- 区別: 軽微
- 場所: `.ai/diagrams/sequence-m1-update-receive.md` の `- FR:` の行と図（送る者の矢印）
- 根拠: `.ai/architecture.md` 3.「更新の記録」と `.ai/db.md` 3.2 は、送る者が `updates.json` の 1 件に `verification: passed` を
  書き、検証の 2・3 が独立に同じ検査を動かすとする。図は「updates.json の 1 件を同じコミットに書いて送る」だけで、
  `verification` の欄と FR-030 が出てこない
- 直し方: 送る者の矢印に「`at`・`summary`・`verification: passed`」を足し、`- FR:` の行に FR-030 を足す

### R-038 — `requirements.md` の出どころの ADR の範囲が今の ADR と合わない

- 区別: 軽微
- 場所: `.ai/requirements.md` 冒頭の「出どころ」
- 根拠: 出どころを「ADR 0001〜0005」とし、置き換えた 0002〜0004 を含み、採用の 0006・0007 を含まない。`.ai/architecture.md` 1.・
  `.ai/roadmap.md` の前書きは、採用の 0001・0005・0006・0007 だけに拠る
- 直し方: 出どころを「採用の ADR 0001・0005・0006・0007」に直す

## 持ち越し

指摘はどれも M1 の範囲なので、`.ai/gaps.md` に行を足さない。重大・中（R-033〜R-035）はこの変更では直さず、チケットも
切らない。次の変更で 1 件ずつ扱う。
