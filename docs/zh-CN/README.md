<h1 align="center">Mercado Libre 商品数据采集工具｜用 Python 导出商品、价格和折扣</h1>

[English](../../README.md) · [简体中文](README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

商品卡写着八折，你需要跟着降价两成吗？给工具一至五个获准查询的 Mercado Libre 墨西哥站商品编号和每包件数，它会读取商品标题及渠道售价，导出 CSV 和 JSON，分开列出促销折扣、两次报价变化和单件价格。

> 已测试合成样本和模拟请求，未实测线上 API，不抓取网页。 本工具无需验证码求解服务或付费浏览器，不调用 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme)。平台 API 的权限、配额和费用需单独确认。

## 快速开始

Python 3.12 · 每次指定新的输出目录，无需安装第三方依赖。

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

## 结果怎么看

MLM1 的参考价是 1,000 比索，现价 800，但上次报价是 850。促销折扣为 20%，两次实际报价只下降了 5.88%。MLM2 同样标八折，却没降价。没有参考价的 MLM5 反而降了 5.95%。

MLM3 从四件装 800 变成两件装 500，单件从 200 上涨到 250。程序会标记包装变化，留空整包涨跌幅。若只看整包价格，很容易把缩小包装误认作降价。

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## 授权查询和限制

在本地环境变量 MELI_ACCESS_TOKEN 中配置卖家授权令牌。把命令里的示例编号换成自己获准读取的墨西哥站商品编号，冒号后是人工核对的每包件数。按编号读取，不搜索全站。每个编号发起两次只读请求，无需翻页，最多五个编号、十次请求。

~~~sh
python3 src/export.py --authorized --item MLM123456789:4 --out exports/first
python3 src/export.py --authorized --item MLM123456789:4 --previous exports/first/report.json --out exports/second
~~~

MLM · GET /items/{id} + GET /items/{id}/sale_price · channel_marketplace

## 字段说明

| Input | CSV / JSON |
|---|---|
| id · title | item_id · title |
| amount · regular_amount | price · reference |
| (reference − price) / reference × 100 | discount_pct |
| price / pack | unit_price |
| (price − previous) / previous × 100 | change_pct |

前后两次要核对同一刊登、变体、包装和购买条件。上次报价不一定是昨天的价格。参考价缺失表示折扣未知，不等于零。未计算运费、个人优惠券或分期成本。

[Previous snapshot](../../examples/previous.json)

## 需要付费服务吗？

不需要购买验证码服务或浏览器套餐。离线演示和授权查询的前提不同。

没有令牌时运行首条命令。401 或 403 请找应用负责人核对权限，429 则暂停。上次的输出目录不能重复使用。若数据不全或请求失败，不能据此判断商品下架。

## Responsible Use

仅使用获准的数据。不出价、不购买、不写入平台。遇到验证、拒绝、跳转、限流或异常内容即停止，不自动重试。勿分享令牌或个人资料，复核后删除非公开导出物。

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](../../REVIEW.md) · [Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Support](../../SUPPORT.md)

## Conclusion

看是否真的降价，查两期变化；看促销展示，查参考折扣。调整自己的报价前，先复核包装或标题有变化的记录。 本示例不代表 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) 的线上集成测试。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](../../LICENSE)
