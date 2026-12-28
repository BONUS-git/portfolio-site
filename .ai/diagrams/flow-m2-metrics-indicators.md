# フロー図 — M2 の Metrics の指標と値の出どころ

- FR: FR-042, FR-043, FR-044, FR-045, FR-046, FR-047
- 要件: REQ-047, REQ-048, REQ-049, REQ-050, REQ-051, REQ-052
- ADR: 0019, 0014
- 確かめた M: M2

M2 で Metrics に足す指標（自律実行率・自律完了率・人の介入の回数と密度・人の承認の回数・テスト結果・不具合・開発時間と AI 実行時間）が、
指標の ID → 5 つの欄と測定区分 → 公開前検証 C7 → Metrics のカードと `<details>` の順に流れることと、値の出どころ（BONUS が送る）を描く。
欄の型は `.ai/db.md` 3.1、FR-022 の 5 つの欄は定義・算出方法・期間・取得元・測定区分。

```mermaid
flowchart LR
    subgraph src["値の出どころ（BONUS 側。FR-034・FR-040）"]
        sAuto["BONUS の実行の記録"]
        sTest["テストの実行の記録<br/>このサイトは scripts/check.sh の結果"]
        sTicket["内部チケットの集計<br/>ID と本文は載せない"]
        sJob["ジョブの実行の記録"]
        sManual["マスターの手動入力<br/>開発時間"]
    end

    subgraph ids["metrics.json の指標（FR-022 の 5 つの欄と測定区分）"]
        mExec["autonomous-execution-rate 自律実行率 FR-042<br/>着手から実行まで人の指示を足さずに進めた割合"]
        mComp["autonomous-completion-rate 自律完了率 FR-043<br/>人の手直しや差し戻しなしに検証を通って完了した割合<br/>公開の前の承認は除く"]
        mInt["intervention-count と intervention-density FR-044<br/>同じ期間。公開の前の承認は数えない"]
        mApp["approval-count 人の承認の回数 FR-044<br/>別の指標として並べる"]
        mTest["test-pass-rate FR-045 実測"]
        mBug["不具合の件数・修正した件数・未修正の件数 FR-046"]
        mTime["開発時間 手動入力 と AI 実行時間 実測 FR-047"]
    end

    c7["公開前検証 C7<br/>定義・期間・測定区分・未計測と計測中の値<br/>介入の回数と密度の期間が同じ FR-044<br/>C5 チケットの ID が入らない FR-046"]
    card["Metrics の指標のカード metrics.html<br/>値か注記・測定区分の札<br/>定義・取得元・注記は details に折りたたむ"]
    ov["Overview の抜粋<br/>overview.json の ID で引く"]
    dev["Development の課題と解決 kind issue<br/>不具合の中身は要約だけ FR-046"]

    sAuto --> mExec
    sAuto --> mComp
    sAuto --> mInt
    sAuto --> mApp
    sTest --> mTest
    sTicket --> mBug
    sJob --> mTime
    sManual --> mTime

    mExec ==> c7
    mComp ==> c7
    mInt ==> c7
    mApp ==> c7
    mTest ==> c7
    mBug ==> c7
    mTime ==> c7
    c7 ==>|"通ったデータだけ"| card
    card -.-> ov
    mBug -.->|"個々の不具合は要約で"| dev
```

## 読み方

- 値が計測の前の指標は、測定区分を `not-measured` か `in-progress` にして注記だけを出し、架空のサンプルの値を本番に残さない（FR-023）。
  期間内にテストの実行の記録がなければ「計測中」の注記を出し、値は置かない（FR-045）。開発時間を記録していない期間は「未計測」（FR-047）
- 自律実行率と自律完了率は別の指標で、定義の文で区別できる。表示名は「自律実行率」で、「完了」の語を含めない（FR-042・FR-043）
- 取り込みの承認（OQ-005 の決定）は公開の前に 1 回入るので、自律完了率の分子の条件にも、人の介入の回数にも数えない（FR-043・FR-044）
- 値は BONUS が送る。ジョブが作るのは型・サンプル・C7・表示で、マスターが確かめるのは公開する定義の意味と数え方（FR-016）。
  手動入力の開発時間はマスターの作業で、値が届くのは M2 の本物の送りから（FR-047）
- 指標を更新するときは `content/updates.json` に `section: metrics` の記録を足す（FR-058。
  `.ai/diagrams/flow-m2-development-history.md`）

## 図で決めた細部

- 不具合の 3 つの指標と開発時間・AI 実行時間は、指標の ID を図に書かず、役割の名前で 1 つの節点にまとめる（ID は `content/metrics.json` が持つ） `[assumed]`
- 測定区分の札は、実測・手動入力・未計測・計測中を 1 つの欄の値として描き、札ごとの見た目は `.ai/design/notes.md` に任せる `[assumed]`
