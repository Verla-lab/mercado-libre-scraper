<h1 align="center">Mercado Libre Scraper — Products, Prices and Discounts in Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](README.md) · [한국어](../../docs/ko/README.md)

## Introduction

O desconto de 20% é uma queda recente? Informe até cinco anúncios autorizados do Mercado Libre México e suas quantidades por pacote. Exporte títulos, preços, descontos e variações em CSV e JSON.

> Dados sintéticos e HTTP simulado. API real não testada. Não lê páginas da web. Não exige verificação paga nem navegador pago. Não chama [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme). Confirme permissões, cotas e custos da API.

## Início rápido

Python 3.12 · Use uma pasta nova. Sem dependências adicionais.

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

## Resultados

MLM1 custa 800 MXN, com referência de 1.000 e preço anterior de 850. O desconto é de 20%, mas a variação foi de −5,88%. MLM2 não mudou.

MLM3 mudou de quatro por 800 para dois por 500. O valor unitário subiu de 200 para 250. A variação do pacote fica em branco.

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## API autorizada e limites

Defina MELI_ACCESS_TOKEN com autorização do vendedor. Substitua os IDs e a quantidade após os dois pontos. São duas consultas por anúncio e dez no máximo, sem busca ou paginação.

~~~sh
python3 src/export.py --authorized --item MLM123456789:4 --out exports/first
python3 src/export.py --authorized --item MLM123456789:4 --previous exports/first/report.json --out exports/second
~~~

MLM · GET /items/{id} + GET /items/{id}/sale_price · channel_marketplace

## Campos

| Input | CSV / JSON |
|---|---|
| id · title | item_id · title |
| amount · regular_amount | price · reference |
| (reference − price) / reference × 100 | discount_pct |
| price / pack | unit_price |
| (price − previous) / previous × 100 | change_pct |

Compare a mesma variante nas mesmas condições. Sem referência, o desconto é desconhecido. O cálculo não inclui frete nem cupons pessoais.

[Previous snapshot](../../examples/previous.json)

## É necessário pagar?

Sem plano pago de CAPTCHA ou navegador.

Sem token, use o primeiro exemplo. Confira permissões em 401 ou 403 e pare em 429.

## Responsible Use

Use apenas dados autorizados. Sem compras ou lances. Verificação, recusa, redirecionamento, limite ou conteúdo inesperado interrompem a execução sem nova tentativa. Proteja chaves e dados pessoais. Exclua relatórios privados.

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](../../REVIEW.md) · [Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Support](../../SUPPORT.md)

## Conclusion

Separe o desconto da variação entre coletas e confira a embalagem antes de mudar o preço. Não houve teste real de integração com [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](../../LICENSE)
