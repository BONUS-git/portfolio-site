# シーケンス図 — M1 のビルドと閲覧

- FR: FR-006, FR-007〜FR-014, FR-017, FR-018, FR-019, FR-020, FR-022, FR-023, FR-025, FR-027, FR-029, FR-031, FR-036, FR-037, FR-048, FR-049, FR-056, FR-057
- ADR: 0019, 0020
- 確かめた M: M2

M1 の主な流れ（`.ai/mvp.md` の「最初に通す流れ」: 公開用データ → 公開前検証 → ビルド → Overview → 各セクション →
更新履歴・最終更新日時）を、`.ai/roadmap.md` 2. の M1-2〜M1-5・M1-7 の段と、`.ai/async.md` 3.1・3.2
（`.ai/architecture.md` 2.1・2.2）の入口と終了の値で描く。更新の受け取り（M1-6 の F-10）は
`.ai/diagrams/sequence-m1-update-receive.md`。

```mermaid
sequenceDiagram
    autonumber
    actor job as ジョブ（手元とテスト）
    participant build as scripts/build-site.sh
    participant verify as tools.verify
    participant gen as tools.build
    participant dist as dist/
    actor viewer as 閲覧者

    job->>build: DENY_LIST_FILE を渡して動かす（M1 は偽の一覧）
    build->>dist: 始めに空にする
    build->>build: 版の点検（.python-version と python3 の版を比べる）
    alt 版がないか違う
        build->>dist: 消す
        build-->>job: 0 でない終了の値
    else 版が合う
        build->>verify: python3 -m tools.verify content
        verify->>verify: content/ と schema/ と DENY_LIST_FILE の一覧を読む
        verify->>verify: C1〜C7 とスキーマの検査（指標の ID の参照を含む。読むだけ）
        alt 検証で見つけた（終了の値 1）
            verify-->>build: 1 と失敗の行（ファイル・欄のパス・項目だけ）
            build->>dist: 消す
            build-->>job: 0 でない終了の値
        else 使い方の誤り（終了の値 2。引数か一覧が渡らない・読めない）
            verify-->>build: 2 と失敗の行
            build->>dist: 消す
            build-->>job: 0 でない終了の値
        else 通る（終了の値 0）
            verify-->>build: 0
            build->>gen: python3 -m tools.build content dist
            gen->>gen: 公開用データだけを読む（内部の DB と API を読まない）
            gen->>gen: 値を HTML のエスケープを通してテンプレートに埋める
            gen->>gen: 最終更新日時と更新履歴を updates.json の at から作る（現在の時刻を読まない）
            gen->>gen: Overview の抜粋は metrics.json の指標を overview.json の ID で引く
            gen->>dist: 6 ページ（Overview・各セクション・更新履歴）とタイトル・説明・OGP を書く
            gen->>dist: assets/ をそのまま写す
            build->>verify: python3 -m tools.verify --dist dist
            verify->>dist: 読む（一覧は読まない）
            alt ビルドの結果の検査で見つけた（内部への接続先・外への読み込み・スクリプト・許さないファイルの種類・OGP の欠け・ページの構成の崩れ・管理とログインの名前・操作と検索の要素）
                verify-->>build: 0 でない終了の値と失敗の行
                build->>dist: 消す
                build-->>job: 0 でない終了の値
            else 通る
                verify-->>build: 0
                build-->>job: 0（検査を通った dist/ がある）
            end
        end
    end
    Note over job,dist: dist/ を使うのは終了の値が 0 のときだけ。M1 は手元の dist/ で確かめ、配信は M2（G-022）
    viewer->>dist: Overview を開く（index.html）
    dist-->>viewer: 概要・稼働と開発の状況・メトリクスの抜粋・各セクションへの導線・最近の更新
    viewer->>dist: 導線から各セクションへ進む
    dist-->>viewer: Development・Metrics・Architecture・Developer
    viewer->>dist: Overview から Developer へ、Developer から Overview へ本文の導線で 1 回のクリックで移る（FR-048）
    dist-->>viewer: どちらも固有のタイトル・説明・OGP を持つ 6 ページのうちの 1 つ。ナビは全ページ同じ 6 項目（FR-049）
    viewer->>dist: 更新履歴を開く（updates.html）
    dist-->>viewer: 更新の記録と最終更新日時
```

## 読み方

- ビルドの結果の検査は、ページの数と全ページ同じナビ・Overview と Developer の値と導線（FR-048・FR-049。`dist_site.py`）と、
  管理・ログインの名前と HTML・CSS・画像以外のファイルがないこと（FR-056）、操作と検索の要素がないこと（FR-057）も確かめる。
  ページの構成は `.ai/diagrams/flow-m2-site-pages.md`
- 失敗の分かれは 4 つ（版がないか違う・検証で見つけた・使い方の誤り・ビルドの結果の検査で見つけた）で、どれも `dist/` を
  消して 0 でない終了の値で終わる（FR-019・ADR 0019・`.ai/async.md` 3.2）
- 公開前検証は読むだけで、失敗の行に見つけた値と一覧の中身を出さない（`.ai/async.md` 3.1）。拒否の一覧はファイルのパスを
  `DENY_LIST_FILE` で受け取り、M1 のジョブとテストは偽の一覧 `tests/fixtures/deny-list.fake.txt` を渡す（ADR 0020）
- 同じコミットと同じ一覧からは、何度動かしても同じ `dist/` になる（現在の時刻を読まない。`.ai/async.md` 3.2）
- 閲覧者の矢印は、M1 では手元の `dist/` のページを開くことを表す。公開のホスティングでの配信と本物の一覧での実行
  （検証の 3）は M2（G-022）で、この図の外

## 図で決めた細部

- 版の点検は `scripts/build-site.sh` 自身の段として描き、`tools.verify` の外に置く（ADR 0019） `[assumed]`
- 「始めに空にする」と「失敗のときに消す」をどちらも `dist/` への矢印で描き、`trap` で受ける止める合図の分かれは
  省く（`.ai/async.md` 3.2 にある） `[assumed]`
- ページの生成の中の段（データを読む・エスケープ・日時・書く・写す）は、受け持つ FR が見分けられる粒度で自分への矢印に
  分け、テンプレートの部品ごとには分けない `[assumed]`
- 抜粋の ID の参照の点検（`metrics.json` にない ID・ID の重なり）はスキーマの検査の中に描き、別の分かれにしない
  （失敗は「検証で見つけた」に含まれる） `[assumed]`
- 閲覧者の入口は Overview とし、共有のリンクからの入口は `.ai/diagrams/usecase-site.md` に任せる `[assumed]`
