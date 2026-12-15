# 偽の環境の計画（tests/check-environment.test.sh の通る例）

## 1. 前提

- 架空の例。コードのブロックの中の見出しは数えない

```
## コードのブロックの中の見出し
```

## マスターが用意するもの

| 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット |
|---|---|---|---|---|
| `faketool` | `1` | ジョブ | `faketool --version` | PS-999 |
| `faketool` | `1` | CI | `faketool --version` |  |

- 架空の道具だけを書く
