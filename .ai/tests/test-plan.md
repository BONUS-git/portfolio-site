# テスト項目書（test-plan）

M1 の FR（`.ai/roadmap.md`「1. M の一覧」の `- M1:` の行。FR-001〜FR-033, FR-035〜FR-039, FR-041）のそれぞれに、TC を 1 つ以上置く。
どの TC も、ネットワークなしで `sh scripts/check.sh` から確かめられる観点だけを書く。FR の中身は `.ai/requirements.md`、
FR を受け持つ層は `.ai/api.md` 4.、段とチケットは `.ai/roadmap.md` 2.・4.。

M2 で足す TC は、FR の列に受け持つ要件の番号（REQ-NNN）も書く。

## 書き方

- 表の列: `TC`・`FR`・`種別`・`確かめること`・`受け持つチケット`。TC の番号は 3 桁で、番号は変えずに足していく
- 種別 `[assumed]`（分け方はこの文書で決めた既定）:
  - `単体`: 1 つの検査・1 つの部品を、一時の入力で通る形と失敗する形に分けて確かめる
  - `結合`: 公開用データ → 公開前検証 → ページの生成 → ビルドの結果の検査の複数の部品をまたいで確かめる
  - `文書`: 文書の見出し・表・参照のファイルの有無を、`scripts/check.sh` の固定の点検で確かめる
  - `部品`: FR の本体ではなく、`scripts/check.sh` の点検やそのテストなど、確かめる部品を確かめる（部品の TC の FR の列は、
    いちばん近い FR を書く）
- テストの名前（関数名・ケース名・出力の行）に `TC-NNN` を入れ、TC とテストが結びつくようにする
- 失敗の確かめは、終了の値と、失敗の行に項目（`C1`〜`C7`・`スキーマ`・`dist`・`生成`）だけが出て、見つけた値が出ないことを見る
  （`.ai/api.md` 3.2）
- 入力の値は、本物と見分けのつく偽の値（`FAKE-`・`example.invalid`・「プロジェクト A」）だけ。拒否の一覧は
  `tests/fixtures/deny-list.fake.txt`（ADR 0001）
- 受け持つチケットの列は `.ai/tickets/` のチケット。そのチケットの受け入れ確認が、TC の番号ごとの項目を持つ

## テスト項目

| TC | FR | 種別 | 確かめること | 受け持つチケット |
|---|---|---|---|---|
| TC-001 | FR-001 | 文書 | `.ai/design/mock/ac-timeline/` に Overview・Development・Metrics・Architecture・Developer の画面のモック（`index.html`・`development.html`・`metrics.html`・`architecture.html`・`developer.html`）と `style.css` があり、`.ai/design/notes.md` と `style.css` にダークテーマの記述がある | PS-081 |
| TC-002 | FR-002 | 文書 | `.ai/design/notes.md` にマスターがモックに合意した記述（「6. 合意した見た目の選択」）があり、`.ai/design/compare.md` の比べの基準がそのモックのパス（`ac-timeline`）である | PS-081 |
| TC-003 | FR-003 | 単体 | `content/` に `overview.json`・`development.json`・`metrics.json`・`architecture.json`・`developer.json`・`updates.json` があり、UTF-8 の JSON として読める。長い本文は `content/text/` の Markdown だけにある | PS-068 |
| TC-004 | FR-004 | 単体 | `schema/<セクション>.schema.json` が 6 つあり、`content/` の各 JSON が対応する型に合う（`sh scripts/check.sh` が確かめる）。`metrics.json` の指標は `id`（`^[a-z][a-z0-9-]*$`）を持ち、`overview.json` は `metric_highlights`（1 件以上）を持つ型である | PS-068 |
| TC-005 | FR-004 | 単体 | 必須の欄がない・型が違う・型にない欄がある一時のデータで、スキーマの検査が失敗する（終了の値が 0 でない）。通る形も同じテストの中で確かめる | PS-068 |
| TC-006 | FR-005 | 単体 | `content/` のサンプルの値が架空だけである: URL のホストは `example.invalid` だけで、プロジェクト名は「プロジェクト A」の形。メールアドレス・実在の人や団体の名前の欄がない。あわせて、私生活（お金・収入・給与・家族・健康・住まい・契約）の語・金額の形・名前の由来の語・絶対パスの形がサンプルの本文（JSON と `content/text/`）にない（固定の点検。点検が偽の文で当たる自己テストつき）（固定の点検） | PS-068 |
| TC-007 | FR-006 | 単体 | `tools/` の Python が、ネットワークと DB の標準ライブラリ（`socket`・`urllib`・`http`・`ssl`・`sqlite3` など）を import せず、読む場所が `content/`・`schema/`・`templates/`・`assets/` だけである（import と開くパスを調べる固定のテスト。標準ライブラリの読み込みとして受けるのは、処理系自身の前置きと、その記号リンクを辿った実体の道だけ）。除外は S-16 の `tools.verify.repo_scan` だけ（確かめの台本 `check.sh` からだけ呼ばれ、レポジトリ全体を読む。ほかの `tools/` のコードから import されないことをテストで確かめる）。`content/text/` の外を指すパス（`..`・絶対パス・URL）はスキーマの検査で断る | PS-069 |
| TC-008 | FR-007 | 単体 | C1: 認証情報の形（API キー・トークン・パスワード・秘密鍵。テストの中で組み立てた偽の値）を混ぜた一時のデータで `python3 -m tools.verify content` が終了の値 1・項目 `C1` で失敗し、サンプルは通る。失敗の行に値が出ない | PS-070 |
| TC-009 | FR-008 | 単体 | C2: メールアドレス・電話番号の形（偽の値）を混ぜると終了の値 1・項目 `C2` で失敗し、サンプルは通る。失敗の行に値が出ない | PS-070 |
| TC-010 | FR-009 | 単体 | C3: `tests/fixtures/deny-list.fake.txt` の語（`FAKE-` で始まる語）を混ぜると終了の値 1・項目 `C3` で失敗し、サンプルは通る。失敗の行に語が出ない | PS-070 |
| TC-011 | FR-009 | 単体 | `DENY_LIST_FILE` の断る条件（`tools.verify content` の入口）: 環境変数がない・空・存在しないパス・ディレクトリ・数える行のない一覧では、公開前検証が終了の値 2 で失敗する。`scripts/check.sh` は外の `DENY_LIST_FILE` を受けず、偽の一覧を自分で渡す。失敗の出力に一覧の行の中身が出ない | PS-070 |
| TC-012 | FR-010 | 単体 | C4: 内部システムの URL・内部のホスト名・プライベートのアドレス・利用者のホームを含む絶対パス（偽の値。`example.invalid` の内部の形を含む）を混ぜると終了の値 1・項目 `C4` で失敗し、サンプルは通る | PS-071 |
| TC-013 | FR-011 | 単体 | C5: 内部チケットの ID の形（偽の `ABC-123` の形）と、チケットの本文を写した形（公開用の要約の欄でない欄で失敗する。補いとして要約の欄でも断る）を混ぜると終了の値 1・項目 `C5` で失敗し、サンプルは通る | PS-071 |
| TC-014 | FR-012 | 単体 | C6: ポート番号つきの接続先・設定ファイルの中身・版の番号つきの内部の構成の形（偽の値）を混ぜると終了の値 1・項目 `C6` で失敗し、サンプルは通る | PS-071 |
| TC-015 | FR-013 | 単体 | C7: Metrics の値に定義・期間・測定区分のどれかがない、または値を持たない区分（未計測・計測中）に値か推移が置かれている、または値・推移の値が有限でない（Infinity・NaN）と、終了の値 1・項目 `C7` で失敗し、サンプルは通る | PS-072・PS-075 |
| TC-016 | FR-014 | 単体 | `python3 -m tools.verify content` がサンプルで終了の値 0、スキーマに合わないデータで終了の値 1・項目 `スキーマ`（`<ファイル>: <欄のパス>: スキーマ` の 1 行）で失敗する。読めない・JSON でない・ない入力も終了の値 1・項目 `スキーマ`。引数の誤り・スキーマの場所がないときは終了の値 2 | PS-069 |
| TC-017 | FR-014 | 単体 | `metrics.json` の `id` の重なり・`overview.json` の `metric_highlights` の重なり・`metrics.json` にない ID を持つ `metric_highlights` で、終了の値 1・項目 `スキーマ` で失敗する（`.ai/api.md` 3.5）。重ならず `metrics.json` にある ID は通る | PS-069 |
| TC-018 | FR-015 | 結合 | C1〜C7 のそれぞれに、失敗するテストと通るテストがテストの名前の `TC-008`〜`TC-015`・`TC-066`・`TC-067`・`TC-068` つきである。`scripts/check.sh` がそれらを動かし、1 つでも落ちると失敗する。ネットワークを使わない。一覧は `tests/verify-tests.tsv`、点検は `tests/check_test_list.py`: 一覧のテストが JUnit にない・落ちた・skip、JUnit の TC-008〜TC-015・TC-066〜TC-068 のテストが一覧にない、skip が 1 件でもある、のどれでも失敗する | PS-072 |
| TC-019 | FR-016 | 文書 | `docs/bonus-update.md` に、マスターが取り込みの依頼の `content/` の差分で確かめる項目（C3 の拒否の一覧にない言い方・C6 の抽象度・C7 の成果の確認と誇張）と、確かめる範囲（すべての更新を、取り込みの承認で確かめる。OQ-005 の決定）の節がある | PS-080 |
| TC-020 | FR-017 | 結合 | 一時の場所へ生成した `index.html` に、概要とコンセプト・稼働と開発の状況・主要な特徴・主要メトリクスの抜粋・各セクションへの導線（Development・Metrics・Architecture・Developer・更新履歴）が、出どころの値から出る（概要・コンセプト・状況・特徴・抜粋の ID は `overview.json`、抜粋の値は `metrics.json`、Developer の入口は `developer.json`、ナビと導線は `templates/site.json`）。`<` を含む値が HTML のエスケープを通して出る | PS-073 |
| TC-021 | FR-018 | 結合 | Overview のメトリクスの抜粋と状況の指標（`status.metrics`）が、`metric_highlights` の ID で `metrics.json` から引いた値・測定区分・注記と同じである。未計測の指標は注記が出る。`metrics.json` の値を変えた一時のデータで、抜粋も同じに変わる | PS-073 |
| TC-022 | FR-019 | 結合 | `scripts/build-site.sh` が版の点検 → 公開前検証 → ページの生成 → ビルドの結果の検査の順に動き、通れば `dist/index.html` を作る。公開前検証を落とす一時のデータ・ビルドの結果の検査を落とす入力・版の不一致・`DENY_LIST_FILE` なしのどれでも終了の値が 0 でなく、`dist/` が残らない | PS-073 |
| TC-023 | FR-019 | 結合 | `scripts/check.sh` が一時の場所にページを生成し、その場所に `python3 -m tools.verify --dist` を動かす。終わったあと `dist/` ができておらず、一時の場所が消えている（失敗したときも） | PS-073 |
| TC-024 | FR-020 | 結合 | `development.html` に、プロジェクトごとの概要・状態・進捗・最近完了した作業・課題と解決・次の予定・公開できる開発履歴が時系列（日付の順）で出る。プロジェクトが 0 件・1 件・複数件の一時のデータで崩れない | PS-074 |
| TC-025 | FR-021 | 単体 | 内部チケットの生データの形（チケットの ID・本文そのままの欄）を足した一時のデータで、`development.json` が C5 かスキーマで失敗し、`development.html` に出ない | PS-074 |
| TC-026 | FR-022 | 結合 | `metrics.html` の各指標に、定義・分母と分子（算出方法）・対象期間・取得元・測定区分（実測・推定・手動入力・未計測・計測中）の札が出る。測定区分が文字の札でも示される。同じ指標が Overview の抜粋と同じ値・区分・注記・期間である。値を変えた一時のデータで `metrics.html` と抜粋が同じに変わる。値は HTML のエスケープを通して出る。推移の SVG は点と表の行が `trend` の件数と同じで、外への読み込みを持たない。推移・制約が 0 件でも空の文が出て崩れない。テストは `tests/test_tc026_metrics_page.py` | PS-075 |
| TC-027 | FR-023 | 結合 | 未計測・計測中の指標は、値の代わりに札の文字と注記が出て、値や推移が出ない（測定上の制約に値の代わりに注記だけを載せる旨の文が出る）。未計測や計測中に値・推移を置いた一時のデータは、`scripts/build-site.sh` が公開前検証 C7 で失敗して `dist/` を残さず、生成だけを動かしても `metrics.html` を作らず失敗する（TC-015 と同じ入口）。テストは `tests/test_tc027_metrics_no_value.py` | PS-075 |
| TC-028 | FR-024 | 結合 | 開発コストの指標が「未計測」の注記だけで、金額が出ない（暫定。OQ-003・G-003）。開発コストに「未計測」以外の区分・値・推移を置いた一時のデータは、生成が失敗して `dist/` を残さない。テストは `tests/test_tc028_development_cost.py` | PS-075 |
| TC-029 | FR-025 | 結合 | `architecture.html` に、システム全体の構成・各コンポーネントの役割・使用技術・自律実行と人の承認の境界・安全設計（権限・サンドボックス・監査ログ）・設計判断と理由が出る。構成図の SVG（横長と縦長の 2 つ）が外への読み込みを持たず、箱の数が「内部 1 ＋公開の側の件数」と同じ。公開の側の箱は 1〜4 件で通り、5 件は生成が `$.flow.public` で失敗する。値は HTML のエスケープを通して出る。`safety.audit_log` がない一時のデータは型の検査で失敗する。箱の題が 10 字、添え書きが 14 字を超える一時のデータも型の検査で失敗する（`$.flow.internal.title`・`$.flow.internal.sub`）。テストは `tests/test_tc029_architecture_page.py` | PS-076 |
| TC-030 | FR-026 | 結合 | C4・C6 の偽の値（内部のホスト名・ポート番号つきの接続先）を `architecture.json` に混ぜると、ビルドが失敗し `dist/` が残らない。サンプルの `architecture.html` に外部の製品名の語（固定の一覧で数える）が出ない。「固定の一覧」は `tools/build/architecture.py` の `ALLOWED_WORDS`（`BONUS`・`CI`・`JSON`・`Markdown`・`SVG` などの一般の語）で、これにない 2 文字以上のラテン文字の語（リンク先の URL は除く）を `foreign_words()` が数える。実在の製品名の一覧は持たず、偽の語（`FAKE-` で始まるもの）が見つかること、偽の語を `architecture.json` の各欄・要約の本文に入れると生成が欄のパスだけで失敗し `dist/` が残らないことで確かめる。テストは `tests/test_tc030_architecture_abstraction.py` | PS-076 |
| TC-031 | FR-027 | 結合 | `developer.html` に、経験年数・経験領域・担当工程・開発経験・技術スタック・推進とリードの経験・強みと関心・BONUS での役割の枠が、架空のサンプルで出る。表示名（ハンドル名。サンプルは架空の「Developer A」）と、連絡先（`https://` のリンク。架空の `https://example.invalid/contact`）の枠が出て、`mailto:`・`tel:` のリンクは出ない（OQ-001・OQ-002 の決定・ADR 0010）。枠は表示名・連絡先・年数・領域の枠と、h2 の 7 つ（BONUS での役割・担当工程・開発経験・推進とリードの経験・技術スタック・強み・関心）。値は HTML のエスケープを通して出る。`interests` がない・`phases[0].years` が文字列の一時のデータは型の検査で失敗する（`$`・`$.phases[0].years`）。テストは `tests/test_tc031_developer_page.py` | PS-077・PS-131 |
| TC-032 | FR-028 | 単体 | `schema/developer.schema.json` が会社名・顧客名・個人名・具体的な案件名の欄を持たず、担当範囲・技術・規模・成果の欄を持つ。型にない欄（会社名の欄）を足した一時のデータで失敗する。型の欄名に `company`・`employer`・`client`・`customer`・`person`・`project`・`case`・`mail`・`phone` を含むものがなく（`name` は頂の表示名の 1 件だけ。`contacts` は頂の連絡先の 1 件だけ）、すべての object が `additionalProperties: false` で、`experience` の 1 件に `scope`・`tech`・`scale`・`result` がすべて必須であることを確かめる。偽の値 `FAKE-会社X` の `company` 欄を頂（`$`）と `experience[0]` に足すと失敗し、値は出ない。テストは `tests/test_tc032_developer_schema.py` | PS-077・PS-131 |
| TC-033 | FR-029 | 結合 | `updates.json` の `at` から、最終更新日時（最も新しい `at`）と `updates.html` の更新履歴（新しい順の全件）と、各ページの「最近の更新」（新しい 5 件）が出る。0 件・5 件未満・6 件以上の一時のデータで確かめ、現在の時刻を読まず、同じ入力から同じ出力になる。同じ `at` はファイルの後ろの記録が先。テストは `tests/test_tc033_updates_history.py` | PS-078 |
| TC-034 | FR-030 | 単体 | `updates.json` の各記録が `verification: passed` を持つ。持たない・`passed` 以外の記録はスキーマで失敗する。`updates.html` の各記録に公開前検証を通った札が出る。生成だけを動かしても `verification` が `passed` でない記録で失敗する。テストは `tests/test_tc034_updates_verification.py` | PS-078 |
| TC-035 | FR-031 | 結合 | 契約に合う架空の更新データを置いた一時の `content/` で、公開前検証 → ページの生成 → 更新履歴への記録まで一続きに通り、`updates.html` に新しい記録が出て最終更新日時が変わる。検証を通らない更新データ（偽の認証情報の形）の一時の `content/` では `scripts/build-site.sh` が失敗し、更新履歴に出ず `dist/` が残らない | PS-080 |
| TC-036 | FR-032 | 単体 | `CHECK_PR_BASE` の点検: 一時のレポジトリで、作業の枝の差分が `content/` の下だけなら通り、`content/` の外を 1 つでも含むと失敗する（出力はファイル名と項目だけ）。`CHECK_PR_BASE` が空・`-` で始まる・存在しない枝で、分かれ目が求められず失敗する | PS-079 |
| TC-037 | FR-032 | 結合 | `CHECK_PR_BASE` がないときは `content/` の外の点検を動かさず、あるときは枝の名前によらず常に動く。`scripts/check.sh` の段の順が、版の点検のあと・公開前検証の前である（版の不一致と `content/` の外の変更が同時なら版の失敗が先、`content/` の外の変更と偽の認証情報が同時なら外の点検の失敗が先） | PS-079 |
| TC-038 | FR-033 | 文書 | `docs/bonus-update.md` があり、置き場（`content/` の下だけ）・形（`schema/` と `content/updates.json` の追記）・検査の動かし方（`DENY_LIST_FILE`・`sh scripts/check.sh`）・作業の枝と取り込みの依頼の節がある。文書の中に実在のホスト名・認証情報・絶対パスがない（TC-046・TC-047 の点検が見る） | PS-080 |
| TC-039 | FR-035 | 文書 | `.ai/design/compare.md` に、全ページ（Overview・Development・Metrics・Architecture・Developer・更新履歴）× PC・スマートフォンの幅の行がちょうど 1 回ずつあり、各行が `.ai/design/shots/` の実在するスクリーンショット（先頭が PNG の印のファイル）を指す（「撮った」が全行 `済み`）。点検は `python3 -m tests.check_design --repo . --require-shots`。`scripts/check.sh` の `--require-shots-once-placed`（TC-065）は、12 枚が置かれた今はこれと同じ点検になる。本物のレポジトリの 12 枚は `tests/test_tc039_compare_rows.py` の `test_tc039_real_repo_all_twelve_shots` が `--require-shots` の形で確かめ、1 枚欠けると失敗することも同じファイルが確かめる（G-059。12 枚は PS-097 のジョブの `shoot` で秘書が撮った） | PS-097 |
| TC-040 | FR-035 | 結合 | 生成した全ページに `<meta name="viewport"` があり、CSS に 3 段の幅の区切り（1080px 以上・640〜1079px・640px 未満）があり、幅 390px で 1 列になる定義がある。`aria-current="page"` と「本文へ」の飛び先が各ページにある | PS-081 |
| TC-041 | FR-036 | 結合 | 生成した全ページに、空でないタイトル・説明・OGP（`og:title`・`og:description`・`og:image`）があり、`og:image` が同じサイトのファイルを指す（同じホストの `https://`・`og:url` のフォルダの下の `.jpg`/`.png`。ファイルの実在の点検も `--dist` でいつも動く（PS-099。ビルドが写した画像がある出力で通り、消す・ディレクトリ・記号リンクで失敗する。偽のバイトの画像の一時の出力でも確かめる。画像は PS-093 で写し済み））。`og:url` は `templates/site.json` の 1 か所の値（暫定は `https://example.invalid/`。G-029）から作られる。1 つ欠いた一時の出力で `--dist` の検査が失敗する | PS-082・PS-099 |
| TC-042 | FR-037 | 単体 | ビルドの結果の検査（`python3 -m tools.verify --dist <場所>`）が、内部のホスト名・プライベートのアドレス・内部 API の URL（偽の接続先）を混ぜた一時の出力で終了の値 1・項目 `dist` で失敗し、サンプルから作った出力は通る（背景の画像 `background.jpg` のある出力も通る）。`DENY_LIST_FILE` を読まない | PS-082・PS-101 |
| TC-043 | FR-037 | 単体 | ビルドの結果の検査が、`<script`・外への読み込み（外の `src`・`href`・`@import`・`url()`）・許さない種類のファイル（HTML・CSS・画像以外・記号リンク）を混ぜた一時の出力で失敗する（外の `<a href>` は通る）。生成した出力はちょうど 8 個（6 ページ・`style.css`・`background.jpg`）で、`content/` の知らないファイルも出力に入らない。内部システムへの着信接続を前提にする設定（受け口・転送の設定。`nginx.conf`・`.htaccess`・`_redirects`・`compose.yml`・`*.ovpn` など）のファイルがレポジトリにないことも、S-16 の固定の点検（`S-16: <パス>: 受け口`）で確かめ、一時のレポジトリに置くと `scripts/check.sh` が落ちる | PS-082・PS-101 |
| TC-044 | FR-038 | 文書 | `.ai/deploy/readiness.md` に継続運用の費用の見込みの節があり、ホスティング・ドメイン・このレポジトリ側の自動の実行の環境のそれぞれの月額（または年額）と前提が書かれている。点検: `tests/check_cost_doc.py`（「費用の見込み」「費用の前提」の節）を `tests/test_tc044_cost_estimate.py` が確かめる | PS-083 |
| TC-045 | FR-039 | 文書 | 費用の見込みが案 A（独自ドメインなし・年 0 円）の前提で書かれ、BONUS 側の更新の処理の費用を入れていない（その旨の 1 行がある）。実在のアカウント・ドメインの名前がない。点検: `tests/check_cost_doc.py` の前提の節と全体の点検を `tests/test_tc045_cost_premise.py` が確かめる | PS-083 |
| TC-046 | FR-007 | 部品 | PS-033 のレポジトリ全体の点検（S-16。`.ai/security.md` 6.）が、`content/` の外の追跡中・未追跡のファイルに認証情報の形（`FAKE-` で始まらない偽の値）を置いた一時のレポジトリで失敗し、置かない形と git が無視するファイルで通る。失敗の出力にファイル名と項目（`S-16: <パス>: C1`）だけがあり、見つけた値がない。ファイルの一覧が 0 件なら終了の値 2 で落ちる（`tests/test_tc046_repo_wide_credentials.py`） | PS-033 |
| TC-047 | FR-010 | 部品 | S-16 が、ユーザー名を含む絶対パスの形（5 つの形・記号リンクの指す先・UTF-8 でないファイルの中）を置いた一時のレポジトリで失敗し（項目 `C4`）、`tests/fixtures/` の偽の値と、当たった範囲の中に語の頭の `FAKE-`・`example.invalid` がある値では失敗しない。範囲の外の `FAKE-` では免れない（`tests/test_tc047_repo_wide_home_paths.py`） | PS-033 |
| TC-048 | FR-009 | 部品 | PS-037 の拒否の一覧の点検（`scripts/check.sh` の S-02）のテスト `tests/check-deny-list.test.sh` が、利用者の git の全体の除外の設定（`core.excludesFile`・既定の `git/ignore`）と `TMPDIR` の置き場によらず、通る形と失敗する形の結果が変わらない。与えた外の設定が本当に効くこと（対照）と、結果が `test-results/tc-048-check-list.xml`（JUnit XML）に書かれることも確かめる | PS-037 |
| TC-049 | FR-015 | 部品 | PS-068 の版の点検が、`.python-version` が `<主>.<副>` の 1 行であることと、動いている `python3` の版がそれと一致することと、`python3` の版を Python のコードを動かす前に比べ、ないか違えば失敗し（一時の `.python-version` で `3.11` を与える）、一致すれば通ることを確かめる（NFR-007・ADR 0013） | PS-068 |
| TC-050 | FR-009 | 結合 | `scripts/build-site.sh` の `DENY_LIST_FILE` の断る条件: 環境変数がない・空・存在しないパス・ディレクトリ・数える行のない一覧のそれぞれで、`scripts/build-site.sh` が終了の値 0 でなく、ページの生成に進まず、`dist/` が残らない。偽の一覧（`tests/fixtures/deny-list.fake.txt`）では公開前検証に渡る。失敗の出力に一覧の行の中身が出ない | PS-073 |
| TC-051 | FR-015 | 部品 | 環境の計画の表の点検（S-17。`.ai/security.md` 6.）が、通る形の `.ai/environment.md` で通り、最後の節が「## マスターが用意するもの」でない・見出しの行が 5 列でない・データの行がない・列が足りない・場所が `ジョブ` か `CI` でない・確かめ方が `<道具> --version` でない・待つチケットの形が違う・`.ai/environment.md` がない、のそれぞれで失敗する（NFR-007。いちばん近い FR を FR-015 とした `[assumed]`） | PS-084 |
| TC-052 | FR-015 | 部品 | S-17 の自己テスト（S-18。`tests/check-environment.test.sh`）が `scripts/check.sh` から動き、`tests/fixtures/environment.*.md` の通る例と落ちる例の結果が、利用者の git の設定によらず変わらない（NFR-007）。`scripts/check.sh` が呼ぶ行があること、外の除外の設定（外の `core.excludesFile`・`XDG_CONFIG_HOME/git/ignore`・`HOME/.config/git/ignore`）を与えて動かし直しても結果が変わらないこと、与えた設定が本当に効くこと（対照）も確かめる。結果は `test-results/tc-051-052-check-environment.xml`（JUnit XML）に書かれる | PS-084 |
| TC-053 | FR-015 | 部品 | Python のテストの台本 `tests/run_tests.py` が、通るテストで終了の値 0、落ちるテストで終了の値 1 になり、結果を JUnit XML に書く（`scripts/check.sh` が `test-results/` に出す）（NFR-007） | PS-068 |
| TC-054 | FR-010 | 部品 | C4 の関数 `tools.verify.rules_c4_c6.find_home_paths`（PS-033 から呼ぶ）が、`content/` の項目でないものを含むどの文字列でも、偽のユーザー名を含む絶対パスの形で当たった範囲 `(開始, 終了)` だけを返し（値は返さない）、URL の経路の中の `home` の段や相対パスのようなきれいな文字列では空を返す（`.ai/api.md` 3.2） | PS-089 |
| TC-055 | FR-007 | 部品 | C1 の関数 `tools.verify.rules.find_credentials`（PS-033 から呼ぶ）が、偽の認証情報の形を含む文字列で当たった範囲 `(開始, 終了)` だけを返し、ふつうの文（`password: 必須` のような値のない形を含む）では空を返す（`.ai/api.md` 3.2） | PS-070 |
| TC-056 | FR-012 | 部品 | 今の `content/`（JSON の文字列・`content/text/`）・テンプレート・CSS が C5・C6 を偽陽性なしで通り、偽のチケット ID と偽の接続先（`db:5432` の形など）は今までどおり断り、公開前検証の入り口（`run_verify`）でも同じになる（`.ai/api.md` 3.2） | PS-090 |
| TC-057 | FR-017 | 部品 | テンプレートの値の埋め込み `tools/build/render.py` が、`Markup` でない値を HTML のエスケープ（引用符も）に通し、足りない値で `KeyError`（生成の失敗）になる。本文の変換 `tools/build/markdown.py` が、見出し・段落・箇条書き・強調・リンクを変換し、生の HTML をエスケープし、`javascript:`・`http:`・`//`・`/`・`..` のリンクを `MarkdownError`（生成の失敗。値は出さない）で断る（S-13。部品の TC は TC-056 を PS-090 が受け持つため TC-057） | PS-073 |
| TC-061 | FR-035 | 部品 | `.ai/design/compare.md` の比べの表の形（TC-039 の部品。撮るまでの点検）: 全ページ × PC・スマートフォンの 12 行がちょうど 1 回ずつあり、各行のモックのパスが実在し、スクリーンショットの列が `shots/<slug>-<pc または sp>.png` の形で、「撮った」が `済み` か `未（G-059）` である。`済み` の行は実在する PNG を指す。行の欠け・重なり・名前の誤り・見出しの列の違い・実在しない `済み` で失敗する（`tests/check_design.py`。`scripts/check.sh` から動く） | PS-081 |
| TC-058 | FR-017 | 結合 | 一時の場所へ生成した `index.html` に、「いまの動き」（タイムライン）とプロジェクトの進捗の panel が `development.json` の決まった欄の値から出る。`<` を含む値が HTML のエスケープを通して出る。「いまの動き」は新しい順の先頭 4 件（同じ日はファイルの順）で、0 件なら空の文を出す（欄は PS-074 で決まった。`.ai/db.md` 3.1。G-056） | PS-092 |
| TC-059 | FR-014 | 単体 | `python3 -m tools.verify content` が、`content/` の直下の知らないファイル・ディレクトリ（`notes.txt`・`extra.json`・`.hidden`・`misc/`）、`content/text/` の下の知らないもの（`notes.txt`・`.hidden.md`・`sub/`）、記号リンク（JSON 本体・本文・`content/text`・`content/`）、名前に制御文字を含むファイルのそれぞれで、終了の値 1・項目 `スキーマ`（`<パス>: $: スキーマ` の行だけ）で失敗し、サンプルは通る。失敗の出力にファイルの中身も `Traceback` も出ない（S-11。R-041。`tools/verify/layout.py`） | PS-095 |
| TC-060 | FR-029 | 単体 | 一時のレポジトリで `CHECK_PR_BASE=main sh scripts/check.sh` を動かすと、`content/updates.json` の末尾への追記（書き直しの空白の違いを含む）・変更なし・分かれ目にファイルがない形は通り、記録の書き換え・並べ替え・削除（途中・末尾・全部）・先頭への追加・ファイルの削除・配列でない（`{}`・壊れた JSON）・記号リンクは、`S-23: content/updates.json: 追記だけ` のちょうど 1 行で失敗する。失敗の出力に記録の中身も `Traceback` も出ない。`CHECK_PR_BASE` がないときは S-23 が動かず、`content/` の外の変更と同時なら S-15 だけが出て、公開前検証（C3）より前に動く（S-23。R-042。`tools/verify/append_only.py`） | PS-096 |
| TC-062 | FR-029 | 部品 | `tools/verify/append_only.py` の `check_append_only` が、ない・ディレクトリ・UTF-8 として読めないパス（分かれ目と今の両方）を `S-23: <パス>: 追記だけ` の 1 行で断り、同じ記録の列どうしは通す（TC-060 の部品。S-23 の「読めない」。`scripts/check.sh` の `git cat-file blob` が失敗したときの分岐は、分かれ目に実在する blob が読めない状態を一時のレポジトリで作れないため、この TC では動かさず、同じ 1 行を出す 1 行の分岐として `scripts/check.sh` に置く） | PS-096 |
| TC-063 | FR-035 | 部品 | 背景の画像（TC-064 の部品。置かれるまでの点検）: `assets/background.jpg` があれば、モックの画像 `.ai/design/mock/master-images/20261211-948c3381-01.jpg` とバイトが同じ。ないときは通す。違うバイト・途中で切れたファイル・記号リンク・ディレクトリ・モックの画像がない、で失敗し、失敗の行にバイトの中身も大きさも出さない（`tests/check_design.py` の `check_background`。`scripts/check.sh` から動く）。比べは `cmp -s` と同じバイトの一致で、記号リンクを断るのは git の中で同じ blob を求めるため `[assumed]` | PS-093 |
| TC-064 | FR-035 | 文書 | `assets/background.jpg` が実在し、モックの画像とバイトが同じ。点検は `python3 -m tests.check_design --repo . --require-background`。本物のレポジトリは `test_tc064_real_repo_background_matches_mock` が `scripts/check.sh`（run_tests）から確かめる（部品の点検は TC-063。G-057）。ないとき・違うときの失敗は `tests/test_tc064_background_required.py` が確かめる | PS-093 |
| TC-065 | FR-035 | 部品 | 12 枚のスクリーンショット（TC-039 の部品。置かれるまでの点検）: `python3 -m tests.check_design --repo . --require-shots-once-placed` は、`.ai/design/shots/<slug>-<pc または sp>.png` の 12 個の名前のどれも置かれていなければ TC-061 と同じ点検（通る）、1 枚でも置かれていれば TC-039 と同じ点検（全行が `済み` で実在する PNG）になる。記号リンクも置かれたものとして数える。1 枚だけ置いて残りが未・置いたのに行が `未`・置いたあとに 1 枚欠ける、で失敗する（`tests/check_design.py` の `shots_placed`。`scripts/check.sh` から動く）。12 枚が置かれた今、check.sh の呼び出しは TC-039 と同じ点検になる（呼び出しの命令は変えない。G-059）`[assumed]` | PS-097 |
| TC-066 | FR-014 | 部品 | スキーマで落ちた JSON の C1〜C6（TC-008・TC-012 の部品）: 1 つの欄がスキーマの上限を超え、同じファイルに C1 の形の偽の値があると、`$.name: スキーマ` と `$.strengths[0]: C1` の両方の行が出る（値は出ない）。C4 の形の値でも `C4` の行が出る。外すものは、読めない JSON・入れ子が深すぎる JSON（深さ 100 超。1500 段でも Python の再帰の上限を超える 200000 段でも `Traceback` が出ず、`$: スキーマ` だけで終了の値が 1）（どちらも `$: スキーマ` だけ）。型にないキーは、キーの名前を欄のパスに出さない（親のパスで出し、キーに C1 の偽の値や改行があっても値も偽の行も出ない）・記号リンク・`layout.py` が断ったファイル（`extra.json: $: スキーマ` だけ）で、C1〜C6 の行・値・`Traceback` が出ない（`tools/verify/__main__.py` の `run()`。`scripts/check.sh` から動く） | PS-110 |
| TC-067 | FR-007 | 部品 | S-16 の名前の扱い（TC-046・TC-047 の部品。`tools/verify/repo_scan.py`）: git の一覧（NUL 区切りのバイト列）に UTF-8 でない名前（`docs/\xff\xfe.md`）を入れ、C1 の形の偽の値のある中身で `S-16: docs/\ufffd\ufffd.md: C1` の 1 行（`\ufffd` は UTF-8 として読めないバイトの置き換えの文字 U+FFFD で、`layout.clean` は `?` にしない）だけが出て終了の値が 1（値は出ない）、ふつうの中身で 0。開く名前は `os.fsdecode` の名前。改行・ESC を含む名前でも失敗の行は 1 行で、名前は `layout.clean` を通る（受け口の行も同じ）。`tests/fixtures/` の下の UTF-8 でない名前は今までどおり数えない。ファイルの仕組みを通さず、`_present` と `_read` を差し替えるので、どの環境でも動き skip は 0 件（`tests/test_tc067_repo_scan_names.py`） | PS-111 |
| TC-068 | FR-041 | 単体 | Developer の連絡先 `contacts`（ADR 0010）: 架空の `https://example.invalid/contact` の 1 件は通る。`url` が `mailto:`・`tel:`・`http:`・`javascript:` で始まる一時のデータはスキーマで失敗する（`$.contacts[0].url`）。`label` にメールの形（偽の `FAKE-` のアドレス）を入れると C2 で失敗する（C2 の規則は変えない）。`contacts` がない・0 件の一時のデータも失敗する（`$`・`$.contacts`）。失敗の出力に値を出さない。テストは `tests/test_tc068_developer_contacts.py` | PS-131 |
| TC-069 | FR-019 | 部品 | ビルドの入口の形（TC-050・TC-070 の部品）: 本物の入口 `scripts/build-site.sh` と確かめの入口 `scripts/build.sh` がどちらも通常のファイル（シンボリックリンクでない）で、確かめの入口が `build-site.sh`・偽の一覧 `tests/fixtures/deny-list.fake.txt`・外の `DENY_LIST_FILE` の `unset` を指す（ADR 0013。テストは `tests/test_tc069_build_entry_name.py`。`scripts/check.sh` から動く） | PS-121・PS-124 |
| TC-070 | FR-019 | 結合 | ビルドの確かめ `scripts/build.sh`（ADR 0013・S-12）を一時の木で、環境を明示して動かす（外の `CI`・`RUNNER_TOOL_CACHE` は引き継がない）。`.python-version` を `3.99`・偽の `python3` を 3.11 にして、`PATH` の偽の `python3.99` を選んで通る。外の `DENY_LIST_FILE` を存在しないパスにしても通り、そのパスは出力に出ない。木の `dist/old.html` がそのまま残り `dist/` が増えない。`RUNNER_TOOL_CACHE` の偽を選んで通り `brew` は呼ばれない。`CI=true` では偽の `brew` が呼ばれて通る。`CI` がなく合う処理系もないときは「版の点検:」で落ち、`brew` は呼ばれず、生成に進まない。テストは `tests/test_tc070_check_build.py`（`scripts/check.sh` から動く）。macOS の `build` の段そのものは push のあとの CI で確かめる | PS-124 |
| TC-071 | FR-034・REQ-038 | 結合 | Development の一覧の範囲（G-006・OQ-006）: 架空のプロジェクト 2 件（`非公開の取り組み（架空の自動化）` の形で名前を伏せた 1 件を含む。`history`・`next` の `project` も同じ名前）の一時のデータが、公開前検証・ページの生成・ビルドの結果の検査を通り、`development.html` に 2 件の名前が出る。`projects`・`history`・`next` のどれに `url` の欄を足してもスキーマで失敗する（スキーマに URL の欄を足さない）。内部のホストの URL を `summary` に書くと C4 で失敗する（`$.projects[1].summary`）。失敗の出力に URL の値を出さない。偽の URL は文字列をつないで組み立てる。テストは `tests/test_tc071_development_projects_scope.py`（`scripts/check.sh` から動く） | PS-134 |
| TC-072 | FR-034・REQ-038 | 単体 | `docs/bonus-update.md` の「集める範囲（Development）」の節（S-22。TC-038 と同じ入口 `tests/check_bonus_doc.py`）: 本物の文書が通る。見出しを消すと「節がない」で、節の必須の語（`OQ-006`・`FR-034`・`名前を伏せ`・`URL`・`G-008`）を 1 つ消すと「がない」で失敗する。テストは `tests/test_tc072_bonus_collect_scope_doc.py`（`scripts/check.sh` から動く） | PS-134 |
| TC-073 | FR-040・FR-033 | 単体 | `docs/bonus-update.md` の「作業の枝と取り込みの依頼」の節（S-22。TC-038 と同じ入口 `tests/check_bonus_doc.py`）が、送り先を非公開の受け取りの置き場とする: 本物の文書が通る。節の必須の語（`非公開の受け取りの置き場`・`ADR 0014`・`OQ-026`）を 1 つ消すと「がない」で失敗する。テストは `tests/test_tc073_private_intake_doc.py`（`scripts/check.sh` から動く） | PS-169 |
| TC-074 | FR-001・REQ-127 | 単体 | モックの点検 S-24（G-018。`scripts/checks/mock-safety.sh`）: 本物のモックと、その写しに相対の `url(`・`href="#main"`・`href="index.html"` を足したものが通り、出力は空。`<script`（大小どちらも）・`on*=`・`javascript:`・外への `src`/`href`（`mailto:` を含む）・`@import`・`url(`（スキーム・`//`・`/`・`data:`・インラインの style）を足すと、終了の値 1 で `S-24: <パス>: <項目>（<行の番号> 行）` が出て、当たった値は出ない。記号リンク・ディレクトリがない・html/css/svg が 1 つもないでも失敗。偽の URL は文字列をつないで組み立てる。テストは `tests/test_tc074_mock_safety.py`（`scripts/check.sh` から動く） | PS-135 |
| TC-075 | FR-009・REQ-101 | 部品 | 検証の走査の土台（G-064。`tools/verify/walk.py`）: `strings` が値とキーを欄のパスつきで返し、ASCII の識別子でない・41 字以上・`hit` に当たるキーは親のパスで出す。`walk` が JSON と本文のファイルを `<ファイル>: <欄のパス>: <項目>` の行にして同じ行を 1 回だけ出し、読めない本文は `unreadable` を渡せばその項目の行、渡さなければ飛ばす。`.` で始まるファイルと `.md` でないファイルは読まない。`texts.py` と `check_c4_c6.py` が `walk.walk` を使う。テストは `tests/test_tc075_verify_walk.py`（`scripts/check.sh` から動く） | PS-155 |

## TC を置かないもの

- M2 の FR（FR-034・FR-040）のうち、手順の文書（TC-071〜TC-073）で確かめるもの以外: BONUS の送り・置き場での承認・公開レポジトリへの移し・
  配信は M2 の外待ち（G-008・G-022）で、マスターが確かめる（`.ai/roadmap.md` 3.）
- 非機能要件（NFR-001〜NFR-015）: 表の FR の列は FR-NNN の形で、NFR を直接は持たない。NFR は、その確かめ方の列が指す FR の TC
  （NFR-001 は TC-046・TC-047・TC-067、NFR-002 は TC-011・TC-048・TC-050、NFR-003〜NFR-005・NFR-013 は TC-042・TC-043、NFR-007 は TC-018・TC-049・TC-051・TC-052・TC-053、
  NFR-008・NFR-009 は TC-039・TC-040、NFR-012 は TC-015・TC-027）が受け持つ。NFR-010・NFR-014 は発行と失効がマスターの作業
- マスターが確かめるもの（`.ai/roadmap.md` の各段の「マスターが確かめるもの」）: 見た目の合意・概要の伝わり方・費用が低コストに
  収まること・公開後の接続の確かめ（M2。G-009）。TC にしない

## マスターの答えで変わる TC

暫定のまま TC を置く。答えで変わる箇所だけを直す。

| G | OQ | TC | 暫定 | 変わる箇所 |
|---|---|---|---|---|
| G-003 | OQ-003 | TC-028 | 金額を載せず「未計測」の注記だけ | 金額の欄（M2） |
| G-029 | OQ-017 | TC-041 | `og:url` は `https://example.invalid/` | OGP の値（`og:url` は M2 のホスティングの契約のあと） |
