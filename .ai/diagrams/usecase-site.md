# ユースケース図 — ポートフォリオサイト

- FR: FR-003〜FR-041, FR-048, FR-049, FR-050（`.ai/mvp.md` の F-02〜F-13 の FR と、M2 の FR-034・FR-040・FR-048〜FR-050。F と FR-NNN の対応は `.ai/requirements.md`「3. F と FR の対応」。F-01（FR-001〜FR-002）は流れに入る前の合意で、図に描かない）。M2 の FR-034・FR-040 は、実際の送りを確かめる M3 の印を付けて描く（`.ai/roadmap.md`「1. M の一覧」・OQ-028）
- ADR: 0019, 0021, 0014, 0017
- 確かめた M: M2

誰が何をするかと、公開用データ → 公開前検証 → ビルド → 公開サイトの一方向（太い矢印）と公開の境界を描く。
もとにするのは、確かめた `.ai/mvp.md` の「中心の体験」と「最初に通す流れ」、M1 の F、モック ac-timeline の 6 画面
（`.ai/design/mock/ac-timeline/`）。

```mermaid
flowchart LR
    viewer(["閲覧者<br/>採用担当者・技術面接の担当者"])
    bonus(["BONUS"])
    master(["マスター"])
    ucResume(["正式な職務経歴書を<br/>応募先ごとに別途出す<br/>サイトにもレポジトリにも置かない FR-050"])

    subgraph internal["BONUS の内部（公開しない）"]
        ucGen(["公開用データを作る<br/>FR-034・M3 で確かめる・G-008"])
        ucV1(["コミットの前に公開前検証を動かす<br/>検証の 1・本物の拒否の一覧"])
    end

    subgraph intake["非公開の受け取りの置き場（ADR 0014）"]
        ucSend(["置き場の作業の枝にコミットし<br/>取り込みを依頼する<br/>送り FR-040・M3・G-008"])
        ucApprove(["置き場で確かめて承認し<br/>公開レポジトリへ移す<br/>FR-016・FR-040・M3 で確かめる・G-022<br/>OQ-005・OQ-026 の決定"])
    end

    subgraph repo["公開のレポジトリと自動の実行の環境"]
        ucReceive(["移した作業の枝を受け取り<br/>主の枝へ取り込む<br/>受け取り FR-031〜FR-033・M1<br/>取り込みの承認 FR-040・M3"])
        data[("公開用データ content/<br/>F-02")]
        verify(["公開前検証 F-03<br/>C1〜C7 とスキーマ"])
        build(["ビルド<br/>ページの生成とビルドの結果の検査"])
    end

    subgraph site["公開サイト（静的配信。内部へつながらない F-13。6 ページだけ・同じナビ FR-049）"]
        ucOverview(["Overview を読む F-04"])
        ucDev(["Development を読む F-05"])
        ucMetrics(["Metrics を読む F-06"])
        ucArch(["Architecture を読む F-07"])
        ucDeveloper(["Developer を読む F-08"])
        ucUpdates(["更新履歴・最終更新日時を見る F-09"])
        ucShare(["共有のリンクから入る F-12"])
        ucDevice(["PC とスマートフォンで読む F-11"])
    end

    bonus --- ucGen
    ucGen --> ucV1
    ucV1 ==>|"公開の境界を一方向に越える"| ucSend
    bonus --- ucSend
    master --- ucApprove
    ucSend --> ucApprove
    ucApprove ==>|"承認したものだけを移す"| ucReceive
    ucReceive ==> data
    master --- ucReceive
    data ==> verify
    verify ==>|"通ったデータだけ"| build
    build ==> ucOverview

    ucOverview --> ucDev
    ucOverview --> ucMetrics
    ucOverview --> ucArch
    ucOverview --> ucDeveloper
    ucOverview --> ucUpdates
    ucOverview -->|"Developer への導線 FR-048"| ucDeveloper
    ucDeveloper -->|"Overview への導線 FR-048"| ucOverview
    ucShare --> ucOverview
    ucShare -->|"Developer も単独で共有できる FR-048"| ucDeveloper
    master --- ucResume
    ucResume -.->|"Developer の一文で案内する FR-050"| ucDeveloper

    viewer --- ucShare
    viewer --- ucOverview
    viewer --- ucDev
    viewer --- ucMetrics
    viewer --- ucArch
    viewer --- ucDeveloper
    viewer --- ucUpdates
    viewer --- ucDevice
```

## 読み方

- 太い矢印（`==>`）が公開用データの一方向の流れ。公開サイトから公開のレポジトリや BONUS の内部へ戻る矢印はない（F-13）
- 公開の境界は「BONUS の内部」の枠の外側の線。越えるのは、BONUS 側の検証の 1 を通った公開用データだけで、
  届く先は非公開の受け取りの置き場まで（ADR 0014）。公開のレポジトリに入るのは、マスターが置き場で承認して移したものだけ
  （OQ-026）
- 「公開用データを作る」（FR-034）と「置き場の作業の枝にコミットする」の送りの側（FR-040）を BONUS が実際に行うのは M3 で確かめる
  （ADR 0021・G-008）。「置き場で承認して移す」「主の枝へ取り込む」（FR-040。主の枝の保護）も M3 で確かめる（G-022）
- M1 で確かめるのは受け取り側（FR-031〜FR-033: 契約・検査・反映・記録・`content/` の外の点検・BONUS 側の手順の文書）までで、
  架空の更新データで確かめる
- 閲覧者の線（`---`）は使う関係で、データの流れではない
- M2 で足したもの: 公開サイトのページは 6 つだけで、どのページも同じナビの 6 項目（FR-049）。Overview と Developer は互いに 1 回の
  クリックで移れ、それぞれ単独で共有できる（FR-048）。正式な職務経歴書はサイトにもレポジトリにも置かず、マスターが応募先ごとに
  別途出し、Developer の一文で案内する（FR-050）。ページの構成の詳細は `.ai/diagrams/flow-m2-site-pages.md`、BONUS の送りと承認の流れは
  `.ai/diagrams/sequence-m2-bonus-send-approve.md`

## ユースケースと F と画面

| ユースケース | F | モックの画面 |
|---|---|---|
| 公開用データを作る | F-10・FR-034（`[外待ち]`・M3・G-008） | なし |
| コミットの前に公開前検証を動かす | F-03・F-10（BONUS 側で動かすのは M3・G-008。動かし方の手順は M1 の FR-033） | なし |
| 置き場の作業の枝にコミットし取り込みを依頼する | F-10（FR-040・`[外待ち]`・M3・G-008） | なし |
| 置き場で確かめて承認し公開レポジトリへ移す | F-10・F-03・FR-016・FR-040（`[外待ち]`・M3・G-022。OQ-005・OQ-026 の決定） | なし |
| 移した作業の枝を受け取り主の枝へ取り込む | F-10（受け取り側は FR-031〜FR-033・M1。取り込みの承認は FR-040・M3・G-022） | なし |
| 公開前検証 | F-03 | なし |
| ビルド | F-04〜F-09・F-12・F-13 | なし |
| Overview を読む | F-04 | `index.html` |
| Development を読む | F-05 | `development.html` |
| Metrics を読む | F-06 | `metrics.html` |
| Architecture を読む | F-07 | `architecture.html` |
| Developer を読む | F-08 | `developer.html` |
| 更新履歴・最終更新日時を見る | F-09 | `updates.html`（と全画面の「最近の更新」） |
| 共有のリンクから入る | F-12・FR-048（Overview と Developer は単独の URL で共有できる） | 各ページの OGP |
| 正式な職務経歴書を応募先ごとに別途出す | F-08・FR-050（マスターの作業。サイトにもレポジトリにも置かない） | `developer.html` の一文 |
| PC とスマートフォンで読む | F-11 | 全画面（3 段の幅。ADR 0019） |

## 図で決めた細部

- Mermaid にユースケース図の専用の形がないので、flowchart で役割を丸い端の節点、ユースケースを丸い節点で描く `[assumed]`
- 閲覧者の入口を Overview と共有のリンクの 2 つにし、各セクションへは Overview の導線から進む形で描く
  （`.ai/mvp.md` F-04 の「各セクションへの導線」） `[assumed]`
- 「ビルド」を 1 つのユースケースにまとめ、ページの生成とビルドの結果の検査の分け方はコンポーネント図
  （`.ai/diagrams/component-site.md`）に任せる `[assumed]`
