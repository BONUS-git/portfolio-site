# シーケンス図 — M1 の更新の受け取り

- FR: FR-015, FR-016, FR-029, FR-030, FR-031, FR-032, FR-033, FR-037, FR-040, FR-056
- ADR: 0014, 0021, 0020, 0019
- 確かめた M: M2

M1-6 の F-10 の受け取り側（FR-031〜FR-033。`.ai/roadmap.md` 2.）を、ADR 0014 の更新の経路のうち公開レポジトリが受け取る側と `.ai/async.md` 3.3
（移した取り込みの依頼のたびの実行。検証の 2）で描く。非公開の受け取りの置き場での確認と移しは、受け取りの前の段で、M3 で確かめる。`scripts/check.sh` の段（版の点検・ページの生成・ビルドの結果の検査を含む）は
`.ai/async.md` 3.3 と同じ順で、版の点検は ADR 0019 による。送る者は M1 ではジョブが作る架空の更新データで、BONUS が実際に送るのは M3
（FR-034・FR-040。ADR 0021・G-008）。受け取ったあとのビルドは `.ai/diagrams/sequence-m1-build-view.md`。

```mermaid
sequenceDiagram
    autonumber
    actor sender as 送る者（M1 はジョブの架空の更新データ。M3 は置き場から移された更新）
    participant work as 作業の枝（公開レポジトリ）
    participant check as scripts/check.sh（検証の 2）
    participant verify as tools.verify
    participant build as tools.build
    actor master as マスター

    sender->>sender: docs/bonus-update.md の手順を読む（置き場・形・コミットの前の検査）
    sender->>work: content/ の変更と updates.json の 1 件（at・section・summary・verification: passed）を同じコミットに書いて送る
    work->>check: 送る（移す）たびに動く（確認の環境と手元）
    check->>check: 版の点検（.python-version と python3 の版を比べる。Python のコードを動かす前）
    alt 版がないか違う
        check-->>sender: 失敗の行と 0 でない終了の値
    end
    alt CHECK_PR_BASE がある（取り込みの依頼。渡す設定は G-030）
        check->>check: CHECK_PR_BASE の値を確かめる（空・- で始まる・枝の名前の形でないものは断る）
        alt 値を断る
            check-->>sender: 失敗の行（項目だけ。値は出さない）と 0 でない終了の値
        end
        check->>work: 取り込み先の枝を refs/remotes/origin/名前 → refs/heads/名前 の順で探し、分かれ目を求める
        alt 枝がない・分かれ目が求められない
            check-->>sender: 失敗の行と 0 でない終了の値
        else content/ の外を変えている（改名は分けて数える）
            check-->>sender: 失敗の行（変えたパスの場所だけ）と 0 でない終了の値
        else content/ の下だけ
            check->>check: 次の検査へ進む
        end
        check->>work: 分かれ目の content/updates.json の記録の列が、今の列の先頭に順も中身も残っているか確かめる（S-23。分かれ目にファイルがなければ通る）
        alt 書き換え・並べ替え・削除・読めない・配列でない・記号リンク
            check-->>sender: 失敗の 1 行（項目だけ。記録の中身は出さない）と 0 でない終了の値
        end
    else CHECK_PR_BASE がない
        check->>check: content/ の外の点検（S-15）と追記だけの点検（S-23）を動かさない
    end
    check->>verify: 偽の一覧を DENY_LIST_FILE に渡して content を確かめる
    verify->>verify: C1〜C7 とスキーマの検査（読むだけ。内部の欄やチケットの ID を混ぜた更新もここで失敗する。FR-056）
    alt 検証で見つけた（終了の値 1）
        verify-->>check: 1 と失敗の行（見つけた値と一覧の中身は出さない）
        check-->>sender: 0 でない終了の値（反映されない）
    else 使い方の誤り（終了の値 2。偽の一覧が渡らない・読めない）
        verify-->>check: 2 と失敗の行（一覧の中身は出さない）
        check-->>sender: 0 でない終了の値（反映されない）
    else 通る（終了の値 0）
        verify-->>check: 0
        check->>check: mktemp -d でレポジトリの外に一時の場所を作る（dist/ は作らない）
        check->>build: content を一時の場所へ生成する
        alt 生成に失敗
            build-->>check: 0 でない終了の値
            check-->>sender: 失敗の行と 0 でない終了の値
        else 生成できた
            build-->>check: 0
            check->>verify: 一時の場所を --dist で確かめる（ビルドの結果の検査。DENY_LIST_FILE は読まない）
            alt 検査で見つけた
                verify-->>check: 1 と失敗の行（見つけた値は出さない）
                check-->>sender: 0 でない終了の値
            else 通る
                verify-->>check: 0
                check->>check: テストを動かす（unittest とシェルのテスト。C1〜C7 の通る形と失敗する形。ネットワークなし）
                check-->>sender: check: ok と終了の値 0
            end
        end
    end
    Note over sender,check: どの失敗でも一時の場所は trap で消す。失敗したら直したコミットを送り直す。前の実行の結果を使わず、送るたびに最初から動く
    master->>work: 取り込みの依頼の content/ の差分を確かめる（FR-016・M1。人の確認で処理を持たない）
    Note over work,master: 承認と主の枝への取り込み・本物の一覧での実行（検証の 3）・配信は M3（FR-040・G-022。送りの図 sequence-m2-bonus-send-approve.md）
    master-->>work: 承認して主の枝に取り込む（FR-040・M3）
```

## 読み方

- 越えてよいのは `content/` の下の変更だけで、外を変えた取り込みの依頼は失敗にする（FR-032・ADR 0014）。点検は
  `CHECK_PR_BASE` があるときに枝の名前によらず動き、分かれ目が求められなければ失敗にする（G-030）
- 公開前検証の結果はコミットと `DENY_LIST_FILE`・`CHECK_PR_BASE` だけで決まり、レポジトリの中に書かない
  （`.ai/async.md` 2.・3.3）。`scripts/check.sh` は偽の一覧 `tests/fixtures/deny-list.fake.txt` を自分で渡す（ADR 0020）
- `scripts/check.sh` の段は、版の点検 → `content/` の外の点検と追記だけの点検 S-23（どちらも `CHECK_PR_BASE` があるとき）→ 公開前検証 → 一時の場所へのページの
  生成 → その場所へのビルドの結果の検査 → テストの順（`.ai/async.md` 3.3・`.ai/architecture.md` 2.1）。生成の先は
  レポジトリの外の一時の場所で、`dist/` を作らず、レポジトリの中に書かない
- 送る者は `content/` の変更と同じコミットで `content/updates.json` に 1 件（`at`・`section`・`summary`・`verification: passed`）を足す（FR-030・`.ai/db.md` 3.2）。`verification` は送る者が書く印で、`scripts/check.sh`（検証の 2）は同じ検査を独立に動かし、印に頼らない（`.ai/architecture.md` 3.「更新の記録」）
- 通った更新データが更新履歴に記録されて表示されるまでの一続き（FR-031）は、`.ai/diagrams/sequence-m1-build-view.md` の
  ビルドの流れで描く。M1 はこの一続きを架空の更新データのテストで確かめる
- マスターが取り込みの依頼の `content/` の差分を確かめること（FR-016）は M1 の FR で、人の確認のため処理を持たない
  （`.ai/api.md`・`.ai/async.md` 2.）。確かめる範囲はすべての更新（OQ-005 の決定）で、M3 では非公開の受け取りの置き場での
  承認（OQ-026）が先になる。承認して主の枝に取り込むこと（FR-040）は M3 で、別の矢印に分けて描く
- BONUS 側の収集と生成（FR-034）・送りと承認（FR-040）・送る用の認証情報は M3 で確かめ、M1 の完了にかけない（ADR 0021）。
  置き場への送りから主の枝への取り込み・検証の 3・配信までの流れは `.ai/diagrams/sequence-m2-bonus-send-approve.md`
- 内部の欄・チケットの ID を混ぜた更新（`updates.json` を含む）は、M3 の送りでも同じ検査で失敗にする（FR-056）

## 図で決めた細部

- 送る者を 1 つの役割にまとめ、M1 のジョブの架空の更新データと M3 の BONUS を同じ線で描く（受け取り側から見て同じ経路の
  ため） `[assumed]`
- 版の点検を最初に描く（ADR 0019 が Python のコードを動かす前と決めている） `[assumed]`
- `content/` の外の点検を公開前検証より先に描く（外を変えた変更は中身を確かめる前に断る） `[assumed]`
- ページの生成とビルドの結果の検査の先を `mktemp -d` の一時の場所にして描く（「レポジトリの中に書かない」と
  「`dist/` を作るのは `scripts/build-site.sh` だけ」を崩さずに、送るたびに生成と検査を確かめるため） `[assumed]`
- マスターの差分の確認（FR-016・M1）と承認（FR-040・M3）を別の矢印にして最後に描き、主の枝・検証の 3・配信の参加者は
  描かない（M1 の範囲の外） `[assumed]`
- `docs/bonus-update.md`（FR-033 の手順の文書）に、図が描く中身（置き場・形・コミットの前の検査）と、作業の枝と取り込みの依頼・
  マスターが確かめる項目と範囲を書く。節と必須の語は `scripts/check.sh` が `tests/check_bonus_doc.py` で確かめる `[assumed]`
