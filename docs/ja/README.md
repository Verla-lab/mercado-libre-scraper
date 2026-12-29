<h1 align="center">Mercado Libre Scraper — Products, Prices and Discounts in Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

メキシコの Mercado Libre 商品は本当に値下がりしたのでしょうか。許可された商品 ID と入数を最大5件指定し、商品名、価格、単価、割引率と前回比を CSV と JSON に出力します。

> 合成データと模擬通信のみ検証済み。実 API は未検証。画面取得はしません。 有料ブラウザや認証代行は不要で、[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) は呼びません。API の許可、料金、上限は別途確認してください。

## 起動

Python 3.12 · 新規フォルダを指定します。追加パッケージは不要です。

~~~sh
python3 src/export.py --out exports/demo
~~~

[JSON input](../../examples/fixture.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json) · [Run metadata](../../examples/run.json)

| item_id | pack | price | discount_pct | change_pct | status |
|---|---|---|---|---|---|
| MLM1 | 4 | 800.00 | 20.00 | -5.88 | comparable |
| MLM2 | 4 | 720.00 | 20.00 | 0.00 | comparable |
| MLM3 | 2 | 500.00 | 20.00 | — | pack_changed |
| MLM4 | 4 | 760.00 | — | — | first_seen |
| MLM5 | 4 | 790.00 | — | -5.95 | comparable |

## 結果の見方

MLM1 は参考価格 1,000 MXN、現在 800、前回 850。表示上は20%引きですが、前回比は−5.88%です。MLM2 は変化なし。

MLM3 は4個800から2個500に変更。単価は200から250になり、入数が違うため前回比は空欄です。

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## 許可された API と制限

販売者の許可を得たトークンを MELI_ACCESS_TOKEN に設定し、例を自分の ID とコロン後の入数に置換します。検索ではなく ID 指定で各2回、最大10回の読み取り。ページ送りはありません。

~~~sh
python3 src/export.py --authorized --item MLM123456789:4 --out exports/first
python3 src/export.py --authorized --item MLM123456789:4 --previous exports/first/report.json --out exports/second
~~~

MLM · GET /items/{id} + GET /items/{id}/sale_price · channel_marketplace

## 項目

| Input | CSV / JSON |
|---|---|
| id · title | item_id · title |
| amount · regular_amount | price · reference |
| (reference − price) / reference × 100 | discount_pct |
| price / pack | unit_price |
| (price − previous) / previous × 100 | change_pct |

同じ商品、仕様と購入条件で比較します。参考価格がなければ割引率は不明です。送料や個別クーポンは含みません。

[Previous snapshot](../../examples/previous.json)

## 有料サービスは必要ですか？

有料認証やブラウザ契約は不要です。

鍵がなければ最初の例を実行します。401・403 は権限を確認し、429 は停止します。

## Responsible Use

許可済みデータのみ。入札や購入はしません。認証、拒否、転送、制限、異常時は停止し再試行しません。個人情報と鍵は共有せず、確認後に削除します。

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](../../REVIEW.md) · [Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Support](../../SUPPORT.md)

## Conclusion

前回比と参考価格からの割引を分け、価格改定の前に仕様を確認します。 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) の実機検証ではありません。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](../../LICENSE)
