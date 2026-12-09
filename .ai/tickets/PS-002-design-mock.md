# PS-002 画面のデザインのモックを 2〜3 案作る
状態: done
種類: 設計の文書

## 目的

F-01（デザインのモックと合意）のため、トップ（Overview）と主な画面のモックを、静的な HTML と CSS で 3 案作る。
配色・レイアウト・情報の優先順位を案ごとに変え、マスターが見比べて選べるようにする。意図と方針と案ごとの違いを
`.ai/design/notes.md` に書く。合意するまで技術の選定と本実装に進まない（`.ai/brief.md` の「7.2 必須プロセス」）。

## 範囲

- 作る: `.ai/tickets/PS-002-design-mock.md`（このチケット）・`.ai/design/notes.md`・
  `.ai/design/mock/signal/`・`.ai/design/mock/ledger/`・`.ai/design/mock/atlas/`
  （各案に `index.html`・`architecture.html`・`development.html`・`metrics.html`・`developer.html`・`updates.html`・`style.css`）
- 変えない: 上のファイル以外のすべて（`.ai/mvp.md`・`.ai/open-questions.md`・`.ai/status.md`・`.ai/README.md`・
  `.ai/brief.md`・`LICENSE`・`CLAUDE.md`・`standards/`・`scripts/`・CI の設定）
- 地図（`.ai/INDEX.md`）と `.ai/gaps.md` は、まだ無く、このチケットでは作らない
- 新しい OQ は立てない。答えを待つ点は、既存の OQ-001〜OQ-004・OQ-006 の暫定に従う

## 依存

- PS-001（MVP の定義。マスターが確かめ済み）
- F-01（`.ai/mvp.md`）

## 受け入れ確認

- [x] `.ai/design/mock/` に案のディレクトリが 3 個（`signal`・`ledger`・`atlas`）あり、それぞれに `index.html` がある
- [x] 各案に `index.html`・`architecture.html`・`development.html`・`metrics.html`・`developer.html`・`updates.html` がそろい、
      すべての画面に、同じ案の中の 6 画面への相対リンクのナビゲーションがある（リンク先はすべて同じディレクトリにある）
- [x] モックに `<script` と `http://`・`https://` が 0 件（`grep -rniE '<script|https?://' .ai/design/mock`）
- [x] モックに `@import`・`<img` が 0 件で、`data:` 以外の `url(` が 0 件
- [x] すべての HTML に viewport の meta があり、各案の CSS に 600px 以下の幅を扱う `@media` がある（幅 390px を含む）
- [x] ダークテーマの案（`signal`）があり、ダークテーマでない案（`ledger`・`atlas`）もある
- [x] `.ai/design/notes.md` に「意図」「情報の優先順位」「配色」「文字」「余白」「レスポンシブの方針」「案ごとの違い」
      「画面と F の対応」「暫定に従った箇所」「マスターが確かめること」「出典」の節があり、「案ごとの違い」に 3 案の小節がある
- [x] 「画面と F の対応」に F-04〜F-09・F-11・F-12・F-01 が書かれている
- [x] Metrics の開発コスト以外の 6 指標に、定義・算出方法・対象期間・取得元・測定区分があり、開発コストは「未計測」の注記だけ（OQ-003 の暫定）
- [x] Developer の表示名は「Developer A」で、連絡先の欄も、会社名・顧客名・個人名・案件名の欄もない（OQ-001・OQ-002 の暫定）
- [x] Architecture の部品と技術は役割と種類の名前だけで、製品名・サービス名がない（OQ-004 の暫定）
- [x] 変えたファイルに、利用者のホームを指す絶対パスが 0 件（`grep -rn -e '/Use''rs/' -e '/ho''me/' .ai/design .ai/tickets/PS-002-design-mock.md`）
- [x] `git status --porcelain` に出るのが、範囲の「作る」のファイルだけ
- [x] `sh scripts/check.sh` が通る
