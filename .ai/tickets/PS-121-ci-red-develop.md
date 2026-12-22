# PS-121 develop の CI を緑に戻す
状態: done
M: M1
種類: 指摘の対応
担当: ジョブ

## 目的

develop の最後のマージのコミット（a4e6865）で CI（GitHub Actions。`.github/workflows/check.yml`）が赤いので、緑に戻す。
この変更は CI を緑に戻す 1 つのことだけにする。

## develop の木の結果

- `scripts/prepare.sh` は develop にない。CI の `prepare` の段は `if [ -f scripts/prepare.sh ]` で何もしない。`scripts/checks/` もない
- `check` ジョブ（ubuntu）: `sh scripts/check.sh` はネットワークなしで通る（401 件。最後の行 `check: ok`）。この段は赤くない
- `build` ジョブ（macOS）: `check` の出力が `scripts/build.sh` の有無を渡し、あれば `sh scripts/build.sh` を動かす。develop には
  `scripts/build.sh` があるので、この段が動き、赤くなる（下の原因）
- `assets/background.jpg` は develop にない（PS-093 が秘書の `.secretary-moves.json` の `copy` で置く）。develop の木では TC-041 の
  テストは落ちない。置かれた木では落ちる（下の原因）

## 原因

落ちた段は `build` ジョブの `build` の手順（`sh scripts/build.sh`）。理由は 2 つ重なる。どちらも `scripts/build.sh` が CI の
決まった形の名前だったため。

1. 一覧が渡らない: CI の決まった形は `DENY_LIST_FILE` を渡さずに `scripts/build.sh` を動かす。ビルドの入口は、一覧が渡らなければ
   公開のためかによらず終了の値 2 で断る（ADR 0001・S-12。`DENY_LIST_FILE: 渡っていない`。テストは
   `test_tc050_not_passed_is_refused`）。本物の一覧は M2 の取り込みのあとの実行（G-022）にだけ渡る
2. 版の点検: `scripts/build.sh` は最初に `scripts/check-python-version.sh` を動かし、macOS の `python3` が `.python-version` の
   3.12 と違えば、一覧の前にそこで落ちる（macOS の環境の `python3` の版はジョブから確かめられない）

ログはジョブから読めない（`gh` もネットワークもない）。上は、`scripts/build.sh` と `check.yml` を読み、一覧なしで動かした
ときの断り方（TC-050）で確かめた原因。

その他に見つけたもの:

- TC-041 の 2 件（`test_tc041_required_image_as_directory_or_symlink_fails` の `FileExistsError`・
  `test_tc041_without_flag_missing_image_still_passes` の `assertFalse` の失敗）: `assets/background.jpg` が置かれた木で起きる
  （モックの画像を一時の木の `assets/background.jpg` に写して動かすと再現した）。`generate` が `assets/` のファイルを出力へ
  写し、テストは本物の `assets/` で作った出力を使うので、「画像のない出力」を前提にした 2 件が、前提を自分で作っていなかった。
  一時ディレクトリの使い回しや二重の書き込みではない（`setUp` は毎回新しい一時ディレクトリを作る）
- `使い方: python3 -m tools.verify <content>` の行: テストの失敗ではない。`test_tc005_bad_usage_exits_2`・
  `test_tc016_missing_schema_dir_exits_2` が `tools.verify.__main__.main` を同じプロセスで呼び、標準エラーを捕まえていなかったので
  ログに出ていた。`test_tc018_unreadable_files_fail` の `JUnit が読めない` の行も同じ形。失敗の行と見分けがつかず、読み違いにつながる

## 修正

- ビルドの入口を `scripts/build.sh` から `scripts/build-site.sh` に変える（ADR 0011。ADR 0008 を置き換える）。中身は同じ。
  `scripts/build.sh` がなくなるので、CI の決まった形は `build` ジョブを飛ばし、`check` ジョブだけが動く。
  ADR 0001 の断る条件は弱めず、`.github/workflows/check.yml` は変えない
  - 旧 `scripts/build.sh` はこの変更の中で削除した（`.secretary-moves.json` は使わない）
  - 名前を使う `tests/support.py`（`TempBuildTree`。TC-022・TC-050）・`tests/test_tc050_build_list_file.py`・`tools/` のコメント・
    `.ai/` の文書（api・architecture・async・db・environment・features・gaps・open-questions・requirements・roadmap・security・
    test-plan・deploy・design・図・ADR 0007）を同じ名前にそろえた。この変更で触った文書の「ADR 0008」の参照は、決定を引き継いだ
    ADR 0011 に直した。ADR 0008 などの置き換え済みの ADR と、過去のチケット・見直し・経緯を書いた行は当時の記録なので直さない。
    触っていない文書（`.ai/design/notes.md`・`.ai/diagrams/usecase-site.md`）の参照は G-069 に残した
- `tests/test_tc041_ogp.py`: 各テストが画像のない出力から始める（`_drop_built_image`）。期待値は変えない。
  `assets/` に画像があっても同じ結果になることを `test_tc041_missing_image_cases_hold_when_assets_has_image` で確かめる
- `tests/test_tc005_schema_failures.py`・`tests/test_tc016_verify_entry.py`・`tests/test_tc018_test_list.py`: 標準エラーを捕まえ、
  使い方の行・`JUnit が読めない` の中身を確かめる（期待値を強めただけ。テストの名前は変えない）
- `tests/test_tc069_build_entry_name.py`（TC-069。`.ai/tests/test-plan.md` と `.ai/roadmap.md` 4. に行を足した）: `scripts/build.sh` が
  ないこと、`scripts/build-site.sh` が通常のファイルであること。`scripts/check.sh` の `run_tests` から動くので、`scripts/check.sh` は
  変えない
- `scripts/check.sh` と `scripts/checks/` は変えていない（`scripts/checks/` はもともとない）

## 再発防止

- 秘書の CI の決まった形は、`scripts/build.sh` があると macOS で一覧なしに動かす。本物の一覧が要るビルドの入口は、その名前にしない
  （`scripts/build-site.sh`）。これは TC-069 のテストが `scripts/check.sh` から確かめる（`scripts/build.sh` が置かれると ubuntu の
  `check` ジョブも赤くなる）
- テストは、秘書が写すファイル（`assets/` の画像など）があるかどうかに結果を頼らず、前提を自分で作る
- 同じプロセスで入口の `main` を呼ぶテストは、標準エラーを捕まえて中身を確かめる
- `develop` の赤は、ジョブ（`check`・`build`）ごとに、その木の入口（`check.sh`・`build-site.sh`）を読んで原因を分ける

## 範囲

- 変える: ビルドの入口（`scripts/build-site.sh`。旧 `scripts/build.sh` の削除）・その名前を使うテストと `tools/` のコメント・`.ai/` の文書
  （上の修正の一覧）・ADR 0011（新規）・ADR 0008 の状態と ADR の一覧・テスト（TC-041・TC-005・TC-016・TC-018 の直しと TC-069 の追加）・
  このチケット・`.ai/INDEX.md`・`.ai/tests/test-plan.md`・`.ai/roadmap.md` 4.
- 変えない: `scripts/check.sh`・`.github/`・`assets/`・`.ai/status.md`・`.ai/mvp.md`・`.ai/retros.md`、PS-093・PS-097・PS-099 の範囲
  （背景の画像を置く・スクリーンショットの確かめ・og:image の実在の点検の組み込み）。`tests/test_tc041_ogp.py` は、PS-093 の範囲にある
  「テストを直す」行の内容を、CI の原因としてこの変更で先に済ませた（PS-093 のチケットは変えない）
- テストを消す・skip にする・期待値を緩めることはしない

## 依存

なし

## 受け入れ確認

- [x] develop で落ちていた段（`build` ジョブの `sh scripts/build.sh`）と、その原因（一覧が渡らない・版の点検）が「原因」の節に書かれている。
      `check` ジョブは通ること、`scripts/prepare.sh` がないことも「develop の木の結果」に書かれている。画像が置かれた木で落ちる TC-041 の
      2 件の名前と原因、使い方の行の出どころも「原因」の節にある
- [x] `sh scripts/check.sh` がネットワークなしで通り（最後の行が `check: ok`）、`test-results/` の JUnit XML に failure・error・skipped がない
- [x] `scripts/build.sh` がなくなり、`scripts/build-site.sh` が TC-050・TC-022 で動く。`scripts/build.sh` がないことは TC-069 が確かめる
- [x] 地図 `.ai/INDEX.md` に PS-121 の行がある
