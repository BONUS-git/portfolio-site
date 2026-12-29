# フロー図 — M2 のページの構成と共有

- FR: FR-048, FR-049, FR-050, FR-036
- 要件: REQ-004, REQ-015, REQ-076
- ADR: 0019, 0017
- 確かめた M: M2

公開サイトのページが 6 つだけで、どのページも同じナビゲーションを持ち、Overview（BONUS 単体の紹介）と Developer（転職用の紹介）が
別の URL で単独に共有でき、互いに 1 回のクリックで移れることを描く。職務経歴書は置かず、Developer の一文で案内する。
ページの構成は `tools/verify/dist_site.py`（TC-076・TC-077）が確かめる。ビルドの結果に職務経歴書がないことと、一文・連絡先のリンクがあることは `tools/verify/dist_personal.py`（TC-081）が確かめる。

```mermaid
flowchart LR
    viewer(["閲覧者"])
    master(["マスター"])

    subgraph site["公開サイト（6 ページだけ。同じナビの 6 項目 FR-049）"]
        ov["Overview index.html<br/>固有のタイトル・説明・OGP FR-048・FR-036"]
        arch["Architecture architecture.html"]
        dev["Development development.html"]
        met["Metrics metrics.html"]
        dvl["Developer developer.html<br/>固有のタイトル・説明・OGP FR-048・FR-036"]
        upd["更新履歴 updates.html"]
        note["一文: 正式な職務経歴書は応募先ごとに別途お渡しします<br/>連絡先の https のリンク FR-050・FR-041"]
    end

    subgraph none["置かないもの（FR-049・FR-050）"]
        nope["フォーム・ログイン・スクリプト・記事やブログ<br/>管理画面・内部データの閲覧や検索<br/>職務経歴書のファイル"]
    end

    check["ビルドの結果の検査 dist_site.py<br/>ページの数・ナビの項目・フォームとスクリプトのなさ<br/>Overview と Developer の値が固有・本文のリンクがそろう"]
    dcv["dist_personal.py<br/>職務経歴書の名前のファイルがない・Developer の一文と連絡先の https のリンクがある<br/>TC-081"]
    s27["レポジトリのファイルの名前の点検 S-27<br/>職務経歴書の名前のファイルがない"]

    viewer -->|"共有の URL から入る"| ov
    viewer -->|"共有の URL から入る"| dvl
    ov -->|"Developer への導線（本文）1 回のクリック"| dvl
    dvl -->|"Overview への導線（本文）1 回のクリック"| ov
    dvl -->|"BONUS での役割から"| arch
    dvl -->|"BONUS での役割から"| dev
    ov --> arch
    ov --> dev
    ov --> met
    ov --> upd
    dvl --- note
    note -.->|"職務経歴書は別途 マスターの作業"| master

    check -.->|"確かめる"| site
    check -.->|"フォームとスクリプトのなさを確かめる"| none
    dcv -.->|"職務経歴書がないことを確かめる"| none
    dcv -.->|"一文とリンクがあることを確かめる"| note
    s27 -.->|"レポジトリに置かないことを確かめる"| none
```

## 読み方

- ページごとに 1 つの URL と固有のタイトル・説明・OGP を持つ。表示の切り替えではない。`og:image` は全ページ共通の背景の画像でよい
  （OQ-008 の決定。FR-048）
- Overview と Developer の導線は本文（`<main>`）に置く。どちらのページからももう一方へ 1 回のクリックで移れる（FR-048）
- 正式な職務経歴書はレポジトリにもサイトにも置かず、マスターが応募先ごとに別途出す（FR-050）。レポジトリ側は S-27（ファイルの名前の点検）が確かめる。
  ビルドの結果側は `dist_personal.py`（TC-081）が確かめる（名前の規則は S-27 と同じ `is_resume_name`）
- 共有したときの見え方の確かめは公開のあと（G-009）で、この図の外

## 図で決めた細部

- 導線の矢印は、ナビ（全ページ共通の 6 項目）と本文の導線を分けず、本文の導線だけを描く（ナビは枠の題に書く） `[assumed]`
- Overview から各セクションへの導線は 1 つの扇で描き、各ページの中の構成は `.ai/diagrams/usecase-site.md` に任せる `[assumed]`
