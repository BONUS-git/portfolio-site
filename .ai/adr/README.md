# ADR（設計判断の記録）

1 つの判断を 1 つのファイルに: `NNNN-<題>.md`（NNNN は 0001 からの連番）。

ADR は 1 つに決定 1 つ、題は 40 字まで。決定の一部だけを変える・言い方や参照を直すときは、その ADR の変わる所だけを今の決定に書き直す（`採用` の ADR も直してよい。番号・題・状態は変えず、残る決定を別の ADR に写さない）。新しい ADR を作るのは、選んだ案そのものを別の案に変えるときだけ: 古い ADR の状態を `置き換え（→ NNNN）` にし、今の決定として古い番号を指す文書を同じ変更で直す（`.ai/mvp.md` の番号は直さない。変えるとマスターの確認が外れる）。それでも残った古い番号は状態の矢印から今の決定に行けるので、番号を直すためだけの`.ai/gaps.md` の行・チケットを作らない。状態は `提案`・`採用`・`置き換え（→ NNNN）` のどれか 1 行だけ（どの項を変えたかの注記を重ねない）。

```markdown
# NNNN — <題>

- 状態: 採用
- 日付: YYYY-MM-DD

## 背景
## 決定
## 理由
## 代わりの案（選ばなかった理由）
## 影響
```

## 一覧

| ADR | 題 | 状態 |
|---|---|---|
| [0001](0001-deny-list-outside-repo.md) | 拒否の一覧はレポジトリの外に置く | 置き換え（→ 0020） |
| [0002](0002-static-web-site-architecture.md) | Web の静的サイトを外の依存のない生成で作る | 置き換え（→ 0005） |
| [0003](0003-external-waits-outside-m1-done.md) | F-10 の外待ちを M1 の完了にかけない | 置き換え（→ 0006） |
| [0004](0004-update-by-commit-to-repo.md) | 公開用データの更新はレポジトリへのコミットで行う | 置き換え（→ 0007） |
| [0005](0005-static-site-python-stdlib.md) | Web の静的サイトを Python 3.12 の標準ライブラリで作る | 置き換え（→ 0008） |
| [0006](0006-external-waits-outside-m1-done.md) | F-10 の外待ちを M1 の完了にかけない | 置き換え（→ 0009） |
| [0007](0007-update-by-commit-to-repo.md) | 公開用データの更新はレポジトリへのコミットで行う | 置き換え（→ 0014） |
| [0008](0008-static-site-python-stdlib.md) | Web の静的サイトを Python 3.12 の標準ライブラリで作る | 置き換え（→ 0011） |
| [0009](0009-publish-external-waits-to-m2.md) | 公開の作業の外待ちを M2 に向ける | 置き換え（→ 0021） |
| [0010](0010-developer-contact-https-links-only.md) | Developer の連絡先は https のリンクだけにする | 置き換え（→ 0017） |
| [0011](0011-static-site-python-stdlib-build-site.md) | Web の静的サイトを Python 3.12 の標準ライブラリで作る | 置き換え（→ 0012） |
| [0012](0012-static-site-python-stdlib-check-build.md) | 静的サイトの Python 3.12 構成とビルドの確かめ | 置き換え（→ 0013） |
| [0013](0013-static-site-python-3-14-check-build.md) | 静的サイトの Python 3.14 構成とビルドの確かめ | 置き換え（→ 0019） |
| [0014](0014-update-via-private-intake.md) | 公開用データの更新は非公開の置き場で受けて移す | 採用 |
| [0015](0015-iac-declarations-in-infra-dir.md) | 配信の設定は infra/ の宣言のファイルで持つ | 採用 |
| [0016](0016-history-rewrite-personal-and-deny-only.md) | 載せてはいけない値の履歴は個人情報と拒否の語だけ書き換える | 採用 |
| [0017](0017-developer-contact-https-links-ps131.md) | Developer の連絡先は https のリンクだけにする | 採用 |
| [0018](0018-recheck-on-deny-list-change.md) | 拒否の一覧を変えたら手で照合し直し、落ちたら公開を下げる | 採用 |
| [0019](0019-static-site-python-3-14-check-build-ps152.md) | 静的サイトの Python 3.14 構成とビルドの確かめ | 採用 |
| [0020](0020-deny-list-outside-repo-ps138.md) | 拒否の一覧はレポジトリの外に置く | 採用 |
| [0021](0021-publish-external-waits-to-m3.md) | デプロイ前提の外待ちを M3 に向ける | 採用 |
