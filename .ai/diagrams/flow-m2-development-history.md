# フロー図 — M2 の Development の履歴の種類と整合

- FR: FR-058, FR-020, FR-021
- 要件: REQ-079, REQ-080, REQ-081, REQ-082, REQ-083, REQ-084, REQ-085, REQ-087, REQ-187
- ADR: 0019, 0014
- 確かめた M: M2

`content/development.json` の履歴の 4 つの種類と札、`resolution` の決まり、`project` の参照、`progress` の整合、`next` の扱い、
内部の形を断る C5・C6、Metrics の更新の記録までを、スキーマと表示と公開前検証の流れで描く（FR-058）。
欄の型は `.ai/db.md` 3.1。値を送る処理は BONUS 側（FR-034・FR-040）。

```mermaid
flowchart LR
    subgraph data["development.json"]
        proj["projects[]<br/>name・status・progress 0〜100"]
        hist["history[]<br/>kind・title・summary・project・日付"]
        next["next[]<br/>project・when 自由な書き方"]
    end

    subgraph kinds["history の 4 つの種類と札"]
        kDone["done 完了 題だけ"]
        kIssue["issue 課題と解決<br/>resolution が必須"]
        kFeat["feature 新機能 題だけ"]
        kInt["intervention 人の判断<br/>題と resolution 人が決めたことの要約<br/>人は役割の名前 マスター"]
    end

    schema["スキーマ 型の検査<br/>kind の値・progress の範囲・知らない status は失敗"]
    refs["参照と整合の検査 tools/verify/refs.py<br/>history と next の project が projects の name と同じ<br/>status が done なら progress は 100<br/>issue に resolution がある"]
    c["公開前検証 C1〜C7<br/>title・summary・resolution の ABC-123 の形や db:5432 の形は C5・C6 で失敗"]
    gen["ページの生成 development.html<br/>日付の新しい順 同じ日はファイルの順<br/>intervention に要約がなければ失敗"]
    card["プロジェクトのカード<br/>次の予定は next の先頭の行"]
    stale["過ぎた予定<br/>終わったら next から消して done の履歴へ<br/>終わっていなければ when を直す<br/>BONUS 側の決まり docs/bonus-update.md"]
    rec["updates.json の記録<br/>Metrics の値を更新するときは section metrics の行を足す<br/>docs/bonus-update.md の決まり"]

    proj --> schema
    hist --> schema
    next --> schema
    hist --> kDone
    hist --> kIssue
    hist --> kFeat
    hist --> kInt
    schema ==> refs
    refs ==> c
    c ==>|"通ったデータだけ"| gen
    kDone -.-> gen
    kIssue -.-> gen
    kFeat -.-> gen
    kInt -.-> gen
    next --> card
    proj --> card
    gen --- card
    stale -.->|"BONUS の送りの前に"| next
    rec -.->|"スキーマと生成が受ける"| schema
```

## 読み方

- 札は、`done` が「完了」・`issue` が「課題と解決」・`feature` が「新機能」・`intervention` が「人の判断」。4 種類とも日付の新しい順で、
  同じ日はファイルの順に並べ、C1〜C7 を通す（FR-058 (1)）
- 失敗は 3 段で分かれる: スキーマ（範囲の外の値・知らない種類・知らない `status`）→ 参照と整合（`project` の名前・`done` の `progress`・
  `issue` の `resolution`）→ 公開前検証 C1〜C7（内部の形）。生成の失敗は `intervention` の要約がないときだけ
- 過ぎた予定の整理は BONUS 側の決まりで、生成では `when` が過ぎたかを確かめない（`when` は自由な書き方のまま。FR-058 (5)）
- 記録を足したかは BONUS 側の送りで、マスターが取り込みの承認のときに確かめる（`.ai/diagrams/sequence-m2-bonus-send-approve.md`）。
  最初の実際の更新が同じ値・同じ文で出ることの確かめは M2（G-008・G-022）

## 図で決めた細部

- スキーマ・参照と整合・C1〜C7 を左から順の 3 段として描くが、実装は 1 回の `python3 -m tools.verify content` の中で動く
  （失敗の行は項目だけ。`.ai/async.md` 3.1） `[assumed]`
- `feature` の札と `intervention` の札の見た目は `.ai/design/notes.md` に任せる `[assumed]`
