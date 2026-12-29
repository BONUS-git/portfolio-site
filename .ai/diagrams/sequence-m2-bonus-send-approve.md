# シーケンス図 — BONUS の送りとマスターの承認（M3 で確かめる）

- FR: FR-034, FR-040, FR-016, FR-030
- 要件: REQ-038, REQ-087, REQ-166, REQ-190, REQ-096, REQ-106, REQ-121, REQ-156, REQ-157, REQ-197
- ADR: 0014, 0021, 0020
- 確かめた M: M2

M3 で BONUS が公開用データを集めて生成し（FR-034）、非公開の受け取りの置き場へ送り、マスターが承認して公開レポジトリへ移し、
主の枝へ取り込んで配信の写しを置き換える（FR-040）一続きを描く。公開レポジトリが受け取ったあとの検証の 2 の中身は
`.ai/diagrams/sequence-m1-update-receive.md`、取り込みのあとのビルドの中身は `.ai/diagrams/sequence-m1-build-view.md` に任せる。
収集・生成と送りの処理はこのレポジトリの外（BONUS 側）にあり、置き場の用意と保護・主の枝の保護の設定はマスターか秘書の作業で、
このレポジトリのジョブは作らない（FR-040・ADR 0021）。

```mermaid
sequenceDiagram
    autonumber
    actor bonus as BONUS（レポジトリの外）
    participant v1 as 検証の 1（BONUS の手元・本物の一覧）
    participant intake as 非公開の受け取りの置き場
    actor master as マスター
    participant work as 作業の枝（公開レポジトリ）
    participant v2 as 検証の 2（scripts/check.sh・偽の一覧）
    participant mainBr as 主の枝（保護）
    participant v3 as 検証の 3（scripts/build-site.sh・本物の一覧）
    participant host as 配信（静的ホスティング）

    bonus->>bonus: 内部のチケット・Git・テスト結果・メトリクスから公開用データを集めて生成する（FR-034）
    bonus->>v1: 公開用データを検証する
    alt 検証の 1 で見つけた
        v1-->>bonus: 失敗の行（見つけた値は出さない）。送らない
    else 通る
        v1-->>bonus: 0
        bonus->>intake: 作業の枝 bonus/update-YYYYMMDD-HHMM に content/ の下だけを変えてコミットし、取り込みの依頼を出す
        Note over bonus,intake: 開いている依頼は 1 つまで（G-031）。送る用の認証情報が届くのはここまで（ADR 0014）
        master->>intake: 置き場で差分を確かめる（FR-016。すべての更新）
        alt 断る
            master-->>intake: 取り込まない（公開レポジトリに入らない）
        else 承認する
            master->>work: 承認したものを同じ名前の作業の枝へ移し、取り込みの依頼を出す
            work->>v2: 移した依頼のたびに動く
            v2->>v2: 検証の 2（中身は受け取りの図）
            alt 検証の 2 が失敗
                v2-->>work: 0 でない終了の値。取り込まない
            else 検証の 2 が通る
                v2-->>work: check: ok
                master->>mainBr: 承認して主の枝へ取り込む（FR-040。主の枝の保護）
                mainBr->>v3: 取り込みのあとに動く（本物の一覧を保護した実行の場の秘密の値から渡す）
                v3->>v3: 公開前検証 → ページの生成 → ビルドの結果の検査
                alt 終了の値が 0 でない
                    v3-->>host: 何も置き換えない（配信の写しは前のまま）
                else 終了の値が 0
                    v3->>host: 配信の写しを丸ごと置き換える
                end
            end
        end
    end
    Note over bonus,host: 更新履歴に「マスター確認済み」の札は出さない（G-068）。確認の事実は承認の記録に残る
```

## 読み方

- 公開の境界を越えるのは、手順 2 の置き場への送り 1 本だけで、BONUS の矢印は公開レポジトリへ届かない（ADR 0014）。公開レポジトリへ
  移すのはマスター
- 検証は 3 か所で同じ検査を動かす: 検証の 1（BONUS・コミットの前・本物の一覧）、検証の 2（移した依頼のたび・偽の一覧）、
  検証の 3（取り込みのあと・本物の一覧）。本物の一覧が渡らないか読めなければ、検証の 3 は失敗にして配信の写しを置き換えない（ADR 0020）
- 更新の記録 `content/updates.json` は追記だけで、送る者が同じコミットに 1 件足す（FR-030）。Metrics の値を更新するときは
  `section: metrics` の記録を足す（FR-058。`.ai/diagrams/flow-m2-development-history.md`）
- BONUS の収集・生成・送りと、置き場・主の枝の保護・配信の設定は、置き場の用意・保護と主の枝の保護は M2、そのほかは M3 の外の作業で、確かめるのは取り込みの承認のときの最初の実際の更新
  （`.ai/gaps.md` G-008・G-022）

## 図で決めた細部

- 配信の置き換えは「検証の 3 が 0 のときだけ」の 1 つの分かれで描き、ホスティングの種類ごとの手順は描かない `[assumed]`
- 断った更新は置き場に残るだけで、公開レポジトリ側の矢印を持たない（OQ-026） `[assumed]`
- 検証の 2 の失敗の分かれは受け取りの図に任せ、この図では「失敗」の 1 つにまとめる `[assumed]`
