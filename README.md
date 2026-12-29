<h1 align="center">Mercado Libre Scraper — Products, Prices and Discounts in Python</h1>

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

A filter pack shows 20% off. Did its price actually fall since your last check? Give this tool up to five authorized Mercado Libre Mexico listing IDs and their pack sizes. It reads titles and marketplace prices, then exports CSV and JSON with per-unit costs and two different percentages.

> Synthetic demo and mocked HTTP tested. Live API not tested. No page scraping. No solver or paid browser is required. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) is not called. API access is separate; confirm permissions, quotas and costs with the platform.

## Quick start

Python 3.12 · Use a fresh output folder. No packages to install.

~~~sh
python3 src/export.py --out exports/demo
~~~

[JSON input](examples/fixture.json) → [CSV](examples/report.csv) · [JSON](examples/report.json) · [Run metadata](examples/run.json)

| item_id | pack | price | discount_pct | change_pct | status |
|---|---|---|---|---|---|
| MLM1 | 4 | 800.00 | 20.00 | -5.88 | comparable |
| MLM2 | 4 | 720.00 | 20.00 | 0.00 | comparable |
| MLM3 | 2 | 500.00 | 20.00 | — | pack_changed |
| MLM4 | 4 | 760.00 | — | — | first_seen |
| MLM5 | 4 | 790.00 | — | -5.95 | comparable |

## Read the output

MLM1 is marked down from MXN 1,000 to 800, but the previous observation was 850. The advertised reduction is 20%; the change between observations is only −5.88%. MLM2 has the same 20% discount and no movement. MLM5 fell 5.95% without a reference price.

MLM3 changed from four units at 800 to two at 500. Each unit now costs 250 instead of 200. The report flags the pack change and leaves the percentage change blank. A smaller pack is not a cheaper quote.

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## Authorized API & limits

Use a seller-authorized access token in MELI_ACCESS_TOKEN. Replace each placeholder with your own Mexican item ID and the verified number of units after the colon. No keyword discovery. Each ID costs two read requests; there is no pagination for a single ID. Maximum: five IDs, ten requests.

~~~sh
python3 src/export.py --authorized --item MLM123456789:4 --out exports/first
python3 src/export.py --authorized --item MLM123456789:4 --previous exports/first/report.json --out exports/second
~~~

MLM · GET /items/{id} + GET /items/{id}/sale_price · channel_marketplace

## Fields

| Input | CSV / JSON |
|---|---|
| id · title | item_id · title |
| amount · regular_amount | price · reference |
| (reference − price) / reference × 100 | discount_pct |
| price / pack | unit_price |
| (price − previous) / previous × 100 | change_pct |

Use the same listing, pack, variant and buying conditions. The previous report is a snapshot, not yesterday by definition. A missing reference price means unknown discount, not zero. The marketplace amount excludes any calculation here for shipping, personal coupons or financing.

[Previous snapshot](examples/previous.json)

## Do you need a paid service?

No paid CAPTCHA plan or browser subscription. The two modes have different requirements.

No token: run the first command. HTTP 401/403: check access with the app owner. HTTP 429: stop. For a partial or failed run, do not append guessed prices.

## Responsible Use

Use only approved data. No bids, purchases or writes. Stop on verification, denial, redirects, rate limits or unexpected content; no retries. Never share tokens or personal data. Delete private exports after review.

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](REVIEW.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md)

## Conclusion

Use the change column to spot price moves and the reference discount to study promotions. Verify the source of any price anomaly before changing a listing. This is not a live [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) integration test.

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](LICENSE)
