# コンポーネント図 — ポートフォリオサイト

- FR: FR-001〜FR-033, FR-035〜FR-039, FR-041（M1。`.ai/mvp.md` の F-01〜F-13 の FR。F と FR-NNN の対応は `.ai/requirements.md`「3. F と FR の対応」）。M2 の FR-034・FR-040 は M2 の印を付けて描く（`.ai/roadmap.md`「1. M の一覧」）
- ADR: 0013, 0014, 0001, 0009
- 確かめた M: M1

ADR 0013 の 6 つの部品と置き場、ADR 0014 の更新の経路（BONUS → 非公開の受け取りの置き場 → マスターの承認 → 公開レポジトリの
作業の枝 → 取り込み → 自動の実行の環境のビルド → 配信）と公開前検証を動かす 3 か所、ADR 0001 の拒否の一覧の受け渡しを描く。太い矢印（`==>`）が公開用データの一方向の
流れ（公開用データ → 公開前検証 → ページの生成 → `dist/` → ビルドの結果の検査 → 配信）。

```mermaid
flowchart LR
    subgraph internal["BONUS の内部（公開しない）"]
        bGen["公開用データの生成<br/>FR-034・M2 で確かめる・G-008"]
        bVerify["公開前検証 検証の 1<br/>tools/verify/ と同じ検査"]
        bList[("本物の拒否の一覧<br/>BONUS の手元")]
    end

    subgraph intake["非公開の受け取りの置き場（非公開。ADR 0014）"]
        iWork["作業の枝 bonus/update-YYYYMMDD-HHMM<br/>変えてよいのは content/ の下だけ"]
        iReq["置き場の取り込みの依頼<br/>マスターが確かめる"]
    end

    subgraph repo["版管理のレポジトリ（公開）"]
        work["作業の枝（同じ名前）<br/>承認したものだけが入る"]
        req["取り込みの依頼"]
        mainBr["主の枝（保護。直接のコミットなし）"]
        subgraph parts["部品 ADR 0013"]
            content[("公開用データ content/<br/>F-02")]
            schema[("スキーマ schema/<br/>F-02")]
            verify["公開前検証 tools/verify/<br/>C1〜C7 とスキーマ F-03"]
            gen["ページの生成<br/>tools/build/・templates/<br/>F-04〜F-09・F-12"]
            assets[("静的ファイル assets/<br/>F-01・F-11")]
            dist[("ビルドの結果 dist/")]
            distCheck["ビルドの結果の検査<br/>tools/verify/ の中 F-13"]
        end
        fake[("偽の拒否の一覧<br/>tests/fixtures/deny-list.fake.txt")]
    end

    subgraph ci["自動の実行の環境"]
        run2["検証の 2 送るたび<br/>scripts/check.sh"]
        run3["検証の 3 取り込みのあと<br/>scripts/build-site.sh"]
        macBuild["macOS の build の段 ADR 0013<br/>scripts/build.sh<br/>偽の一覧で一時の木に build-site.sh を動かし捨てる"]
        secret[("保護した実行の場の秘密の値<br/>本物の拒否の一覧")]
    end

    subgraph pub["公開サイト（静的ホスティング。閲覧のときにサーバー側の処理なし）"]
        host["配信"]
    end

    master(["マスター"])
    viewer(["閲覧者"])

    bGen --> bVerify
    bList -.->|"DENY_LIST_FILE"| bVerify
    bVerify ==>|"通ったときだけ送る。公開の境界を一方向に越える。FR-040・M2"| iWork
    iWork ==> iReq
    master -.->|"置き場で確かめて承認 FR-016・FR-040・M2"| iReq
    iReq ==>|"承認したものを移す（マスター）FR-040・M2"| work
    work ==> req
    master -.->|"承認 FR-040・M2・G-022"| req
    req ==>|"取り込み"| mainBr
    mainBr ==> content

    content ==> verify
    schema -.-> verify
    verify ==>|"通ったデータだけ"| gen
    gen ==> dist
    assets -.->|"そのまま写す"| dist
    dist ==> distCheck
    distCheck ==>|"通った dist/ だけ"| host
    host --- viewer

    req -.->|"移した依頼のたびに動く"| run2
    fake -.->|"DENY_LIST_FILE"| run2
    run2 -.->|"検査とテストを動かす"| verify
    run2 -.->|"通ったあと macOS で"| macBuild
    fake -.->|"DENY_LIST_FILE"| macBuild
    macBuild -.->|"一時の木で検証・生成・検査を動かす。dist/ は作らない"| verify
    mainBr -.->|"取り込みのあとに動く M2"| run3
    secret -.->|"一時のファイルを DENY_LIST_FILE で渡す"| run3
    run3 -.->|"検証・生成・検査を順に動かす"| verify
```

## 読み方

- 公開の境界は「BONUS の内部」の枠の外側の線。越える矢印は、検証の 1 を通った公開用データを非公開の受け取りの置き場の
  作業の枝へ送る 1 本だけで、公開レポジトリ・自動の実行の環境・公開サイトから BONUS の内部へ向かう矢印はない（F-13・ADR 0014）。
  公開レポジトリへ移すのはマスターで、BONUS の矢印は公開レポジトリへ届かない
- 承認の前の更新は非公開の受け取りの置き場にだけある。公開レポジトリに入るのは、マスターが置き場で承認して移したものだけ（OQ-026）
- 公開前検証（`tools/verify/`）は同じ検査を 3 か所で動かす: 検証の 1（BONUS 側・コミットの前・本物の一覧）、
  検証の 2（移した取り込みの依頼のたび・`scripts/check.sh`・偽の一覧）、検証の 3（取り込みのあと・`scripts/build-site.sh`・本物の一覧）（ADR 0014）
- 拒否の一覧はファイルのパスを `DENY_LIST_FILE` で渡す。本物の一覧はレポジトリの外（BONUS の手元と、主の枝への取り込みの
  あとの実行だけが読める保護した実行の場の秘密の値）にあり、レポジトリには偽の一覧だけがある（ADR 0001・0013・0014）。
  公開のための実行で本物の一覧が渡らないか読めなければ、検査を通さず失敗にし、`dist/` を公開に使わない
- 送る用の認証情報が届くのは非公開の受け取りの置き場の作業の枝への送りと取り込みの依頼の作成まで。公開レポジトリ・
  自動の実行の定義・`scripts/`・`tools/` は変えられない（ADR 0014）
- BONUS の送り（FR-040）と、マスターの承認（置き場での取り込み・公開レポジトリへの移し・主の枝への取り込み。FR-040。主の枝の保護）は M2 で確かめる（`.ai/gaps.md`
  G-008・G-022）。M1 で確かめるのは受け取り側（FR-031〜FR-033）まで
- 検証の 3 の実行の設定・保護した実行の場・主の枝の保護・配信・非公開の受け取りの置き場の用意は M2 の作業（ADR 0009・0014、`.ai/gaps.md` G-022）。
  M1 でジョブが作るのは部品と `scripts/check.sh`（検証の 2）まで
- 置き場の名前（`content/`・`schema/`・`tools/`・`templates/`・`assets/`・`scripts/build-site.sh`・`scripts/build.sh`）は ADR 0013 の `[assumed]` で、
  レポジトリにある。`scripts/build.sh` は確かめの入口で、CI の macOS の build の段が動かす（ADR 0013）

## 部品と F と ADR

| 部品 | 置き場 | F | ADR |
|---|---|---|---|
| 公開用データ | `content/` | F-02 | 0013 |
| スキーマ | `schema/` | F-02 | 0013 |
| 公開前検証 | `tools/verify/` | F-03 | 0013・0001・0014 |
| ページの生成 | `tools/build/`・`templates/` | F-04〜F-09・F-12 | 0013 |
| 静的ファイル | `assets/` | F-01・F-11 | 0013 |
| ビルドの結果の検査 | `tools/verify/` の中 | F-13 | 0013 |
| ビルドの確かめ（macOS の build の段） | `scripts/build.sh` | F-13 | 0013 |
| 非公開の受け取りの置き場（作業の枝・取り込みの依頼） | 非公開のレポジトリ（レポジトリの外） | F-10（送りと承認は FR-040・M2・G-008・G-022） | 0014・0009 |
| 作業の枝・取り込みの依頼・主の枝 | 版管理のレポジトリ（公開） | F-10（受け取りの点検は FR-032・M1。移しと取り込みの承認は FR-040・M2・G-008・G-022） | 0014・0009 |
| 検証の 2・検証の 3 | 自動の実行の環境 | F-03・F-10・F-13 | 0014 |
| 配信 | 静的ホスティング（役割の名前） | F-13 | 0013・0014 |

## 図で自分で決めた細部

- 主の枝から `content/` への矢印は「取り込んだ公開用データが部品の入力になる」ことを表し、別の写しの処理を意味しない `[assumed]`
- 検証の 2・3 と macOS の build の段からの点線は、ADR 0013 の入口の台本が動かす先の代表として公開前検証だけに引き、生成と検査への線は省く `[assumed]`
- 静的ファイルは生成を通さず `dist/` に写す線で描く（ADR 0013「そのまま `dist/` に写す」） `[assumed]`
