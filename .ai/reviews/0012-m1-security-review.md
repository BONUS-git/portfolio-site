# 0012 — M1 の実装のセキュリティの見直し（2026-12-16・M1）

PS-094。M1 の実装（公開前検証 `tools/verify/`・ビルド `tools/build/` と `scripts/build.sh`・`scripts/check.sh`・公開用データの契約
`schema/` とサンプル `content/`）を、`.ai/security.md` と ADR 0001（拒否の一覧）・0007（更新はコミット）・0008（静的サイトの生成）
に照らして見直した。指摘は R-041 から続く番号で書く。コード・テスト・`scripts/` はこの変更では直さない。

## 読んだ範囲

- `.ai/security.md` 1.〜6.（項目ごとの表の行はここから取る）
- `.ai/adr/0001`・`0007`・`0008`
- `tools/verify/`（`__main__.py`・`schema.py`・`refs.py`・`texts.py`・`check_c4_c6.py`・`check_c7.py`・`dist.py`・`repo_scan.py`・
  `rules.py`・`rules_c4_c6.py`・`words.py`）と `tools/build/` の入口・`markdown.py`・`render.py`
- `scripts/check.sh`・`scripts/build.sh`・`scripts/check-python-version.sh`。`scripts/prepare.sh` は見直しの時点でレポジトリにない
  （秘書が検証の前に動かす台本で、このレポジトリの対象に入っていない）
- `.ai/tests/test-plan.md` の TC と `tests/` のテストの名前
- `.ai/gaps.md`（G-008・G-013・G-022・G-030・G-032・G-037・G-038）と、承認の待ちでない `.ai/tickets/` の PS-082

## 項目ごとの表

「実装の箇所」は相対パス。守りがないときは「なし」。「TC」はそれを確かめるテストの TC。「指摘・受け持つもの」は、守りやテストが
足りない項目の指摘（R-NNN）か、すでに受け持つチケット・gaps の行。

### 1.〜5.（守るもの・個人情報・認証と権限・秘密の値・モデレーション）

| 項目（`.ai/security.md`） | 実装の箇所 | TC | 指摘・受け持つもの |
|---|---|---|---|
| 1. 公開用データに載せてはいけない値を入れない（C1〜C7） | `tools/verify/rules.py`・`tools/verify/rules_c4_c6.py`・`tools/verify/texts.py`・`tools/verify/check_c4_c6.py`・`tools/verify/check_c7.py` | TC-008〜TC-015・TC-018 | `content/` の下の知らないファイルは検査の外（R-041 → PS-095） |
| 1. 更新の記録 `content/updates.json` は追記だけで書き換えない | なし | なし | R-042 → PS-096 |
| 1. スキーマは知らない欄を通さない | `tools/verify/schema.py`・`schema/*.schema.json` | TC-004・TC-005・TC-016・TC-032 | なし（守りとテストがある） |
| 1. テンプレート・静的ファイルに内部の接続先・外への読み込み・スクリプトを入れない | `tools/verify/dist.py`（生成物がそろうことだけ） | TC-023 | 残りは PS-082（TC-041〜TC-043） |
| 1. ビルドの結果は検査を通ったものだけを使う | `scripts/build.sh`・`scripts/check.sh` の ④⑤ | TC-022・TC-023 | なし |
| 1. 本物の拒否の一覧をレポジトリに入れない・ログに出さない | `scripts/check.sh`（S-01・S-02）・`tools/verify/words.py` | TC-010・TC-011・TC-048 | 本物の受け渡しは G-013・G-022 |
| 1. テストの偽の値は `FAKE-`・`example.invalid` だけ | `scripts/check.sh`（S-16）・`tests/test_tc006_fictitious.py` | TC-006・TC-046・TC-047 | なし |
| 1. 送る用の認証情報をレポジトリに置かない | `scripts/check.sh`（S-16 の C1） | TC-046 | 発行と失効は G-008 |
| 1. 版管理の履歴に入ったときの扱い | なし（入れる前の関門だけ） | なし | G-032（M2） |
| 2. 本物の一覧はレポジトリの外・偽の一覧だけを置く | `tests/fixtures/deny-list.fake.txt`・`scripts/check.sh` | TC-048 | なし |
| 2. 失敗のときも見つけた値を出さない | `tools/verify/__main__.py`・`tools/verify/repo_scan.py`・`tools/build/__main__.py` | TC-008〜TC-011・TC-046・TC-047 | 想定外の例外のとき traceback が出る（R-045 → G-058） |
| 2. 型で入る場所をなくす（会社名・顧客名などの欄がない） | `schema/developer.schema.json` | TC-032 | なし |
| 2. `content/` の外の固定の点検（S-01・S-16） | `scripts/check.sh`・`tools/verify/repo_scan.py` | TC-046・TC-047 | S-16 は C1・C4 だけ。`content/` の外の個人情報・拒否の一覧の語は秘書の見直し（`.ai/security.md` 6.） |
| 3. 閲覧者の認証・書き込みの受け口がない（静的配信・スクリプトなし） | `tools/build/`（テンプレートの生成だけ） | TC-007・TC-043 | `<script` の検査は PS-082 |
| 3. BONUS は `content/` の下だけを変える（S-15） | `scripts/check.sh` の ② | TC-036・TC-037 | 渡す設定は G-030 |
| 3. `CHECK_PR_BASE` の断る条件（空・`-` で始まる・枝の名前の形でない・枝がない） | `scripts/check.sh` の ② | TC-036・TC-037 | なし |
| 4. 秘密の値は名前だけを書き、値をレポジトリに置かない | `scripts/check.sh`（S-16） | TC-046 | なし |
| 4. `DENY_LIST_FILE` が渡らない・読めないときは終了の値 2 | `tools/verify/words.py`・`tools/verify/__main__.py`・`scripts/build.sh` | TC-011・TC-050 | 一時のファイルを誰が消すか（R-044。`.ai/security.md` 4. を直した） |
| 4. 一覧の中身と認証情報の値をログ・ビルドの結果に出さない | `tools/verify/words.py`・`tools/verify/repo_scan.py` | TC-010・TC-011・TC-046 | なし |
| 5. 公開を決めるのは機械の点検とマスターの承認だけ | `scripts/check.sh`・`docs/bonus-update.md` | TC-019・TC-038 | なし |

### 6. 固定の点検（S-01〜S-22）

| 番号 | 実装の箇所 | TC | 指摘・受け持つもの |
|---|---|---|---|
| S-01 | `scripts/check.sh` | TC-048 | なし |
| S-02 | `scripts/check.sh` | TC-048 | なし |
| S-03 | `tests/check-deny-list.test.sh` | TC-048 | なし |
| S-04（C1） | `tools/verify/rules.py` | TC-008・TC-055 | なし |
| S-05（C2） | `tools/verify/rules.py`・`tools/verify/texts.py` | TC-009 | なし |
| S-06（C3） | `tools/verify/texts.py`・`tools/verify/words.py` | TC-010・TC-011 | なし |
| S-07（C4） | `tools/verify/rules_c4_c6.py`・`tools/verify/check_c4_c6.py` | TC-012・TC-054 | なし |
| S-08（C5） | `tools/verify/rules_c4_c6.py`・`tools/verify/check_c4_c6.py` | TC-013・TC-025 | 偽陽性の確かめは PS-090 |
| S-09（C6） | `tools/verify/rules_c4_c6.py`・`tools/verify/check_c4_c6.py` | TC-014・TC-030 | 偽陽性の確かめは PS-090 |
| S-10（C7） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-015・TC-027・TC-028 | なし |
| S-11（スキーマ） | `tools/verify/schema.py`・`tools/verify/refs.py` | TC-005・TC-007・TC-016・TC-017・TC-024 | 知らないファイルと記号リンク（R-041 → PS-095） |
| S-12（`DENY_LIST_FILE`） | `tools/verify/words.py`・`scripts/build.sh` | TC-011・TC-050 | なし |
| S-13（Markdown のリンクとエスケープ） | `tools/build/markdown.py`・`tools/build/render.py` | TC-020・TC-057 | なし |
| S-14（ビルドの結果の検査） | `tools/verify/dist.py`（生成物がそろうことだけ） | TC-023 | 残りは PS-082（TC-041〜TC-043）。`updates.html` を一覧に足した（R-043） |
| S-15 | `scripts/check.sh` | TC-036・TC-037 | 渡す設定と `scripts/` を変える取り込みの依頼は G-030 |
| S-16 | `tools/verify/repo_scan.py`・`scripts/check.sh` | TC-046・TC-047 | なし |
| S-17 | `scripts/check.sh` | TC-051 | なし |
| S-18 | `tests/check-environment.test.sh` | TC-052 | なし |
| S-19 | `scripts/check-python-version.sh` | TC-049 | なし |
| S-20 | `tests/test_tc006_fictitious.py` | TC-006 | なし |
| S-21 | `tools/build/architecture.py` | TC-030 | なし |
| S-22 | `tests/check_bonus_doc.py` | TC-038・TC-019 | なし |

## 指摘

### R-041 — `content/` の知らないファイルと記号リンクが検査にかからない

- 区別: 重大
- 場所: `tools/verify/__main__.py` の `run`・`tools/verify/schema.py`・`tools/verify/refs.py`・`scripts/check.sh` の ③ と S-16
- 根拠: 公開前検証が読むのは `content/` の 6 つの JSON と `content/text/` の下だけ。`content/` の直下などに置いた知らない
  ファイルは、スキーマにも C1〜C7 にもかからない。レポジトリ全体の点検（S-16）が見るのは C1 と C4 だけで、個人情報（C2）・拒否の
  一覧の語（C3）・チケットの ID（C5）・構成の細部（C6）は通る。`content/` は BONUS が変えてよい唯一の場所（S-15 が許す範囲）
  なので、ここが抜け道になる。また `content/*.json` が記号リンクのとき、断らずにたどって読む（`content/text/` の下は
  `texts.py`・`check_c4_c6.py` が記号リンクを扱うが、JSON 本体は同じ扱いでない）
- 何が: 載せてはいけない値を `content/` の知らないファイルに置くと、公開前検証を通ったまま主の枝に入る。履歴に入ると消しても残る
  （`.ai/security.md` 1.・G-032）
- 対応: PS-095（`content/` に置けるのは 6 つの JSON と `content/text/*.md` だけにし、それ以外のファイルと記号リンクを項目
  `スキーマ` で断る。TC-059）

### R-042 — `content/updates.json` が追記だけであることを確かめる守りがない

- 区別: 中
- 場所: `.ai/security.md` 1.（更新の記録の行）・`tools/verify/`・`scripts/check.sh`
- 根拠: 「追記だけで書き換えない」（FR-029・FR-030・`.ai/db.md` 3.2）を確かめる実装もテストもない。`verification: passed` の形
  （TC-034）は確かめるが、過去の記録を書き換えたり消したりしても、形が合えば通る
- 何が: 公開された更新の記録が、あとから黙って書き換えられても止まらない（点検が見るのは今の形だけ）
- 対応: PS-096（`CHECK_PR_BASE` があるとき、分かれ目の `content/updates.json` の記録の列が、今の記録の列の先頭に残っていることを
  S-23 の点検で確かめる。TC-060）

### R-043 — S-14 の生成物の一覧に `updates.html` がない

- 区別: 軽微
- 場所: `.ai/security.md` 6. の S-14 の行
- 根拠: `tools/verify/dist.py` の `REQUIRED` と `.ai/INDEX.md` には `updates.html` があるが、S-14 の一覧にない
- 対応: この変更で `.ai/security.md` の S-14 の行に `updates.html` を足した

### R-044 — 本物の拒否の一覧の一時のファイルを誰が消すかが書かれていない

- 区別: 軽微
- 場所: `.ai/security.md` 4. の `DENY_LIST_FILE` の行
- 根拠: 「実行の終わりにファイルを消す」とあるが、消す者が書かれていない。`scripts/build.sh` は渡されたファイルを消さない
- 対応: この変更で `.ai/security.md` 4. の行に、消すのは一覧を運ぶ自動の実行の定義（G-013・G-022）で、`scripts/build.sh` は消さないことを書いた

### R-045 — 想定外の例外のとき traceback が出て、絶対パスがログに出る

- 区別: 軽微
- 場所: `tools/verify/__main__.py`・`tools/build/__main__.py`
- 根拠: `OSError`・`ValueError` 以外の例外は捕まえず、Python の traceback がそのまま出る。実行の場の絶対パスがログに出るが、
  自動の実行のログも公開されうる（`.ai/security.md` 2.）。入力の値は出ない
- 対応: G-058（向かう M は M2。BONUS が送り始め、実行のログが公開される M2 で入口に想定外の例外を受ける）

## 指摘にしなかったもの

次はすでに受け持つチケットや gaps の行がある。新しい指摘にしない。

- ビルドの結果の検査の残り（スクリプト・外への読み込み・内部の接続先・許さないファイルの種類）: PS-082
- `scripts/` を変える取り込みの依頼が S-15 の段を消せる件・`CHECK_PR_BASE` を渡す設定: G-030
- 送る用の認証情報の発行と失効: G-008
- 本物の拒否の一覧の用意と受け渡し: G-013・G-022
- 載せてはいけない値が履歴に入ったときの扱い: G-032
- `scripts/prepare.sh`: 見直しの時点でレポジトリにない。対象から外した

## 持ち越し

- 重大・中: R-041 → PS-095・R-042 → PS-096（どちらも open。コードに触れる実装はこの変更でしない）
- 軽微: R-043・R-044 はこの変更で `.ai/security.md` を直した。R-045 は G-058
