# システムアーキテクチャと技術選定（architecture）

M1 と M2 で作るサイトの構成（部品・データの流れ・置き場）と技術選定を書く。範囲は M2 までで、M2 の外の細部は書かず
`.ai/gaps.md` の行に置く。選んだ理由の正本は ADR で、この文書は ADR の決定を 1 か所にまとめ、ADR にない技術の細部を
`[assumed]` の既定で決める（理由をその場に書く）。図は `.ai/diagrams/component-site.md`。

## 1. 前提

- 状態が `採用` の ADR だけに拠る: 0020（拒否の一覧はレポジトリの外）・0019（静的サイトを Python 3.14 の標準ライブラリで作り、ビルドを確かめる）・
  0021（デプロイ前提の外待ちを M3 に向ける）・0014（更新は非公開の置き場で受けて移す）。
  ADR 0001・0002・0003・0004・0005・0006・0007・0008・0011・0012・0013 は `置き換え（→ 0020）`・`置き換え（→ 0005）`・`置き換え（→ 0006）`・`置き換え（→ 0007）`・`置き換え（→ 0008）`・`置き換え（→ 0009）`・`置き換え（→ 0014）`・`置き換え（→ 0011）`・`置き換え（→ 0012）`・`置き換え（→ 0013）`・`置き換え（→ 0019）` なので
  前提にしない
- 費用の前提は OQ-007 の決定（上限の金額を置かず案ごとの見積もりで判断）と OQ-009 の決定（案 A: 独自ドメインなし・年 0 円）を
  直接引く
- `.ai/mvp.md`（F-01〜F-13）・`.ai/requirements.md`（FR-001〜FR-058・NFR-001〜NFR-019）・
  `.ai/diagrams/component-site.md`（部品と置き場・更新の経路）。M2 の図: `.ai/diagrams/sequence-m2-bonus-send-approve.md`（送りと承認）・
  `.ai/diagrams/flow-m2-site-pages.md`（ページの構成）・`.ai/diagrams/flow-m2-metrics-indicators.md`（Metrics の指標）・
  `.ai/diagrams/flow-m2-development-history.md`（Development の履歴）・`.ai/diagrams/flow-m2-design-review.md`（デザインレビュー）
- 開発と検証の環境の計画（スタック・手元と CI での検証・IaC の設計・マスターが用意する道具）は `.ai/environment.md` にある
- 書き方: 外部のサービスや製品は役割の名前で書く（OQ-004 の決定）。レポジトリの道具の名前と版は ADR 0019 のとおり書く。
  例の値は架空のもの（`example.invalid`・`FAKE-` で始まる語）だけを使う

## 2. 構成

### 2.1 部品

部品は ADR 0019 の 6 つ。置き場は ADR 0019 のとおりで、下の「中の形」の列が、この文書で決めた細部。

| 部品 | 置き場 | 中の形 | FR | ADR |
|---|---|---|---|---|
| 公開用データ | `content/` | 1 セクション 1 つの JSON（`overview.json`・`development.json`・`metrics.json`・`architecture.json`・`developer.json`・`updates.json`）と、長い本文の Markdown（`content/text/*.md`。JSON から相対のパスで指す）`[assumed]`。セクションをまたぐ参照は 2 つで、`overview.json` の `metric_highlights`（抜粋する指標の ID の配列）と `status.metrics`（状況に出す指標の ID の配列）から `metrics.json` の `id` へ（`.ai/db.md` 2.） | FR-003・FR-005・FR-006 | 0019 |
| スキーマ | `schema/` | 公開用データの JSON 1 つに 1 つの型（`schema/<セクション>.schema.json`）`[assumed]` | FR-004 | 0019 |
| 公開前検証 | `tools/verify/` | C1〜C7 の検査とスキーマの検査（抜粋の ID の参照の点検を含む）。入口は `python3 -m tools.verify content`（ビルドの結果の検査は `--dist dist`）`[assumed]` | FR-007〜FR-015 | 0019・0020・0014 |
| ページの生成 | `tools/build/`・`templates/` | 6 画面のテンプレート（`templates/*.html`）・部分のテンプレート（ナビ・最近の更新）・サイトの設定 `templates/site.json`・Markdown の部分集合の変換・インラインの SVG の生成 | FR-017〜FR-030・FR-036 | 0019 |
| 静的ファイル | `assets/` | `style.css`（モック ac-timeline の `style.css` が元）と背景の画像。そのまま `dist/` に写す | FR-001・FR-035 | 0019 |
| ビルドの結果の検査 | `tools/verify/` の中 | `dist/` の全体に、内部への接続先・外への読み込み・スクリプトがなく、ファイルの種類が HTML・CSS・画像だけであることと、各 HTML にタイトル・説明・OGP の欄があることを確かめる。`og:image` が指すファイルが `dist/` にあることも確かめる（TC-041）。ページの構成（6 ページだけ・全ページ同じ 6 項目のナビゲーション・`<form`・`<input` がない・Overview と Developer の値が固有で本文のリンクがそろう）も確かめる（`dist_site.py`。TC-076・TC-077）。管理・ログインの名前と HTML・CSS・画像以外のファイルがないこと（TC-092）と、操作と検索の要素・スクリプト・内部の接続先・外への読み込みがないこと（S-26 `tools/verify/dist_control.py`・TC-094）も確かめる | FR-036・FR-037・FR-048・FR-049・FR-056・FR-057・NFR-004・NFR-013 | 0019 |

`[assumed]` の理由:

- 公開用データとスキーマを 1 セクション 1 つに分ける: スキーマと画面が 1 対 1 になり、BONUS の差分もセクションごとに読める
  （3. 技術選定の「公開用データの形」）
- 公開前検証の入口をモジュールの実行（`python3 -m tools.verify`）にする: 標準の起動の形だけで動き、BONUS 側でもレポジトリの
  写しから同じ形で動かせる（ADR 0014 の検証の 1）

入口の台本（ADR 0019）:

- `scripts/build-site.sh`: 版の点検 → 公開前検証 → ページの生成（`dist/`）→ ビルドの結果の検査。どれかが失敗すれば `dist/` を
  消して失敗で終わる（FR-019）。本物の入口
- `scripts/build.sh`: ビルドの確かめの入口。外の `DENY_LIST_FILE` は使わず、偽の一覧を渡し、一時の木（`trap` で消す）に部品を写して
  `build-site.sh` を動かし、出力は一時の木ごと捨てる（レポジトリの `dist/` に触らない）。処理系は PATH の `python3`・`python<版>`・
  `RUNNER_TOOL_CACHE` の下・CI のときだけ `brew` の順に探す。CI の macOS の `build` の段が動かす（TC-070。S-12）
- `scripts/check.sh`（既存）: ① 版の点検（`.python-version`。`scripts/check-python-version.sh`。S-19）→ 今ある固定の点検
  （文書の点検・S-01・S-02・S-16・S-17・S-22。S-22 は手順の文書の点検 `python3 -m tests.check_bonus_doc docs/bonus-update.md`（`tests/check_bonus_doc.py`。TC-038・TC-019・TC-072・TC-073）で、`CHECK_SELFTEST=0` でも飛ばさない。S-16 は `tools/verify/repo_scan.py` がレポジトリ全体に C1・C4 の絶対パスの規則をかけ、受け口・転送の設定のファイル名（`_INBOUND_CONFIG_NAMES`）を断る。NFR-005・TC-043）→
  ② `content/` の外の点検と、続けて `content/updates.json` の追記だけの点検 S-23（どちらも `CHECK_PR_BASE` があるときだけ。2.2）→ ③ 公開前検証（偽の拒否の一覧を渡す）→
  ④ `mktemp -d` で作るレポジトリの外の一時の場所へのページの生成（`python3 -m tools.build content "$tmp/dist"`）→
  ⑤ その場所へのビルドの結果の検査（`python3 -m tools.verify --dist "$tmp/dist"`。直後にデザインの点検 `python3 -m tests.check_design --repo . --require-shots-once-placed --dist "$tmp/dist"`
  （`tests/check_design.py`。TC-001・TC-002・TC-061・TC-040・TC-063・TC-065。呼び出しは `--require-shots-once-placed` 付きで、12 枚が置かれた今は TC-039 と同じ点検（全行が `済み` で 12 枚が実在）。本物のレポジトリの TC-039 は `tests/test_tc039_compare_rows.py` の `test_tc039_real_repo_all_twelve_shots` も `run_tests` から確かめる。背景の画像は、`assets/background.jpg` があればモックの画像とバイトが同じ（TC-063。ないときは通す）。`--require-background`（TC-064）は、本物のレポジトリを `test_tc064_real_repo_background_matches_mock` が `run_tests` から確かめる）。固定の点検で、`CHECK_SELFTEST=0` でも飛ばさない）→ `scripts/checks/` の点検（6 つ: S-24 モックの点検 `mock-safety.sh`（TC-074）・`css-rules.sh`（TC-087）・`spacing-scale.sh`（TC-090）・S-25 `infra-safety.sh`（TC-099）・S-26 `no-control-or-search.sh`（TC-094）・S-27 `no-personal-docs.sh`（TC-106）。そこのファイルを名前の順にすべて動かす。`CHECK_SELFTEST=0` でも飛ばさない）→ ⑥ テスト（今あるシェルのテスト（`tests/check-deny-list.test.sh`・`tests/check-environment.test.sh`）→ `python3 -m tests.run_tests --junit test-results/unittest.xml`（`tests/run_tests.py`。TC-053）→ その直後の一覧の点検 `python3 -m tests.check_test_list --list tests/verify-tests.tsv --junit test-results/unittest.xml`（`tests/check_test_list.py`。TC-018）。
  結果は `test-results/` に）の順に動かす（FR-015・FR-037）。一時の場所は `trap`（EXIT・INT・TERM）で消し、`dist/` は作らず消さない
  （`dist/` を作るのは `scripts/build-site.sh` だけ）。`[assumed]` 理由: 生成の先をレポジトリの外にすれば、
  「レポジトリの中に書くのは `.gitignore` で除く `test-results/` の JUnit XML だけ」（`.ai/async.md` 3.3）と「`dist/` を作るのは build-site.sh だけ」を崩さずに、送るたびに生成と検査を
  確かめられる。版の点検を最初に置くのは、ADR 0019 が Python のコードを動かす前と決めているため

### 2.2 データの流れ

公開用データは一方向にだけ流れる（NFR-006・ADR 0019）。

1. BONUS が公開用データを作り、手元の本物の拒否の一覧で公開前検証（検証の 1）を通したものだけを、非公開の受け取りの置き場の
   作業の枝 `bonus/update-<YYYYMMDD-HHMM>` へコミットし、置き場への取り込みの依頼を出す（FR-040・ADR 0014）。M1 で確かめるのは
   受け取り側まで（ADR 0021）
2. マスターが置き場で差分を確かめ、承認したものだけを取り込む。断った更新は公開レポジトリに入らない（FR-016・OQ-026）
3. マスターが承認したものを、公開レポジトリの同じ名前の作業の枝に移し、取り込みの依頼を出す（FR-040）。移した依頼のたびに
   `scripts/check.sh` が偽の一覧で動く（検証の 2。ADR 0014）。取り込みの依頼の差分が `content/` の外を変えていたら
   失敗にする（3. 技術選定の「`content/` の外の点検」）
4. マスターの承認で公開レポジトリの主の枝に取り込む（FR-040）
5. `scripts/build-site.sh` が、`content/` → 公開前検証 → ページの生成 → `dist/` → ビルドの結果の検査、の順に動く。取り込みの
   あとに本物の一覧で動かす実行（検証の 3）の設定は M3（ADR 0014・`.ai/gaps.md` G-022）
6. 検査を通った `dist/` だけを静的ホスティング（役割の名前）が配信する。閲覧のときにサーバー側の処理はない（NFR-003・NFR-013）

拒否の一覧はファイルのパスを環境変数 `DENY_LIST_FILE` で公開前検証に渡す（FR-009・NFR-002・ADR 0020・0019）。
レポジトリには偽の一覧 `tests/fixtures/deny-list.fake.txt` だけを置く。

### 2.3 置き場

| 置き場 | 置くもの | 変えてよい者 | ADR |
|---|---|---|---|
| `content/` | 公開用データ（公開してよい本物の中身を置く。テストの架空の値は `tests/fixtures/sample-content/` に置く） | BONUS（置き場の作業の枝）・マスター（承認したものを移す）・ジョブ | 0019・0014 |
| `schema/`・`tools/`・`templates/`・`assets/`・`scripts/` | 型・検査・生成・静的ファイル・入口 | ジョブ（BONUS は変えない） | 0019・0014 |
| `tests/` | テスト（`test_*.py`）と偽の値のフィクスチャ（`tests/fixtures/`） | ジョブ | 0019・0020 |
| `docs/bonus-update.md` | BONUS 側の手順（置き場・形・コミットの前の検査の動かし方・非公開の置き場への送りと取り込みの依頼・マスターが確かめる項目と範囲）`[assumed]` | ジョブ | 0014 |
| `.python-version` | `3.14` の 1 行 | ジョブ（版を変えるのは新しい ADR） | 0019 |
| `dist/` | ビルドの結果。レポジトリに入れない（`.gitignore`）`[assumed]` | `scripts/build-site.sh` だけ | 0019 |
| レポジトリの外 | 本物の拒否の一覧（BONUS の手元・保護した実行の場の秘密の値・一覧に語を足す前の確かめだけのマスターの手元。0018）・送る用の認証情報・非公開の受け取りの置き場（非公開のレポジトリ。公開の主の枝の写しで、承認の前の更新はここにだけある）`[assumed]` | マスター | 0020・0014 |

`[assumed]` の理由:

- `docs/bonus-update.md`: `.ai/` は設計の文書の置き場で、BONUS が読む運用の手順は `content/` の外の別の置き場に分けると、
  BONUS が変えてよい範囲（`content/` だけ）と読むだけの文書がはっきり分かれる
- `dist/` をレポジトリに入れない: ADR 0014 は生成物を送らない（差分を公開用データだけにする）。ビルドの結果は毎回
  公開用データから作り直せる

## 3. 技術選定

各行の ADR の列が根拠。`[assumed]` の行は、ADR の決定の中でジョブが決めた細部で、理由を同じ行に書く。

| 項目 | 選ぶもの | ADR | FR・NFR | 区別と理由 |
|---|---|---|---|---|
| 端末 | ブラウザで見る Web だけ。PC とスマートフォンを 1 つの HTML と CSS で受ける | 0019 | FR-035 | ADR の決定 |
| 幅の区切り | 1080px 以上・640〜1079px・640px 未満の 3 段。390px でも 1 列で崩れない | 0019 | NFR-008 | ADR の決定（ADR の中で `[assumed]`） |
| サイトの形 | ビルドのときにだけ HTML を作る静的なサイト。出力は HTML・CSS・画像だけ | 0019 | NFR-003・NFR-013 | ADR の決定 |
| 閲覧のときのスクリプト | 使わない。メニューと折りたたみは `<details>` | 0019 | NFR-004 | ADR の決定 |
| 配色 | モックのダークの 1 つ。動きを減らす設定で明滅を止める | 0019 | FR-001・NFR-009 | ADR の決定 |
| 処理系 | Python 3.14 系。生成・検査・テストを標準ライブラリだけで書き、外の依存を入れない | 0019 | NFR-007 | ADR の決定 |
| 使う標準のモジュール | ADR が挙げる `json`・`re`・`html`・`pathlib`・`unittest` に、`string`・`os`・`sys`・`shutil`・`argparse` を足す | 0019 | NFR-007 | `[assumed]` ADR の決定は「標準ライブラリだけ・外の依存なし」で、挙げたモジュールは理由の例。足すものも標準ライブラリで、決定の範囲の中 |
| 版の固定 | 根の `.python-version`（`3.14`）の 1 か所。`scripts/check.sh`・`scripts/build-site.sh` が版を比べ、違えば失敗 | 0019 | NFR-007 | ADR の決定 |
| テスト | `unittest`。`tests/test_*.py` を `python3 -m tests.run_tests --junit test-results/unittest.xml`（台本 `tests/run_tests.py`。TC-053）で `scripts/check.sh` から動かし、C1〜C7 のテストの一覧 `tests/verify-tests.tsv` の全部が動いたことを `tests/check_test_list.py`（TC-018）で確かめる | 0019 | FR-015・NFR-007 | 枠は ADR の決定。置き場と動かし方は `[assumed]`: 既存のシェルのテストと同じ `tests/` に置けば、確かめの入り口が 1 つのまま |
| 公開用データの形 | 1 セクション 1 つの JSON と `content/text/*.md` | 0019 | FR-003 | `[assumed]` ADR は「JSON と Markdown」だけを決める。セクションごとに分けると、スキーマと画面が 1 対 1 になり、BONUS の差分もセクションごとに読める |
| スキーマの書き方 | JSON Schema の小さな部分集合（`type`・`properties`・`required`・`items`・`enum`・`pattern`・`minItems`・`minLength`・`maxLength`・`minimum`・`maximum`・`additionalProperties: false`。注記用に `$schema`・`title`・`description` も受ける）を JSON で書く | 0019 | FR-004・FR-014 | `[assumed]` 広く知られた書き方なので BONUS 側も型を読める。全体を受ける検査器は外の依存になるので、要る部分だけにして自前の検査で足りる大きさにする |
| スキーマの検査 | `tools/verify/` に自前で書く（上の部分集合だけ）。あわせて、ファイルをまたぐ ID の参照の点検（`metrics.json` の `id` の重なり・`metric_highlights` の重なり・`metrics.json` にない ID）と、`development.json` の中の決まりの点検（プロジェクトの名前の重なり・`project` の参照・`resolution` の有無・`done` の `progress`。FR-058・TC-101）を書く | 0019 | FR-014・FR-017・FR-018・FR-020・FR-021 | `[assumed]` 外の依存を入れない（ADR の決定）ため。知らないキーワードがあれば失敗にし、黙って通さない。スキーマの部分集合ではファイルをまたぐ参照を書けない |
| 公開前検証 C1〜C7 | 正規表現（`re`）と型の検査。各項目に偽の値で失敗するテストとサンプルが通るテスト | 0019・0020 | FR-007〜FR-013・FR-015 | ADR の決定。項目ごとの規則の細部は、C1〜C7 とも `.ai/api.md` 3.2 |
| 拒否の一覧の渡し方 | `DENY_LIST_FILE` でファイルのパスを渡す。公開前検証の入口 `python3 -m tools.verify content` と、それを呼ぶ `scripts/build-site.sh` で、公開のための実行かによらず、渡らないか読めなければ失敗（終了の値 2。入口と終了の値は `.ai/api.md` 3.2）。`scripts/check.sh` は外から値を受けず、自分で `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt` を `tools.verify content` に渡し、環境変数なしで通る | 0020・0019 | FR-009・NFR-002 | 公開のための実行で失敗にするのは ADR の決定。公開のためでない実行でも必須にするのは `[assumed]`: 公開のための実行かを見分ける条件を持たなければ、取り違えで一覧なしに通ることがない。check.sh が自分で偽の一覧を渡すのは `[assumed]`: 秘書の CI は環境変数なしで check.sh を動かし、検証の 2 は偽の一覧で動く（ADR 0014） |
| 検査の失敗の出力 | ファイル・欄のパス・検査の項目（C1〜C7・スキーマ）だけを出し、見つけた値は出さない。入口の想定外の例外は `<入口>: 想定外の失敗` の 1 行と終了の値 1（TC-084） | 0020・0014 | FR-007〜FR-013 | `[assumed]` 自動の実行のログは公開されうるので、秘密や拒否の語をログに写さない（既存の `scripts/check.sh` の拒否の一覧の点検と同じ扱い。ADR 0014 は一覧の中身をログに出さない） |
| テンプレート | 標準の `string.Template`（`$名前`）で埋める。すべての値を `html.escape` に通し、生の HTML として出すのは生成の中で作った値（Markdown の変換の結果・SVG）だけで、それは別の型で区別する | 0019 | NFR-004 | エスケープは ADR の決定。`string.Template` と型での区別は `[assumed]`: 条件や繰り返しを持たない置き換えだけにすると、テンプレートに処理が入らず、繰り返しは Python 側で作る。型で区別すると、エスケープの漏れをテストで見つけられる |
| Markdown | 見出し・段落・箇条書き・強調・リンクだけを自前で変換し、生の HTML はエスケープする。リンクは `https:` と同じサイトの相対のパスだけ | 0019 | NFR-004・FR-021 | 記法の範囲は ADR の決定（ADR の中で `[assumed]`）。リンクの制限は `[assumed]`: `javascript:` などのスキームを通さない |
| 図 | 構成図と推移の図をインラインの SVG で生成する | 0019 | FR-022・FR-025 | ADR の決定 |
| 画面と出力のファイル | モックと同じ 6 画面（`dist/index.html`・`architecture.html`・`development.html`・`metrics.html`・`developer.html`・`updates.html`）・`dist/style.css`・`dist/background.jpg`（`assets/` から写す。`og:image` が指す。`content/` のファイルは出力に写らない） | 0019 | FR-017〜FR-029 | ADR の決定（ファイル名は ADR の中で `[assumed]`） |
| 背景の画像 | マスターの画像を `assets/` に置き、CSS の `url(` の 1 か所で指す | 0019 | FR-001・FR-035 | ADR の決定（OQ-008 の決定）。ジョブが `copy` に書き、秘書が写す `[assumed]`（G-057。TC-063・TC-064） |
| サイトの設定 | `templates/site.json` にサイト名・説明・本番の URL・OGP の画像のパスを置く。本番の URL は M1 では `https://example.invalid/`（`.ai/gaps.md` G-029） | 0019・0014 | FR-036 | `[assumed]` サイト全体の設定は BONUS が変える公開用データではないので、BONUS が変えない置き場（`content/` の外）に置く。本番の URL はホスティングの契約のあとに決まる |
| SEO・OGP | 各ページの `<title>`・`<meta name="description">`・`og:title`・`og:description`・`og:image`・`og:url`。`og:image` は背景の画像を使う | 0019 | FR-036 | `[assumed]` OGP の画像を新しく作らず、マスターが本番でも使うとした画像（OQ-008 の決定）を使う。各欄があることをビルドの結果の検査で確かめる。`og:url`・`og:image` は同じホストの `https://` で、値そのもの（暫定 `https://example.invalid/`。G-029）は確かめない。`og:image` の実在の点検も `--dist <dir>` でいつも動く（PS-099）。ページの説明はセクションの `summary` とサイトの説明をつないで作る。Overview と Developer は、`og:image` 以外の値（`og:image` は全ページ共通でよい）を互いに違えることを確かめる（TC-077） |
| 更新の記録 | `content/updates.json` の配列。1 件は `at`（ISO 8601、`+09:00` つき）・`section`（`overview`・`development`・`metrics`・`architecture`・`developer` のどれか）・`summary`（公開用の要約）・`verification`（`passed` だけを許す）。最終更新日時は `at` のいちばん新しい値。「最近の更新」は新しい 5 件 | 0014・0019 | FR-029・FR-030 | `[assumed]` 版管理の履歴は公開しない内部の情報を含みうるので、更新履歴は公開用データの中の記録から作る（ADR 0014 の「F-10 の受け取り側」の記録）。`verification` は BONUS が検証の 1 を通したあとに書き、検証の 2・3 が同じ検査を独立に動かすので、自己申告だけには頼らない。時刻の帯は日本の時刻に固定する。追記だけは S-23 が確かめる: `CHECK_PR_BASE` があるとき、分かれ目の記録の列が今の列の先頭に順も中身もそのまま残っていなければ `S-23: content/updates.json: 追記だけ` の 1 行で失敗にする（`tools/verify/append_only.py`。TC-060。例外を置かない。ADR 0016） |
| ビルドの結果の扱い | `scripts/build-site.sh` は始めに `dist/` を空にして書き、どこかで失敗するか止める合図（EXIT・INT・TERM）で終われば `dist/` を消して失敗で終わる。強制終了では半分の `dist/` が残りうるので、使う側は終了の値が 0 のときだけ `dist/` を使う（`.ai/async.md` 3.2） | 0019 | FR-019 | `[assumed]` ADR の「失敗すれば `dist/` を公開に使わない」を、失敗した `dist/` を残さない形で守り、残りうる強制終了は終了の値で見分ける。図の流れ（生成 → `dist/` → 検査）もそのまま |
| ビルドの結果の検査 | `dist/` のファイルの拡張子を `.html`・`.css`・`.jpg`・`.png`・`.svg` に限り、`<script`・`on…=` の属性・`javascript:`・外の URL を読む `src`／`@import`／`url(`／`<link rel="stylesheet">`・内部の接続先の形（C4 と同じ規則）がないことを確かめる。各 HTML に `<title>`・`<meta name="description">`・`og:title`・`og:description`・`og:image`・`og:url` があることを確かめる。`<form`・`<input` を断る。ページの構成（6 ページのほかの `.html` がない・全ページ同じ 6 項目のナビゲーション・Overview と Developer の値が固有で本文のリンクがそろう）も確かめる（`dist_site.py`。TC-076・TC-077） | 0019 | FR-036・FR-037・NFR-004・NFR-005・NFR-013 | 検査の対象は ADR の決定。拡張子と形の一覧は `[assumed]`: モックが使う種類だけを許し、ほかは失敗にする。OGP の欄は `[assumed]`: FR-036 を同じ検査で受ける。`og:url` の値は G-029 のとおり M1 では確かめず、欄と形（同じホストの `https://`・`og:image` は `.jpg`/`.png`）だけを見る。許す外のリンクは `<a href>` だけ |
| 更新の方式 | 非公開の受け取りの置き場へのコミットで受け、承認したものを公開レポジトリへ移す。公開用 API は作らない | 0014 | FR-031・FR-032 | ADR の決定 |
| `content/` の外の点検 | 取り込みの依頼の実行（検証の 2）で、自動の実行の定義が取り込み先の枝の名前を環境変数 `CHECK_PR_BASE` で渡す。`scripts/check.sh` は、`CHECK_PR_BASE` があれば、枝の名前によらず常に、取り込み先の枝との分かれ目からの差分（`git merge-base`・`git diff --name-only`）に `content/` の外のパスがあれば失敗にする。分かれ目が求められない（取り込み先の枝が写しにない・浅い写しで届かない）ときも失敗にし、黙って通さない。`CHECK_PR_BASE` がない実行（取り込みの依頼でない送り）では動かさない。値が空・`-` で始まる・枝の名前の形でない・枝がないときも失敗にする。枝は `refs/remotes/origin/<名前>` を先に、なければ `refs/heads/<名前>` で解く（タグ・SHA・範囲の形には解かない）。差分は `--no-renames` で、分かれ目から HEAD のコミットまで（作業ツリーの未コミットは数えない）。出力はパスと項目だけで、流量の制限は持たない（読むだけの 1 回の実行） | 0014 | FR-032 | 点検を作り、取り込みの依頼の差分に検証の 2 でかけることは ADR の決定（範囲は狭めない）。動かす条件と値の渡し方は `[assumed]`: 動かすかを決める値を、送る側が変えられない自動の実行の定義（ADR 0014。送る用の認証情報では書けず、変えるにはマスターの承認が要る）だけが渡すので、送る側は枝の名前などで点検を外せない。ただし S-15 は取り込みの依頼の中の `scripts/check.sh` にあるので、依頼が S-15 の段を消せば検証の 2 は書き換えた台本で通る。自動の実行の定義が取り込み先の枝の `scripts/check.sh`（とそれが呼ぶ台本）で S-15 を動かす条件が入って初めて外せなくなる（G-030）。それまでは `content/` の外を変えた取り込みの依頼を秘書の見直しとマスターの承認で止める。ジョブの変更は取り込みの依頼でなく秘書のマージで入るので、`content/` の外を変えても点検にかからない。定義に渡す設定を足すのは M3 の `[外待ち]`（`.ai/gaps.md` G-030。ADR 0021） |
| BONUS 側の手順の文書 | `docs/bonus-update.md` | 0014・0021 | FR-033 | 文書を作ることは ADR の決定。置き場は `[assumed]`（2.3 の理由） |
| 配信 | `dist/` をそのまま置く静的ホスティング（役割の名前）。案 A（独自ドメインなし・年 0 円） | 0019・0014 | FR-038・FR-039・NFR-011・NFR-015 | ADR の決定と OQ-009 の決定。契約とデプロイはマスターの作業（`.ai/gaps.md` G-009） |
| F-10 の範囲 | M1 は受け取り側（契約・検査・反映・記録・手順の文書）まで。BONUS 側の生成と認証情報の発行は M3 | 0021 | FR-031〜FR-034・FR-040 | ADR の決定 |

## 4. あとで決めるもの

M1 の外の細部と外の作業を待つものは ADR にせず、`.ai/gaps.md` の行に置く。

- 本番の URL（OGP の `og:url`・`og:image` の絶対の URL）: ホスティングの契約のあとに決まる。M3 の `[外待ち]`（ADR 0021。G-029）
- 取り込みの依頼の実行で自動の実行の定義が `CHECK_PR_BASE` を渡す設定: マスターか秘書の作業で、M3 の `[外待ち]`（ADR 0021。G-030）
- 取り込みのあとの実行・保護した実行の場・主の枝の保護: 置き場と枝の保護・保護した実行の場の用意は M2、実行の設定と配信は M3（G-022）
- 独自ドメイン: 今は案 A（なし）。切り替えるかはマスターが PS-215 で決める。案 B・C に決めたときの切り替えは M3 の PS-224（G-026）
- IaC（静的ホスティングの設定の宣言のファイル。置き場は `infra/`・差分の確認と適用はマスターの手元。M1 では作らず適用しない。M2 で置き場の説明 `infra/README.md` と点検 S-25（`scripts/checks/infra-safety.sh`）を作った。宣言のファイルは G-093）: ADR 0015・`.ai/environment.md` 5.
