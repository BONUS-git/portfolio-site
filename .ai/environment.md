# 開発・検証環境の構築計画（environment）

M1 の開発と検証の環境の計画を書く。書くのはスタックの計画と IaC の設計までで、適用・クラウドの契約・費用のかかる操作はしない
（ホスティングの契約とデプロイはマスターの作業。`.ai/gaps.md` G-009）。外部のサービスや製品は役割の名前で書く（OQ-004 の決定）。
例の値は架空のもの（`example.invalid`・`FAKE-` で始まる語）だけを使う。秘書はこの文書の最後の節の表を読んで、マスターに道具の
用意を頼む（DLG-20）。

## 1. 前提

- 状態が `採用` の ADR だけに拠る: 0020（拒否の一覧はレポジトリの外）・0014（更新は非公開の置き場で受けて移す）・
  0019（静的サイトの Python 3.14 構成とビルドの確かめ）・0021（デプロイ前提の外待ちを M3 に向ける）。
  ADR 0002・0003・0004・0005・0006・0007・0008・0011・0012・0013 は `置き換え（→ 0005）`・`置き換え（→ 0006）`・`置き換え（→ 0007）`・`置き換え（→ 0008）`・`置き換え（→ 0009）`・`置き換え（→ 0014）`・`置き換え（→ 0011）`・`置き換え（→ 0012）`・`置き換え（→ 0013）`・`置き換え（→ 0019）` なので
  前提にしない
- `.ai/architecture.md` 3. 技術選定（処理系・版の固定・テスト・配信）と、`.ai/security.md` 4. 秘密の値・6. 判断を LLM の裁量に
  しない方針（固定の点検 S-01〜S-23）
- 費用と配信の前提は OQ-009 の決定（案 A: 独自ドメインなし・年 0 円）。外待ちは M3（ADR 0021・OQ-028）で、`.ai/gaps.md` G-009・G-030

## 2. スタック

| 項目 | 計画 | 根拠 |
|---|---|---|
| サイトの形 | ビルドのときにだけ HTML を作る静的なサイト。出力は HTML・CSS・画像だけ | ADR 0019 |
| 処理系 | Python 3.14 系。生成・検査・テストを標準ライブラリだけで書き、外の依存（パッケージ）を持たない。依存のマニフェストとロックファイルは置かない | ADR 0019 |
| 版の固定 | 根の `.python-version`（`3.14` の 1 行）の 1 か所。パッチの版は固定しない。`scripts/check.sh`・`scripts/build-site.sh` が Python のコードを動かす前に版を比べ、ないか違えば失敗する。`.python-version` は PS-068 で置いた（`scripts/check-python-version.sh`） | ADR 0019・`.ai/roadmap.md` M1-2 |
| 更新の方式 | 公開用データの更新は非公開の置き場で受けて確かめ、承認したものを公開レポジトリへ移す。公開前検証は BONUS の手元・移した取り込みの依頼のたび・取り込みのあとの 3 か所で動く | ADR 0014 |
| テスト | `unittest`（`tests/test_*.py`）と、既存のシェルのテスト（`tests/*.test.sh`）。どちらも `scripts/check.sh` から動かす | ADR 0019・`.ai/architecture.md` 3. |
| シェル | 台本は POSIX の `sh` で書く | `[assumed]` |
| 版管理 | `git`。`scripts/check.sh` の S-01 が `git rev-parse`・`git ls-files` を、S-16 が `git ls-files -z` を使い、S-15 が `git merge-base`・`git diff` を使い、S-23 が `git cat-file` を使う | `.ai/security.md` 6. |

`[assumed]` の理由:

- シェルを POSIX の `sh` にする: 既存の `scripts/check.sh` と `tests/check-deny-list.test.sh` と同じで、手元と確認の環境の
  どちらにも OS に含まれる。OS に含まれ `--version` で版を確かめられないので、最後の節の表には載せない
- パッチの版を固定しない: ADR 0019 の版の固定は主版（3.14 系）で、標準ライブラリだけなのでパッチの違いで結果が変わりにくい。
  確認の環境に合わせて入れ直す手間を減らす

## 3. ローカルでの生成と検証

- 拒否の一覧の点検のテスト（`tests/check-deny-list.test.sh`）は、利用者の git の設定と `TMPDIR` を読まずに動き、結果を JUnit XML で
  `test-results/` に書く。`test-results/` はレポジトリに入れない（`.gitignore`）
- 確かめの入口は `sh scripts/check.sh` の 1 つ。ネットワークなし・環境変数なしで通る（`CLAUDE.md`・NFR-007）
- ビルドの入口は `sh scripts/build-site.sh`。版の点検 → 公開前検証 → ページの生成（`dist/`）→ ビルドの結果の検査の順に
  動き、失敗すれば `dist/` を消して失敗で終わる（`.ai/architecture.md` 2.1）
- ビルドの確かめは `sh scripts/build.sh`（ADR 0019）。一時の木に部品を写し、偽の一覧で `build-site.sh` を動かして出力ごと捨てる。
  レポジトリの `dist/` は作らず、外の `DENY_LIST_FILE` は使わない。手元では `.python-version` の版の処理系が `PATH` になければ
  「版の点検: …」で失敗する（手元では `brew` を呼ばない）
- 拒否の一覧は、手元では偽の一覧 `tests/fixtures/deny-list.fake.txt` だけを使う。`scripts/check.sh` は自分で `DENY_LIST_FILE` に
  そのパスを渡す。本物の一覧は手元のレポジトリに置かない（ADR 0020）
- `content/` に知らないファイルがあると公開前検証が失敗する（置けるのは 6 つの JSON と `content/text/*.md` だけ。`.ai/api.md` 3.2）。
  `.gitignore` で無視される `.DS_Store` なども数えるので、消してから動かす
- `dist/` はレポジトリに入れない（`.ai/architecture.md` 2.3）

## 4. CI の計画

- push のたびに `scripts/check.sh` が動く（検証の 2。ADR 0014）。自動の実行の定義のファイルは秘書が持ち、ジョブは書かない・変えない
  （`CLAUDE.md`）。確かめることを足すときは `scripts/check.sh` に足す
- ジョブからは確認の環境を確かめられない（`.github/workflows/check.yml` は秘書が持ち、ジョブは読み書きしない）。
  確認の環境の `python3` の 3.14 系は、最後の節の表の CI の行が持つ（決まった形が `.python-version` から `actions/setup-python` で入れる）。
  CI に 3.14 系がなければ、`scripts/check.sh` の版の点検が理由を出して失敗し、秘書が確認の環境を直すか、版を変える新しい ADR で ADR 0019 を置き換える。
  PS-068 は CI の `python3` を待たない（ADR 0019）
- ビルドの段（ADR 0019）: `check`（ubuntu）が通ったあと、`scripts/build.sh` があるので macOS の `build` の段が `sh scripts/build.sh` を動かす。
  確認の環境の決まった形は両方のジョブで `actions/setup-python` を使うので、`python3` は `.python-version` の版になる。入らない場合に備え、`scripts/build.sh` が
  `.python-version` の版の処理系を、`PATH` の `python3`・`python<版>`・`RUNNER_TOOL_CACHE` の順に探し、なければ `CI=true` のときだけ
  `brew install python@<版>` で入れる（手元では入れない）。合うものがなければ版の点検が失敗する。ubuntu の `check.sh` は一時の木で
  `build-site.sh`（TC-022・TC-050）と `build.sh`（TC-070）を動かし、macOS の `sh`・`mktemp`・`cp` でのビルドは `build` の段だけが確かめる。
  段が緑かは push のあとにしか確かめられない（48b0256 の push で緑。G-070）。本物の一覧でのビルドは CI で確かめない（M3・G-022）
- 取り込みの依頼の実行で `CHECK_PR_BASE` を渡す設定は、マスターか秘書の作業（`.ai/gaps.md` G-030）
- 取り込みのあとに本物の一覧で `scripts/build-site.sh` を動かし、通ったら配信する実行は M3（`.ai/gaps.md` G-022）
- push のたびに動く `scripts/check.sh` は秘密の値を使わない（偽の一覧だけ）。本物の拒否の一覧の用意と秘密の値の置き場への登録は
  マスターの作業（`.ai/gaps.md` G-013）で、それを読む実行は M3（G-022。`.ai/security.md` 4.）

## 5. IaC の設計

この節は計画だけで、適用しない。クラウドの契約・アカウントの作成・費用のかかる操作もしない。

方針 `[assumed]`:

- 配信の置き場は静的ホスティング（役割の名前）。その設定（配信する置き場・HTTPS だけで配る・独自ドメインなし）を、手で画面から
  変えるのでなく、宣言の形のファイルにしてレポジトリで差分を読めるようにする
- 配信するのは `scripts/build-site.sh` の終了の値が 0 だった `dist/` だけ（`.ai/async.md` 3.2）。閲覧のときにサーバー側の処理を持たない
  （NFR-003・NFR-013）
- 案 A（OQ-009 の決定）なので、独自ドメインと DNS の設定は持たない。URL はホスティングが与える名前で、M1 の間は
  `https://example.invalid/` を置く（`.ai/gaps.md` G-029）
- 宣言のファイルには秘密の値・実在のアカウントの ID・ドメインを書かない。要る値は、名前だけを書いて置き場はレポジトリの外にする
  （`.ai/security.md` 4.）

細部は ADR 0015 で決めた `[assumed]`:

- 置き場と形: レポジトリ直下の `infra/` の宣言のファイル。秘密の値・実在のアカウントの ID・ドメインは書かず、状態のファイルは
  レポジトリの外に置く。BONUS の送りの範囲（`content/` だけ）の外
- 道具: 宣言型の構成管理の道具（役割の名前）。宣言の文法の確認がオフラインで動き、差分の確認と適用が別の命令で、状態を
  レポジトリの外に置ける無料のもの。製品と版はマスターが契約を待たずに決める（PS-216）。道具が決まり、それを使う実装のチケット（G-091）ができるまで、
  下の「マスターが用意するもの」の表には行を足さない
- 適用する者と場所: 宣言の文法の確認（ネットワークも認証情報もなし）はジョブと CI が動かす。差分の確認と適用はマスターの
  手元だけで、ジョブも CI も行わず、設定を変える認証情報を自動の実行の環境に置かない

M1 では IaC のファイルを作らず、使わない（配信は M3 の外待ちで、契約とデプロイはマスターの作業。G-009・ADR 0021）。ファイルを
作るのは M2 の実装のチケット（`.ai/gaps.md` G-091）。配信のあとの監視と戻し方・リージョンは `.ai/deploy/readiness.md` の準備の表のとおり（`.ai/gaps.md` G-054）: リージョンはホスティングの既定、
処理の監視は置かず、戻すときは打ち消すコミットと `dist/` の配り直し。

## マスターが用意するもの

| 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット |
|---|---|---|---|---|
| `python3` | `3.14`（ADR 0019） | ジョブ | `python3 --version` | PS-068 |
| `python3` | `3.14`（ADR 0019） | CI | `python3 --version` |  |
| `git` | `2` `[assumed]`（`scripts/check.sh` が `git rev-parse`・`git ls-files` を使い、S-15 が `git merge-base` を、S-23 が `git cat-file` を使う） | ジョブ | `git --version` |  |
| `git` | `2` `[assumed]`（同上） | CI | `git --version` |  |

- 秘書はこの表を読んで、マスターに道具の用意を頼む（DLG-20）。行は道具と場所ごとに 1 行。場所は `ジョブ` か `CI`、
  確かめ方は `` `<道具> --version` ``、待つチケットは `PS-NNN` か空にする
- ジョブの `python3` を待つのは M1-2 の最初の実装のチケット PS-068。CI の `python3` は M1-2 の前提にしないので、待つチケットは空。
  `git` は今の `scripts/check.sh` が使うので、待つチケットはない
- この表の形（最後の `## ` の節であること・5 列の見出し・データの行の列の数・場所・確かめ方・待つチケットの形）は
  `scripts/check.sh` の S-17 が確かめ、その通る形と失敗する形は `tests/check-environment.test.sh`（S-18。TC-051・TC-052）が確かめる
  （`.ai/security.md` 6.）
- レポジトリの設定（作業の枝の自動の削除など）は道具ではなく `--version` で確かめられないので、この表に行を足さない。
  マスターの用意は `.ai/deploy/readiness.md` の準備の表に置く（G-033）
