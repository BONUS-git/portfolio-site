# API 設計方針（api）

M1 のサイトで、処理と責務をどの層に分け、層と層の境界で何を渡すかを書く。範囲は M1 だけで、M1 の外の細部は書かず
`.ai/gaps.md` の行に置く。構成と技術選定の正本は `.ai/architecture.md` と採用の ADR で、この文書はそれを層の責務と
境界の入出力に分け直し、ADR と architecture.md にない細部を `[assumed]` の既定で決める（理由をその場に書く）。
図は `.ai/diagrams/component-site.md`。

## 1. 前提

- `.ai/architecture.md`（2. 構成・3. 技術選定）
- ADR 0019（静的サイトの Python 3.14 構成とビルドの確かめ）。ADR 0002・0005・0008・0011・0012・0013 は `置き換え（→ 0005）`・
  `置き換え（→ 0008）`・`置き換え（→ 0011）`・`置き換え（→ 0012）`・`置き換え（→ 0013）`・`置き換え（→ 0019）` なので、その決定（外の依存のない生成で作る静的サイト）は ADR 0019 に引き継がれたものとして 0019 を引く
- ADR 0014（更新は非公開の置き場で受けて移す。公開用 API は作らない）・ADR 0021（デプロイ前提の外待ちを M3 に向ける）・
  ADR 0020（拒否の一覧はレポジトリの外）
- `.ai/requirements.md`（FR-001〜FR-058・NFR-001〜NFR-015）
- 書き方: 外部のサービスや製品は役割の名前で書く（OQ-004 の決定）。例の値は架空のもの（`example.invalid`・
  `FAKE-` で始まる語）だけを使う

## 2. 外に開く API

外に開く API はない。

- 閲覧の API はない。閲覧は、静的ホスティング（役割の名前）が配る `dist/` のファイル（HTML・CSS・画像）を取ってくる
  だけで、閲覧のときにサーバー側の処理もスクリプトもない（NFR-003・NFR-004・NFR-013・ADR 0019）
- 書き込みの API はない。公開用データの更新は、BONUS が非公開の受け取りの置き場の作業の枝へコミットして取り込みの依頼を出し、
  マスターが承認したものをこのレポジトリの作業の枝へ移すことで行う（ADR 0014。公開用 API は作らない）
- 生成のときも外へ接続しない。DB を持たない（NFR-003・NFR-005・NFR-007）
- そのため、層と層のやり取りは「コマンドの入口（引数・環境変数・終了の値・標準エラー）」と「ファイルの形（置き場と型）」
  だけで、この文書の「API」はこの 2 つを指す

## 3. 層ごとの責務

層は 3 つ（データ・生成の処理・定時・バッチの処理）。4 つめの「画面のみ」は、処理もデータのやり取りも持たないものを
FR の表で指すための区分（3.4）。

### 3.1 データ（レポジトリの中のファイル）

- 責務: 公開用データとその型を、レポジトリの中のファイルとして持つ。データは処理を持たない
- 置き場（`.ai/architecture.md` 2.3）:
  - `content/`: 1 セクション 1 つの JSON（`overview.json`・`development.json`・`metrics.json`・`architecture.json`・
    `developer.json`・`updates.json`）と長い本文の Markdown（`content/text/*.md`）。BONUS（作業の枝）とジョブが変える
  - `schema/`: 公開用データの JSON 1 つに 1 つの型（`schema/<セクション>.schema.json`）
  - `templates/site.json`: サイトの設定（BONUS は変えない）
  - 偽の拒否の一覧 `tests/fixtures/deny-list.fake.txt`（本物はレポジトリの外。ADR 0020）
  - `docs/bonus-update.md`: BONUS 側の手順（置き場・形・検査の動かし方・作業の枝と取り込みの依頼・マスターが確かめる項目と範囲）
- 入力: BONUS のコミット（`content/` の下だけ）と、ジョブの変更
- 出力: 生成の処理（3.2）が読むファイル
- しないこと: 内部 DB・内部 API の写しを置かない（FR-006）。生成物（`dist/`）を置かない
- 決めたこと（G-034。決定。PS-142）: `content/updates.json` の件数には上限を置かない。古い記録も消さず・分けず・別のファイルに移さず、
  末尾への追記だけにする。理由は、更新履歴（FR-029）と検証を通った記録（FR-030）を、あとから変えられない記録として残すため。
  各ページの「最近の更新」は新しい 5 件なので、件数が増えても長くなるのは更新履歴のページだけ
- `[assumed]` の決めごと:
  - 文字の符号は UTF-8。理由: 標準ライブラリの `json` と `pathlib` の既定で読め、BONUS 側も同じ形で書ける
  - セクションをまたぐ参照は 2 つ: `overview.json` の `metric_highlights`（抜粋する指標の ID の配列）と
    `status.metrics`（状況に出す指標の ID の配列）から `metrics.json` の `id` へ。値・測定区分・注記は `metrics.json` から ID で引き、`overview.json` に写さない。
    理由と詳細は `.ai/db.md` 2.
  - `development.json` の中の参照は型で書けないので、`tools/verify/refs.py` が断る: プロジェクトの `name` の重なり・
    `history` と `next` の `project` が `projects` にない名前・`issue`・`intervention` に `resolution` がない／`done`・`feature` に `resolution` がある・
    `status: done` で `progress` が 100 でない（FR-058）・`date` が暦にない日。失敗の行は `development.json: <欄のパス>: スキーマ`（値は出さない）。欄は `.ai/db.md` 3.1
  - JSON から Markdown を指すパスは `content/text/` の中の相対のパスだけを許し、`..`・絶対のパス・URL は断る。
    理由: 生成の処理がレポジトリの外や `content/` の外を読まないようにし、C4（利用者のホームを含む絶対パス）とも合う
  - `content/updates.json` は末尾への追記だけにし、既にある記録を書き換えない。理由: 更新履歴（FR-029）と
    検証を通った記録（FR-030）を、あとから変えられない記録として残す。`scripts/check.sh` の S-23 が、`CHECK_PR_BASE` が
    あるとき、分かれ目の記録の列が今の列の先頭に順も中身もそのまま残っていることを確かめる（TC-060）

### 3.2 生成の処理（Python 標準ライブラリでのビルド）

- 責務: データを検査し、通ったものだけから `dist/` を作り、`dist/` を検査する（ADR 0019・FR-019）
- 置き場: `tools/verify/`・`tools/build/`・`scripts/`
- 入力: 3.1 のファイル・環境変数 `DENY_LIST_FILE`（拒否の一覧のファイルのパス。公開前検証の入口だけが読む）・`CHECK_PR_BASE`（3.3）
- 出力: `dist/`（HTML・CSS・画像だけ）・終了の値・標準エラーの失敗の行
- しないこと: ネットワークへの接続・現在の時刻の読み取り・`content/` への書き込み

入口:

| 入口 | 入力 | 出力 | 区別 |
|---|---|---|---|
| `python3 -m tools.verify content` | `content/`・`schema/`・`DENY_LIST_FILE` | 終了の値・失敗の行 | architecture.md の決定 |
| `python3 -m tools.verify --dist dist` | `--dist` の値の場所（`scripts/build-site.sh` は `dist/`、`scripts/check.sh` は一時の場所）。`DENY_LIST_FILE` は読まない | 終了の値・失敗の行（ページの構成も確かめる: 6 ページのほかの `.html`・`<form`・`<input`・ナビゲーションが全ページ同じ 6 項目でないこと・Overview と Developer の値の重複・本文のリンクの不足。`tools/verify/dist_site.py`。TC-076・TC-077） | architecture.md の決定 |
| `python3 -m tools.build content dist` | `content/`・`templates/`・`assets/`（`DENY_LIST_FILE` は読まない） | 2 つめの引数の場所（`scripts/build-site.sh` は `dist/`、`scripts/check.sh` は一時の場所） | `[assumed]` 公開前検証の入口と同じモジュールの実行の形にそろえる。出力先を引数にして、`scripts/check.sh` が `dist/` を作らずに生成を確かめられるようにする |
| `scripts/build-site.sh` | `content/`・`schema/`・`templates/`・`assets/`・`DENY_LIST_FILE`（`tools.verify content` に渡す） | 検査を通った `dist/`。失敗なら `dist/` を消す | architecture.md の決定 |
| `scripts/check.sh` | `.python-version`・`content/`・`schema/`・`templates/`・`assets/`・テスト（外から `DENY_LIST_FILE` を受けない。自分で `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt` を `tools.verify content` に渡す）。段は ① 版の点検（最初。`scripts/check-python-version.sh`）→ ② `content/` の外の点検（S-15）と `content/updates.json` の追記だけの点検（S-23。`python3 -m tools.verify.append_only <分かれ目の写し> <今のファイル>`。失敗は `S-23: content/updates.json: 追記だけ` の 1 行）（どちらも `CHECK_PR_BASE` があるとき）→ ③ 公開前検証（`python3 -m tools.verify content`。型にない欄・足りない欄は親の欄のパスを出す。C1〜C7 を動かす）→ ④ 一時の場所へのページの生成 → ⑤ その場所への `--dist` の検査（直後にデザインの点検 `python3 -m tests.check_design --repo . --require-shots-once-placed --dist "$tmp/dist"`。`tests/check_design.py`。TC-001・TC-002・TC-061・TC-040・TC-063・TC-065。12 枚が置かれた今、この呼び出しは TC-039 と同じ点検（全行が `済み` で 12 枚が実在）。本物のレポジトリの TC-039 は `tests/test_tc039_compare_rows.py` の `test_tc039_real_repo_all_twelve_shots` も `run_tests` から確かめる。背景の画像は、`assets/background.jpg` があればモックの画像とバイトが同じ（TC-063。ないときは通す）。`--require-background`（TC-064）は、本物のレポジトリを `test_tc064_real_repo_background_matches_mock` が `scripts/check.sh` の `run_tests` から確かめる。固定の点検で `CHECK_SELFTEST=0` でも飛ばさない。失敗は `デザインの点検が失敗した` と、`TC-0NN: <相対パス>: <項目>` の行だけ）→ `scripts/checks/` の点検（6 つ: S-24 モックの点検 `mock-safety.sh`（TC-074。失敗は `S-24: <パス>: <項目>（<行の番号> 行）` の行だけ）・`css-rules.sh`（TC-087）・`spacing-scale.sh`（TC-090）・S-25 `infra-safety.sh`（TC-099）・S-26 `no-control-or-search.sh`（TC-094）・S-27 `no-personal-docs.sh`（TC-106）。そこのファイルを名前の順にすべて、1 つずつ別のプロセスで動かし、1 つでも落ちれば失敗。`CHECK_SELFTEST=0` でも飛ばさない）→ ⑥ テスト（今あるシェルのテスト（`tests/check-deny-list.test.sh`・`tests/check-environment.test.sh`）→ `python3 -m tests.run_tests`。JUnit XML を `test-results/` に。続けて `python3 -m tests.check_test_list --list tests/verify-tests.tsv --junit test-results/unittest.xml` が、C1〜C7 のテストの一覧の全部が動いたこと・skip がないことを確かめる。TC-018）。最初の固定の点検の段（S-01・S-02・S-16・S-17 と同じ段。`CHECK_SELFTEST=0` でも飛ばさない）に S-22: `python3 -m tests.check_bonus_doc docs/bonus-update.md` が、手順の文書の節と必須の語・文書に認証情報・ホームの絶対パス・ホスト名・URL がないことを確かめる（TC-038・TC-019・TC-072。失敗は `S-22: 手順の文書の点検が失敗した` と、文書のパスと項目の行だけ）（`.ai/architecture.md` 2.1・`.ai/async.md` 3.3） | `check: ok` か失敗。一時の場所は `trap` で消し、`dist/` は作らない | 既存 |

`[assumed]` の決めごと:

- `DENY_LIST_FILE` は、公開前検証の入口 `python3 -m tools.verify content` と、それを呼ぶ `scripts/build-site.sh` で、
  公開のための実行かによらず必須にし、渡らないか読めなければ失敗（終了の値 2）にする。
  `tools.verify --dist` と `tools.build` は一覧を読まないので要らない。理由: 公開のための実行かを見分ける条件を
  持たなければ、取り違えで一覧なしに通ることがない（ADR 0020・NFR-002 を狭めない。architecture.md 3. の
  「拒否の一覧の渡し方」の行と同じ条件）
- `scripts/check.sh` は外から `DENY_LIST_FILE` を受けず、自分で `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt` を
  `tools.verify content` に渡す。環境変数なしで `sh scripts/check.sh` を動かしても（秘書の CI・手元）通る。
  理由: 送るたびの実行（検証の 2）は偽の一覧で動かす決まり（ADR 0014）で、外の値に頼らずネットワークなしで通す（`CLAUDE.md`）
- 終了の値は、0 が通る、1 が検査で見つけた、2 が使い方の誤り（引数・環境変数・読めない `DENY_LIST_FILE` など、
  検査の対象でない入力のファイル。`content/` の中の読めないファイルは 1、下の項目）。理由: 呼ぶ側の台本が
  「データの直し」と「動かし方の直し」を分けられる。どちらも 0 でないので失敗として止まる。
  想定外の例外は `tools.verify: 想定外の失敗` の 1 行と終了の値 1（traceback と絶対パスは出さない。TC-084）
- 失敗の出力は 1 件 1 行 `<ファイル>: <欄のパス>: <項目>`（項目は C1〜C7・スキーマ・dist・生成）にし、見つけた値は出さない。
  行は ファイル → 欄のパス → 項目（C1〜C7・スキーマ の順）で並べる（`run()` の最後で並べ替える。TC-015）。
  理由: 自動の実行のログは公開されうる（architecture.md 3. の「検査の失敗の出力」）
- `python3 -m tools.verify --dist <dir>`（`tools/verify/dist.py`）は、`<dir>` を次のとおり確かめる。失敗は
  `<dir>/<相対パス>: $: dist` の行（1 ファイル 1 行。値は出さない）と終了の値 1。`<dir>` がディレクトリでなければ 2。
  `DENY_LIST_FILE` は読まない。引数が `--dist` だけのときと、ほかの `-` で始まる引数は今までどおり 2。
  - `index.html`・`development.html`・`metrics.html`・`architecture.html`・`developer.html`・`updates.html`・`style.css` が空でないファイルである
  - すべてのファイルの拡張子が `.html`・`.css`・`.jpg`・`.png`・`.svg` のどれか（記号リンクは不可）
  - `.html`・`.css`・`.svg` に、`<script`・`on…=` の属性・`javascript:`・外への読み込み（絶対 URL の `src`・`srcset`・`poster`・`data`・
    `action`・`formaction`、`<link>`（と SVG の `<image>`・`<use>`）の絶対 URL の `href`、`@import`、絶対 URL の `url(`）・
    `<iframe`・`<object`・`<embed`・`<base`・内部への接続先（`rules_c4_c6.find_c4` を呼ぶ。C4 と同じ規則）がない。
    `<a href>` の外へのリンクは許す
  - 同じファイルに、操作の経路と検索の受け口の要素 `<form`・`<input`・`<button`・`<select`・`<textarea`・`<search`・
    `role="search"`・`type="search"` がない（FR-057・TC-094）`[assumed]`。この規則はスクリプトなどの規則とまとめて
    `dist.control_or_search_bad(text, suffix)` が持つ。同じ規則だけを見る入口が `python3 -m tools.verify.dist_control <dist>`
    （S-26。`scripts/checks/no-control-or-search.sh` が呼ぶ）で、失敗は `S-26: <パス>: 操作の経路と検索の受け口` の 1 ファイル 1 行
    （中身は出さない）と終了の値 1、使い方の誤りは 2（渡されたパスは出さない）
  - レポジトリのファイルの名前の点検の入口が `python3 -m tools.verify.personal_docs <NUL 区切りの一覧>`（S-27。
    `scripts/checks/no-personal-docs.sh` が `git ls-files -z --cached --others --exclude-standard` の結果を渡す。`tools/` は git を呼ばない）。
    職務経歴書の名前の規則 `is_resume_name`（パスの要素に `resume`・`cv`・`career`・`職務経歴` を含む、または拡張子が `.pdf`・`.doc`・`.docx`。
    大文字小文字を区別しない）を 1 か所に持つ。`--dist` 側の検査（TC-081）はこの規則を呼ぶ（`tools/verify/dist_personal.py`。次の項）。チケット・見直し・ADR・TC のテストの
    決まった形の名前だけ数えない（`is_excluded`）。失敗は `S-27: <パス>: 職務経歴書の名前` の 1 ファイル 1 行（中身は開かない）と
    終了の値 1、使い方の誤り・一覧が読めない・0 件は 2
  - 職務経歴書がない・別途提出の一文がある（TC-081・FR-050。PS-178。`tools/verify/dist_personal.py`）: `<dir>` の下のフォルダ・ファイルの
    相対パスのどれかが `personal_docs.is_resume_name` に当たれば、そのパスを断る。`developer.html` の `<main>` の中に
    「正式な職務経歴書は応募先ごとに別途お渡しします」の一文（空白を除いて照らす）と、「連絡先」で始まる段落の中に `href` が `https://` で始まる `<a>`（連絡先のリンク。FR-041）が
    なければ `developer.html` を断る。失敗は `<dir>/<相対パス>: $: dist` の行だけで、中身は出さない
  - 各 HTML に、空でない `<title>`・`<meta name="description">`・`og:title`・`og:description`・`og:url`・`og:image` がある。
    `og:url` と `og:image` は同じホストの `https://` の URL で、`og:image` は `og:url` のフォルダの下の `.jpg`/`.png` の名前（`..` なし）
  - 各 HTML の `og:image` が指すファイル（そのページのフォルダの下の名前）が普通のファイルである。ない・ディレクトリ・記号リンクは
    `<dir>/<名前>: $: dist` の 1 行（同じ画像は 1 行）。`--dist <dir>` の 2 つの引数の形だけ（ほかは終了の値 2）
  - 名前に `admin`・`login`（大文字小文字を区別しない）を含むファイル・フォルダ、名前が `api` のフォルダがない
    （中が空でも断る。TC-092・PS-190 `[assumed]`）。失敗は `<dir>/<相対パス>: $: dist` の行
  - 技術・AI・自律性の表現と密度の高い画面（TC-089・TC-090。PS-189。失敗の行は落ちたファイルだけ）: `index.html` の `<main>` の中に
    `.pulse` と、h2「いまの動き」の節に `ol.timeline` の項目か空の文（`.empty`）がある。`architecture.html` の `figure.diagram` に
    `svg.arch-wide` と `svg.arch-narrow` が 1 つずつあり、それぞれ `rect.box` が 2 つ以上・`.head` が 1 つ以上ある。`metrics.html` の
    すべての `li.mcard` の `dl.mdef` が `<details>` の中にあり、定義・取得元・注記の `dt` を持つ。どのページの `<table>` も `div.scroll` の中にある。
    `style.css` に `url("background.jpg")`・`.scroll` の `overflow-x: auto`・639px 未満の `.arch-wide { display: none; }` と
    `.arch-narrow { display: block; }` がある（欠けたら `style.css`）。`background.jpg` が普通のファイルである（ない・記号リンクは `background.jpg`）
- ビルド（`tools/build`）は `templates/site.json` の `base_url` が `https://` で始まらないか `/` で終わらないとき `templates/site.json: $.base_url: 生成`、
  `og_image` が `/`・`:`・`..` を含むとき `$.og_image: 生成` で止まる。`og:url` はトップが `base_url`、ほかは `base_url` + ページ名。
  ページの説明は、そのページのセクションの `summary` とサイトの説明をつないだもの `[assumed]`
- `python3 -m tools.build <content> <出力先>`（`tools/build/`）の終了の値は、0 が生成した、1 が生成の失敗、2 が使い方の誤り
  （引数が 2 つでない・`-` で始まる・`content` がディレクトリでない・出力先が空でない既存の場所）。失敗の行は
  `<ファイル>: <欄のパス>: 生成`（値は出さない）。想定外の例外は `tools.build: 想定外の失敗` の 1 行と終了の値 1
  （traceback と絶対パスは出さない。TC-084）。テンプレートに足りない値、`metric_highlights`・`status.metrics` の ID が `metrics.json` にない、
  本文のリンクが `https://` と同じサイトの相対のパス以外（`javascript:`・`http:`・`//`・`/`・`..`）、は生成の失敗にする `[assumed]`
  （S-13。TC-020・TC-057）。ページはすべてメモリで作ってから書く。`templates/`・`assets/` の場所はレポジトリの中に固定し、
  時刻とネットワークは読まない
- `developer.html` の生成（`tools/build/developer.py`。FR-027・FR-028。TC-031）は、`developer.json`（表示名・連絡先・年数・領域・役割・工程・開発経験・
  リード・技術スタック・強みと関心）と `overview.json`（稼働の状態）から作る。並びはファイルの順。値はエスケープを通して埋める。
  頭文字は表示名の最後の語の 1 文字目 `[assumed]`。連絡先は `https://` のリンクだけで、`label` を文字に、`url` を `href` に出す
  （FR-041・ADR 0017）
- `python3 -m tools.verify content` は、引数がちょうど 1 つの `content` の場所でないとき（`-` で始まる引数・ディレクトリでない場所を含む）と、
  `schema/` がないとき終了の値 2 にする。`content/` の中の読めないファイル・JSON でないファイル・ない
  ファイルは、使い方の誤りでなくデータの誤りなので、終了の値 1・項目 `スキーマ` にする `[assumed]`。
  スキーマの場所はレポジトリの `schema/` に固定し、引数では受けない `[assumed]`
  （使い方の文に引数の値を出さず、別の場所のスキーマで通すことを防ぐ）。
  `content/text/` の外を指す本文のパス（`..`・絶対パス・URL・記号リンク）は、項目 `スキーマ` で断る（S-11）。
- `content/` に置けるもの `[assumed]`（`tools/verify/layout.py`。S-11・TC-059）: 直下は 6 つの JSON（`schema.SECTIONS` から作る）の通常の
  ファイルとディレクトリ `text` だけ。`content/text/` の直下は、名前が `.` で始まらず `.md` で終わり、制御文字を含まない通常のファイルだけ。
  断るのは、これに入らないファイルとディレクトリ（隠しファイル・`text/` の下のサブディレクトリを含む）、記号リンク
  （JSON 本体・本文・`content/text`・`content/` そのもの）、一覧を読めないディレクトリ。どれも `<パス>: $: スキーマ` の 1 行だけで、
  ファイルの中身は読まず出さない。パスの制御文字は `?` に置き換える（ファイル名で偽の行を作らせない）。
  記号リンクの JSON は C1〜C7 の対象から外す（読まない）。理由: たどると `content/` の外のファイルを読み、公開に使えてしまう
- C1〜C3 は、6 つの JSON の文字列の値とキー（キーの扱いは下）と `content/text/` の直下の `.md`（`layout.text_files()` が返す、
  `.` で始まらず名前に制御文字を含まない通常のファイル。置けないものは上の項のとおり `layout.py` が断る）に、C1 → C2 → C3 の順でかける
  `[assumed]`。欄のパスは JSON では `$.experience[0]` の形、本文のファイルでは `$`。記号リンクの断りは `layout.py` が出す。
  C1〜C3 の側が断るのは、UTF-8 で読めない本文だけで、確かめられないので項目 `スキーマ` で断る。文字列は NFKC に直し、C3 は casefold もかける（全角・大文字小文字の違いで
  すり抜けさせない）。JSON として読めたファイルは、スキーマで落ちていても C1〜C3 をかける（C7 と同じ扱い。テストは TC-066）。
  キーの名前は、欄のパスに入れるのを、ASCII の識別子（英字か `_` で始まる 40 字以内）で、かつ C1〜C6 に当たらないものだけにする。
  ほかのキー（型にないキー・改行や記号を含むキー）は親の欄のパスで出す。キーそのものも C1〜C6 の対象で、当たれば親のパスで出す
  （キーの値と、キーに仕込んだ偽の行を出さない）`[assumed]`。
  つないだ欄のパスも、作るたびに C1〜C6 に照らす。当たるときは、その段を入れず親のパスで出す
  （例: `$.db.internal` は C4 の形なので `$.db` と項目だけを出す。`$.db.internal.port` の値は `$.db.port` で出る。TC-066）`[assumed]`。
  外すのは、読めない JSON・Python の再帰の上限を超える JSON・入れ子が深さ 100 を超える JSON（再帰で落ちないため。どれも `スキーマ` の行だけ）・記号リンク・`layout.py` が断ったものだけ `[assumed]`。
  参照の点検（本文のパス・指標の ID・`development.json` の中。`refs.py`）は、スキーマの行が出ていないファイルだけにかける
  （型の誤ったデータで動かさないため `[assumed]`）
- C1・C2 の規則の正本は `tools/verify/rules.py`。C1 は秘密鍵の見出し・よく知られた鍵の前置き（`AKIA`・`ghp_` など）・
  `bearer` のあとの長い値・`api_key`・`secret`・`token`・`password`（と `パスワード` など）の代入・URL の中の
  `user:pass@`。鍵の前置きは前が英数字のとき当てない（`risk-management` は通る）。代入の形の値は ASCII の記号と
  英数字で数字を 1 字以上含み 6 字以上のものだけ（`password: 必須項目です` は通る）`[assumed]`。数字を含まない
  ASCII の語だけの値（例 `token=abcdefgh`）は当たらない（誤って通る範囲）`[assumed]`。C2 はメールの形（`example.invalid` も当たる）と電話番号の形。
  連絡先は `https://` のリンクだけ（OQ-002 の決定・ADR 0017。FR-041）なので、C2 の規則に例外の欄を足さない
  （`contacts` の `label` も C2 の対象のまま）。
  C3 は一覧の語が本文に部分の文字列として含まれること。C1 の関数 `find_credentials` は当たった範囲 `(開始, 終了)` だけを
  返し（値は返さない）、PS-033（S-16）が呼ぶ。この返す形が C1 の関数の正本で、部品の TC は TC-055（PS-070）
- C4〜C6 は、C1〜C3 のあとに同じ場所（上と同じ範囲）へ C4 → C5 → C6 の順でかける `[assumed]`（`tools/verify/check_c4_c6.py`。
  走査（JSON の文字列を欄のパスつきで返す・本文のファイルを回す）は C1〜C3 と共通の `tools/verify/walk.py` にある。
  読む範囲と読む JSON（スキーマで落ちたものも含む）は C1〜C3 と同じ `layout.text_files()` で、置けないものは `layout.py`、UTF-8 で読めない本文は C1〜C3 の側が `スキーマ` で断るので、ここでは飛ばす）。規則の正本は
  `tools/verify/rules_c4_c6.py` で、どの関数も当たった範囲だけを返す（NFKC に直してから照らす）`[assumed]`:
  - C4: 利用者のホームを含む絶対パス（macOS・Linux のホーム直下の段にユーザー名が続く形・root のホーム・ドライブ付きの `Users` の段にユーザー名が続く形。
    この説明に形の例を書かないのは、S-16 が文書も照らすため（`.ai/security.md` 6.）。
    URL の経路の部分は除くが、`file` スキームの URL のローカルの絶対パスは断る。`tools/verify/rules_c4_c6.py` の正規表現が正本）・
    内部のホスト名（`.internal`・`.local`・`.corp` などで終わる名前、`internal.…` の段、`localhost`、点のないホストの URL）・
    プライベートのアドレス（10/8・172.16/12・192.168/16・127/8・169.254/16、IPv6 の `fc00::/7`・`fe80:`・`::1`）。
    ユーザー名を含む絶対パスの形の関数 `find_home_paths` は単独で置き、PS-033（S-16）が呼ぶ
  - S-16 が呼ぶ関数の呼び方 `[assumed]`: C1 は `tools.verify.rules.find_credentials(text)`、C4 のユーザー名を含む絶対パスの形は
    `tools.verify.rules_c4_c6.find_home_paths(text)`。どちらも文字列を 1 つ受け取り（`content/` の項目でない文字列にも使える）、
    当たった範囲 `(開始, 終了)` の list だけを返す（見つけた値は返さない）。部品の TC は C1 が TC-055、C4 が TC-054（PS-089）。
    返す位置は NFKC に直したあとの文字列の中のものなので、呼ぶ側は失敗の出力にファイル名と項目だけを出す。
    どちらも `FAKE-` や `example.invalid` の偽の値を除かない。偽の値を数えない扱いと、読めないファイルの扱いは呼ぶ側
    （`tools/verify/repo_scan.py`。`.ai/security.md` 6. の S-16）が決める
  - C5: `ABC-123` の形のチケット ID（`FAKE-` で始まる偽の値と `UTF-8`・`SHA-256` などの規格の名前・`M1-3` のような段の名前は数えない）・
    チケットの本文の写しの形（行頭のチェックボックス・`状態:` `Status:` などの属性の行・`## 受け入れ確認` などの節の見出し）。
    本文の写しは、FR-011 の「公開用の要約の欄でない欄」で断るのはもちろん、要約の欄でも断る `[assumed]`
    （FR-011 より厳しい。チケットの本文の写しは要約の欄にあっても公開してよい内容でなく、欄の種類で規則を分けると
    抜けが出るため）。範囲外の言い回しは FR-016 のマスターの確認が受ける
  - C6: ポート番号つきの接続先（`host:5432`。ドメイン名・`localhost`・IPv4・点のないホストの URL・
    点のないホストとポートの組 `db:5432`。時刻の `T09:00` は `t` + 数字で始まる名前を除いて通す）・設定ファイルの中身
    （`ENV_NAME=値`・INI の節の行・設定の言語のコードブロック・`port:`・`host:` などの構成のキーの YAML の行・`/etc/` の下のパス）・版の番号つきの構成
    （`名前/1.2.3`・`名前@1.2`・名前の次に 3 つの部分の版。`言語 A 3.12` のような 2 つの部分の版と `HTTP/1.1` は通す）
- C7 は、`metrics.json` の各指標に C1〜C6 のあとにかける `[assumed]`（`tools/verify/check_c7.py`。規則の正本は `find_c7`。
  当たった欄のパスの list だけを返す）。スキーマで落ちたファイルにも、`metrics.json` を読み直してかける。型が違うとき
  （最上位が dict でない・`metrics` が list でない・要素が dict でない）は何も出さない（`スキーマ` の行が出る）:
  - `definition`・`period`・`source` がない・文字列でない・空白だけ → その欄のパス（`$.metrics[i].definition`）
  - `test-pass-rate`・`ai-execution-time` の `measurement` が `measured`・`not-measured`・`in-progress` 以外、`development-time` が
    `manual`・`not-measured`・`in-progress` 以外 → `$.metrics[i].measurement`（FR-045・FR-047。TC-079）
  - `autonomous-completion-rate` の `method` に「分母」「分子」「公開の前の承認は除く」のどれかがない → `$.metrics[i].method`（FR-043。TC-078）
  - 同じ期間の組（`intervention-count` と `intervention-density`・`defects-found`・`defects-fixed`・`defects-open`）: 組の一部が
    ない → 残る指標の `$.metrics[i].id`、期間が違う → 組の指標の `$.metrics[i].period`（FR-044・FR-046。TC-078・TC-080）
  - `measurement` が `measured`・`estimated`・`manual`・`not-measured`・`in-progress` 以外（ない・文字列でないを含む）→ `$.metrics[i].measurement`
  - `not-measured`・`in-progress`（値を持たない区分）なのに `value` か `trend` がある → `$.metrics[i].value`・`$.metrics[i].trend`（値は出さない）
  - `value`・`trend[].value` が有限でない数（Infinity・NaN・桁あふれ）→ `$.metrics[i].value`・`$.metrics[i].trend[j].value`。生成（`tools.build`）も同じ欄を 1 行で断り、トレースバックを出さない [assumed]
  - `unit` だけの未計測と、`value` のない実測などは断らない（db.md: `value` は任意）。テストは TC-015
- `metrics.html` の生成（`tools/build/metrics.py`。FR-022〜FR-024・TC-026〜TC-028）: 値を持たない区分の指標が `value`・`trend` を持つとき
  （C7 の二重の守り）と、`development-cost` の `value` が 100 円単位の 0 以上の整数でない・`unit` が `円` でない・`trend` を持つ・
  `measurement` が `measured`・`estimated`・`not-measured` 以外のとき（OQ-003 の決定。`.ai/db.md` 2.・3.1。PS-133）は、
  `<metrics.json>: $.metrics[i].<value|unit|trend|measurement>: 生成` で断り（値は出さない）、`metrics.html` を作らない。
  「整数」は int だけで、小数（`1200.0` を含む float）と bool は断る。金額は桁区切りなしの `str(value)` に `円` を添えて出す [assumed]
  推移の図は `trend` を持つ値のある指標ごとに生成で SVG に書く（外への読み込みを持たない）
- `architecture.html` の生成（`tools/build/architecture.py`・`architecture_diagram.py`。FR-025・FR-026・TC-029・TC-030）
  `[assumed]`: 構成図は `architecture.json` の `flow` から SVG（横長と縦長）に書く（外への読み込みを持たない）。
  次は `<architecture.json>: <欄のパス>: 生成` で断り（値は出さない）、`architecture.html` を作らない。
  - 公開の側の箱が 5 件以上: `$.flow.public`（型の検査が `maxItems` を持たないので生成で止める）
  - 製品名の語の点検（OQ-004 の決定。役割の名前で書く）: `architecture.json` のすべての文字列（`summary_text` のパスは除く）と要約の本文に、
    固定の一覧 `ALLOWED_WORDS`（`BONUS`・`CI`・`JSON`・`Markdown`・`SVG`・`HTML`・`CSS`・`URL`・`DB`・`API`）にない 2 文字以上のラテン文字の語
    （`foreign_words()`。リンク先の URL は数えない。1 文字は数えない）があれば、その欄のパス（要約は `$.summary_text`）で断る。
    見つけた語は出さない。実在の製品名の一覧は持たない（一覧を足すなら、一般の語に限る）
- C1〜C7 のテストの一覧は `tests/verify-tests.tsv`（TC・項目・形・テストの名前）で、点検は `tests/check_test_list.py`（TC-018）。
  一覧のテストが JUnit にない・failure・error・skipped、JUnit の `test_tc008`〜`test_tc015`・`test_tc066`（TC-008〜TC-015・TC-066）のテストが一覧にない、
  skipped が 1 件でもある、のどれでも終了の値 1
- `DENY_LIST_FILE` が使えないときは、標準エラーに `DENY_LIST_FILE: 渡っていない`・`読めない`・`数える行がない` のどれか
  1 行だけを出して終了の値 2 にする（パスと一覧の中身は出さない）。数える行は、空でなく `#` で始まらない行
- 同じ入力からは同じ `dist/` を作り、現在の時刻を読まない。最終更新日時は `updates.json` の `at` から作る。
  理由: 何度ビルドしても差が出ず、テストで出力を比べられる

### 3.3 定時・バッチの処理

- 責務: 生成の処理（3.2）を、出来事をきっかけに動かす。あわせて、この層の「レポジトリの外の部分」として、
  BONUS 側の収集と生成（公開用データを作り、検証の 1 を通して作業の枝へ送る。M3・G-008・G-031）を含む（FR-034・FR-040）。
  M1 では、時刻で動く処理（定時の実行）をこのレポジトリに置かない
  `[assumed]`。理由: 更新は BONUS のコミットで起き（ADR 0014）、データが変わらなければ作り直す必要がない
- 送りのきっかけと枝の重なり（G-031。決定。PS-139）: BONUS の作業の区切りで送り、時刻で送る定時の送りは置かない。
  作業の区切りごとに作業の枝を 1 つ（`bonus/update-<YYYYMMDD-HHMM>`）にし、開いている取り込みの依頼は同時に 1 つまでにする
  （ADR 0014 の経路は 2 段なので、非公開の受け取りの置き場の依頼と、公開レポジトリの取り込みの依頼の両方を数える）。
  次の枝を切ってよいのは、前の区切りの置き場の依頼も公開レポジトリの依頼も閉じて、置き場の主の枝を公開の主の枝に
  合わせ直したあと。待つ区切りは終わった順に 1 つずつ送る。
  理由: 公開の主の枝と `updates.json` の分かれ目がずれず、追記がぶつからない。追記だけの決まりと S-23 を崩さない。
  ADR 0014 の送る経路の細部を決めるだけで決定は変わらないので、ADR は足さない。詳細は `docs/bonus-update.md`
- 入力: 送り・取り込みの依頼・主の枝への取り込みの出来事と、自動の実行の定義が渡す値
- 出力: 生成の処理の終了の値。取り込みのあとの実行では配信する `dist/`
- しないこと: 自動の実行の定義をジョブが書く・変える（`CLAUDE.md`）。レポジトリの中の実行（検証の 2・3）は公開用データを書き換えない
  （公開用データを作るのはレポジトリの外の部分だけで、コミットを通してデータの層に渡す）
- 処理ごとのきっかけ・入出力・冪等性・失敗とやり直しは `.ai/async.md`（3. 処理ごとの設計）

| 実行 | きっかけ | 動かすもの | いつの M か |
|---|---|---|---|
| 送るたびの実行（検証の 2） | 送り・取り込みの依頼 | `scripts/check.sh`（版の点検・偽の一覧での公開前検証・一時の場所へのページの生成と `--dist` の検査・テスト）。取り込みの依頼なら `CHECK_PR_BASE` で `content/` の外の点検 | M1。`CHECK_PR_BASE` を渡す設定は M3 の `[外待ち]`（ADR 0021。G-030） |
| 取り込みのあとの実行（検証の 3） | 主の枝への取り込み | 本物の一覧で `scripts/build-site.sh`、通れば配信。冪等性とやり直しは `.ai/async.md` 3.2（G-035。決定。PS-143） | M3（G-022） |
| BONUS 側の収集と生成 | BONUS の作業の区切りごとに作業の枝を 1 つ（開いている取り込みの依頼は、置き場と公開レポジトリの両方を合わせて同時に 1 つまで） | 公開用データを作り、検証の 1 を通して作業の枝へ送る | M3・このレポジトリの外（G-008・G-031・G-036） |

- 何度動かしても結果が変わらない: どの実行もレポジトリの状態だけから決まり（3.2 の同じ入力から同じ `dist/`）、
  前の実行の結果に頼らない。失敗したら、直したコミットでもう一度動かす。失敗と止める合図（EXIT・INT・TERM）では
  `scripts/build-site.sh` が `dist/` を消す。強制終了では半分の `dist/` が残りうるので、`dist/` を使う側は終了の値が 0 の
  ときだけ使い、半分の結果を配信しない（FR-019・`.ai/async.md` 3.2）。取り込みのあとの実行は、終了の値が 0 のときだけ
  配信の写しを丸ごと置き換え、重なったら主の枝の先頭のコミットの結果だけを配る（`.ai/async.md` 3.2）

### 3.4 画面のみ

処理もデータのやり取りも持たず、画面の見た目（モック・CSS・幅の対応）とその確かめだけで満たす FR を指す区分。
層の境界を持たない。

### 3.5 境界のまとめ

| 境界 | 渡すもの | 向き | 断る条件 |
|---|---|---|---|
| BONUS → データ | 作業の枝へのコミット（`content/` の下だけ） | 一方向 | `content/` の外の変更（G-030 の点検）・検証の 2 の失敗 |
| データ → 生成 | `content/`・`schema/`・`templates/site.json` のファイル | 一方向（生成はデータを書かない） | スキーマに合わない・C1〜C7・`content/` の知らないファイル・ディレクトリと記号リンク・`content/text/` の外を指すパス・`metrics.json` にない指標の ID と ID の重なり（`metrics.json` の `id` の重なり・`metric_highlights` の中と `status.metrics` の中の重なり・`metric_highlights` と `status.metrics` の重なり） |
| 外 → 生成 | `DENY_LIST_FILE` のパス | 一方向 | 渡らない・読めない |
| 自動の実行の定義 → 点検 | `CHECK_PR_BASE` | 一方向 | 空・`-` で始まる・枝の名前の形でない・枝がない・分かれ目が求められない（G-030） |
| 生成 → `dist/` | HTML・CSS・画像 | 一方向 | ビルドの結果の検査の失敗（`dist/` を消す） |
| 定時・バッチ → 生成 | 入口の起動と環境変数 | 起動して終了の値を受ける | 終了の値が 0 でない |
| `dist/` → 閲覧 | 静的なファイル | 一方向 | なし（受け口を持たない） |

## 4. FR と受け持つ層

受け持つ層は「生成」「データ」「定時の処理」「画面のみ」のどれか 1 つ。

| FR | 受け持つ層 | 理由 |
|---|---|---|
| FR-001 | 画面のみ | 画面のモックとその見え方で満たす |
| FR-002 | 画面のみ | モックへのマスターの合意で、処理を持たない |
| FR-003 | データ | 公開用データの形（JSON と Markdown）を決める |
| FR-004 | データ | 型を `schema/` のファイルとして持つ |
| FR-005 | データ | `content/` は公開してよい中身（本物をマスクしたものを含む）。テストの架空の値は `tests/fixtures/sample-content/` に置く（ADR 0019） |
| FR-006 | 生成 | 生成の処理が読むのは `content/` だけで、内部 DB・内部 API に接続しない。除外は S-16 の `tools.verify.repo_scan`（確かめの台本からだけ呼ばれ、レポジトリ全体を読む。生成の処理から呼ばれないことを TC-007 で確かめる） |
| FR-007 | 生成 | 公開前検証 C1 は `tools/verify/` の検査 |
| FR-008 | 生成 | 公開前検証 C2 は `tools/verify/` の検査 |
| FR-009 | 生成 | 公開前検証 C3 は `DENY_LIST_FILE` を読む `tools/verify/` の検査 |
| FR-010 | 生成 | 公開前検証 C4 は `tools/verify/` の検査 |
| FR-011 | 生成 | 公開前検証 C5 は `tools/verify/` の検査 |
| FR-012 | 生成 | 公開前検証 C6 は `tools/verify/` の検査 |
| FR-013 | 生成 | 公開前検証 C7 は `tools/verify/` の検査 |
| FR-014 | 生成 | スキーマの検査は `tools/verify/` の自前の検査 |
| FR-015 | 生成 | 検査のテストを `scripts/check.sh` から動かす |
| FR-016 | データ | マスターが確かめるのは取り込みの依頼の `content/` の差分で、処理を持たない |
| FR-017 | 生成 | Overview を公開用データから作る。メトリクスの抜粋は `metric_highlights` の ID で `metrics.json` から引く。「いまの動き」は `development.json` の `history` の新しい順の先頭 4 件、プロジェクトの panel は同じ `development.json` の `projects` から作る |
| FR-018 | 生成 | 抜粋に測定区分と注記を付けて出す。`metrics.json` の同じ指標から出し、Metrics のページと同じにする |
| FR-019 | 生成 | `scripts/build-site.sh` の順と、失敗で `dist/` を消すこと |
| FR-020 | 生成 | Development を公開用データから時系列で作る |
| FR-021 | 生成 | 生データの形を検査（C5）とスキーマで断る |
| FR-022 | 生成 | Metrics の定義・分母と分子（算出方法）・期間・取得元・区分を出し、推移の図を SVG で作る |
| FR-023 | 生成 | 未計測・計測中の値を注記として出す |
| FR-024 | データ・生成 | 開発コストを月ごとの合計の金額（円・100 円単位）で公開用データに置き、生成は決まりに反する欄を断る（OQ-003 の決定） |
| FR-025 | 生成 | Architecture を公開用データから作り、構成図を SVG で作る（公開の側の箱は 1〜4 件。5 件以上は生成が断る） |
| FR-026 | 生成 | 抽象度を検査（C4・C6）で守り、生成が製品名の語の点検（固定の一覧にないラテン文字の語）で断る |
| FR-027 | 生成 | Developer を公開用データから作る |
| FR-028 | データ | 会社名・顧客名・個人名・案件名の欄を型に持たない |
| FR-029 | 生成 | 最終更新日時と更新履歴を `updates.json` から作る |
| FR-030 | データ | `updates.json` の各記録に `verification` を残す |
| FR-031 | 生成 | `scripts/build-site.sh` の一続き（検証 → 生成 → 検査）を架空の更新データで通す。取り込みのあとの自動の実行（G-022・M3）は定時の処理 |
| FR-032 | 定時の処理 | 作業の枝への送りと取り込みの依頼をきっかけに検証の 2 と `content/` の外の点検を動かす |
| FR-033 | データ | 手順の文書 `docs/bonus-update.md` をレポジトリに置く |
| FR-034 | 定時の処理 | BONUS 側の収集と生成。この層のレポジトリの外の部分として受け持つ（3.3。M3） |
| FR-035 | 画面のみ | 幅の対応とモックとの比べで満たす |
| FR-036 | 生成 | タイトル・説明・OGP を `templates/site.json` から埋め、ビルドの結果の検査で確かめる |
| FR-037 | 生成 | ビルドの結果の検査（`--dist dist`） |
| FR-038 | 定時の処理 | 費用の見込みの対象は、配信と自動の実行の環境で動く処理 |
| FR-039 | 定時の処理 | ホスティング・ドメイン・このレポジトリ側の自動の実行の環境の月額と前提を、`.ai/deploy/readiness.md` の「費用の見込み」に書く。BONUS 側の更新の処理の費用は入れない |
| FR-040 | 定時の処理 | BONUS が FR-032 の作業の枝へ送る処理と、主の枝への取り込みのマスターの承認（主の枝の保護。G-022）。この層のレポジトリの外の部分として受け持つ（3.3。M3） |
| FR-041 | データ | 連絡先は `https://` のリンクだけを型が受ける（`contacts`。生成は FR-027 の `developer.html` で `label` と `url` だけを出す）。C2 の規則は変えない（ADR 0017） |
| FR-042 | 生成 | 自律実行率の指標を型・C7・Metrics の表示で受ける。値を集めて送る処理は FR-034・FR-040 |
| FR-043 | 生成 | 自律完了率を別の指標として C7（算出方法の「分母」「分子」「公開の前の承認は除く」）と表示で受ける |
| FR-044 | 生成 | 介入の回数・密度・承認の回数を C7（組の期間が同じこと）と表示で受ける |
| FR-045 | 生成 | テスト結果の指標の測定区分を C7 と表示で受ける |
| FR-046 | 生成 | 不具合・修正状況の 3 指標を C5・C7 の点検と表示で受ける |
| FR-047 | 生成 | 開発時間と AI 実行時間を別の指標として C7 と表示で受ける |
| FR-048 | 生成 | Overview と Developer の単独の URL・OGP・相互のリンクを生成し、ビルドの結果の検査で確かめる |
| FR-049 | 生成 | ページ 6 つ・同じナビゲーション・フォームやスクリプトのなさを、ビルドの結果の検査（`--dist`）で確かめる |
| FR-050 | 生成 | Developer の一文と連絡先を生成し、職務経歴書のファイルがないことをビルドの結果の検査とレポジトリのファイルの名前の点検（S-27）で確かめる |
| FR-051 | 画面のみ | M2 のデザインレビューの節とスクリーンショットで満たし、処理を持たない |
| FR-052 | 画面のみ | 直しの指示の表とスクリーンショットの行の形の点検で満たし、処理を持たない |
| FR-053 | 生成 | 見た目の規則を CSS とビルドの結果の点検で確かめる |
| FR-054 | 生成 | 背景の画像・構成図・タイムライン・稼働中の点を生成し、余白の段を点検で確かめる |
| FR-055 | 生成 | 標準ライブラリでの生成とビルドの入口を `scripts/build-site.sh` だけにすることの点検 |
| FR-056 | 生成 | ビルドの出力の種類の検査と、内部の欄・チケットの ID を断る公開前検証 |
| FR-057 | 生成 | 操作・検索の受け口と外への接続先を持たないことを、ビルドの結果の検査で確かめる |
| FR-058 | 生成 | Development の履歴の種類をスキーマ・表示・`refs.py` の整合の検査で受ける |

件数: 生成 39・データ 9・定時の処理 5・画面のみ 5、合計 58。

## 5. あとで決めるもの

M1 の外の細部と外の作業を待つものは、`.ai/gaps.md` の行に置く。

- 取り込みのあとの実行・保護した実行の場・主の枝の保護: 非公開の置き場と枝の保護・保護した実行の場の用意は M2、実行の設定と配信は M3（G-022）
- 取り込みの依頼の実行で `CHECK_PR_BASE` を渡す設定: M3 の `[外待ち]`（ADR 0021。G-030）
- BONUS 側の収集・生成・送りの冪等性とやり直しの処理（決まりは `docs/bonus-update.md`）: M3・このレポジトリの外（G-036）
