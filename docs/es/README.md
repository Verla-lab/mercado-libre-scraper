<h1 align="center">Mercado Libre Scraper — Products, Prices and Discounts in Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

¿Una oferta del 20 % significa que el precio acaba de bajar? Indica hasta cinco publicaciones autorizadas de Mercado Libre México y sus unidades por paquete. Exporta títulos, precios, descuentos y variaciones a CSV y JSON.

> Pruebas sintéticas y HTTP simulado. API real sin probar. No lee páginas web. No se requieren servicios de verificación ni navegador de pago. No se llama a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme). Confirma permisos, cuotas y costos de la API.

## Inicio rápido

Python 3.12 · Usa una carpeta nueva. Sin dependencias adicionales.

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

MLM1 cuesta 800 MXN frente a una referencia de 1,000 y una captura anterior de 850. El descuento es del 20 %, pero la variación es de −5.88 %. MLM2 no cambió.

MLM3 pasó de cuatro por 800 a dos por 500. El costo unitario subió de 200 a 250. Se omite la variación del paquete.

~~~sh
python3 src/export.py --previous examples/previous.json --out exports/compare
~~~

## API autorizada y límites

Configura MELI_ACCESS_TOKEN con autorización del vendedor. Sustituye los ID de ejemplo y escribe las unidades después de los dos puntos. Son dos consultas por ID, máximo diez, sin búsqueda ni paginación.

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

Compara la misma variante y condiciones. Sin referencia, el descuento es desconocido. No se suman envíos ni cupones personales.

[Previous snapshot](../../examples/previous.json)

## ¿Se requiere un servicio de pago?

No necesitas un plan de CAPTCHA ni navegador de pago.

Sin token, usa el primer ejemplo. Revisa permisos ante 401 o 403 y detente ante 429.

## Responsible Use

Solo datos autorizados. Sin compras ni pujas. Ante verificación, rechazo, redirección, límite o contenido inesperado se detiene sin reintentar. Protege claves y datos personales. Borra los informes privados.

## Testing

~~~sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
~~~

[Engineering review](../../REVIEW.md) · [Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Support](../../SUPPORT.md)

## Conclusion

Distingue la promoción del cambio real. Revisa los cambios de presentación antes de ajustar precios. No se probó una integración en vivo con [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=mercado-libre-scraper&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT License](../../LICENSE)
