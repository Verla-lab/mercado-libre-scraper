<h1 align="center">Mercado Libre Scraper — Products, Prices and Discounts in Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](README.md)

## Introduction

20% 할인이 실제 가격 하락일까요? Mercado Libre 멕시코에서 승인된 상품 ID 최대 5개와 포장당 수량을 입력하면 제목, 가격, 할인율과 변동률을 CSV와 JSON으로 내보냅니다.

> 가상 데이터와 모의 HTTP만 검증했습니다. 실제 API는 미검증이며 웹 페이지를 수집하지 않습니다. 유료 인증 서비스나 브라우저는 필요하지 않습니다. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) 호출은 없습니다. API 권한, 한도 및 요금을 확인하세요.

## 빠른 시작

Python 3.12 · 새 출력 폴더를 사용하세요. 추가 패키지가 필요 없습니다.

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

## 결과 해석

MLM1은 기준가 1,000 MXN, 현재가 800, 이전가 850입니다. 할인율은 20%지만 이전 대비 −5.88%입니다. MLM2는 그대로입니다.

MLM3은 4개 800에서 2개 500으로 바뀌어 개당 가격이 200에서 250으로 올랐습니다. 포장 변동률은 비워 둡니다.

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## 승인된 API와 한도

판매자 승인 토큰을 MELI_ACCESS_TOKEN에 설정하세요. 예시 ID와 콜론 뒤 수량을 바꾸세요. ID당 2회, 최대 10회 조회하며 검색이나 페이지 이동은 없습니다.

~~~sh
python3 src/export.py --authorized --item MLM123456789:4 --out exports/first
python3 src/export.py --authorized --item MLM123456789:4 --previous exports/first/report.json --out exports/second
~~~

MLM · GET /items/{id} + GET /items/{id}/sale_price · channel_marketplace

## 필드

| Input | CSV / JSON |
|---|---|
| id · title | item_id · title |
| amount · regular_amount | price · reference |
| (reference − price) / reference × 100 | discount_pct |
| price / pack | unit_price |
| (price − previous) / previous × 100 | change_pct |

동일 옵션과 조건으로 비교하세요. 기준가 누락은 할인율 미상입니다. 배송비와 개인 쿠폰은 제외합니다.

[Previous snapshot](../../examples/previous.json)

## 유료 서비스가 필요한가요?

유료 CAPTCHA 서비스나 브라우저는 필요 없습니다.

토큰이 없으면 첫 예제를 사용하세요. 401이나 403은 권한을 확인하고 429에서는 중단하세요.

## Responsible Use

승인된 데이터만 사용합니다. 입찰과 구매는 하지 않습니다. 인증, 거부, 리디렉션, 한도 초과 또는 예상 밖 응답 시 재시도 없이 중단합니다. 개인정보와 토큰을 보호하고 검토 후 삭제하세요.

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](../../REVIEW.md) · [Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Support](../../SUPPORT.md)

## Conclusion

할인율과 변동률을 구분하고 가격 조정 전에 포장을 확인하세요. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme) 실서비스 연동 검증이 아닙니다.

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](../../LICENSE)
