"""Read-only API client. Offline by default. Python 3.12, standard library."""

import argparse
import csv
import http.client
import json
import os
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HOST = "api.mercadolibre.com"
TOKEN_ENV_NAME = "MELI_ACCESS_TOKEN"
EX = Path(__file__).resolve().parents[1] / "examples"


def ensure(ok, msg="invalid or incomplete response"):
    if not ok:
        raise ValueError(msg)


def read_api(path):
    key = os.environ.get(TOKEN_ENV_NAME, "")
    ensure(
        key
        and key.isascii()
        and key.isprintable()
        and not any(c.isspace() for c in key),
        "missing or malformed access token",
    )
    conn = http.client.HTTPSConnection(HOST, timeout=12)
    try:
        conn.request(
            "GET",
            path,
            headers={"Authorization": "Bearer " + key, "Accept": "application/json"},
        )
        res = conn.getresponse()
        ensure(res.status == 200, "HTTP " + str(res.status) + "; stop for review")
        ensure(
            res.getheader("Content-Type", "").split(";")[0].lower().strip()
            == "application/json",
            "unexpected response type",
        )
        body = res.read(1000001)
        ensure(len(body) <= 1000000, "response too large")
        data = json.loads(body, parse_float=Decimal)
        ensure(
            type(data) is dict
            and not any(
                k in data
                for k in ("error", "errors", "captcha", "challenge", "warnings")
            ),
            "response needs review",
        )
        return data
    finally:
        conn.close()


def money(value):
    ensure(re.fullmatch(r"[0-9]{1,10}(?:[.][0-9]{1,4})?", str(value)))
    number = Decimal(str(value))
    ensure(number > 0)
    return number


def display(value):
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def title(data):
    name = data["title"]
    ensure(
        type(name) is str and name.strip() and len(name) <= 500 and name.isprintable()
    )
    return name.strip()


def cell(v):
    if (
        isinstance(v, str)
        and v.lstrip().startswith(("=", "+", "-", "@"))
        and not re.fullmatch(r"-[0-9]+[.][0-9]{2}", v)
    ):
        return "'" + v
    return v


def local(path):
    ensure(path.is_file() and path.stat().st_size < 2000000, "invalid input file")
    return json.loads(path.read_text(encoding="utf-8"))


FIELDS = "item_id title pack currency price reference discount_pct unit_price change_pct status".split()


def configure(ap):
    ap.add_argument(
        "--item", action="append", help="MLM number and pack count, e.g. MLM123456789:4"
    )
    ap.add_argument(
        "--previous", type=Path, help="earlier report.json for the same products"
    )


def specs(entries):
    ensure(1 <= len(entries) <= 5)
    result = {}
    for item in entries:
        match = re.fullmatch(r"(MLM[0-9]{1,16}):([1-9][0-9]{0,3})", item)
        ensure(match and match[1] not in result)
        result[match[1]] = int(match[2])
    return result


def collect(items, get):
    for key, pack in items.items():
        path = "/items/" + key
        product = get(path)
        ensure(product["id"] == key and product["site_id"] == "MLM")
        yield key, pack, product, get(path + "/sale_price?context=channel_marketplace")


def compare(entries, previous):
    ensure(isinstance(previous, list))
    prior = {r["item_id"]: r for r in previous}
    ensure(len(prior) == len(previous))
    rows = []
    for key, pack, product, sale in entries:
        ensure(sale["currency_id"] == "MXN")
        name = title(product)
        price = money(sale["amount"])
        ref = (
            money(sale["regular_amount"])
            if sale.get("regular_amount") is not None
            else None
        )
        ensure(ref is None or ref >= price)
        old = prior.get(key)
        status = "first_seen"
        change = None
        if old:
            ensure(old["currency"] == "MXN")
            before = money(old["price"])
            if old["pack"] != pack:
                status = "pack_changed"
            elif old["title"] != name:
                status = "check_title"
            else:
                status = "comparable"
                change = display(100 * (price - before) / before)
        rows.append(
            dict(
                item_id=key,
                title=name,
                pack=pack,
                currency="MXN",
                price=display(price),
                reference=display(ref) if ref else None,
                discount_pct=display(100 * (ref - price) / ref) if ref else None,
                unit_price=display(price / pack),
                change_pct=change,
                status=status,
            )
        )
    return rows


def run(args):
    live = bool(args.item)
    ensure(live == args.authorized)
    if live:
        items = specs(args.item)
        old = local(args.previous) if args.previous else []
        entries = collect(items, read_api)
    else:
        data = local(EX / "fixture.json")
        items = specs(data["items"])
        old = local(args.previous or EX / "previous.json")
        entries = collect(items, data["responses"].__getitem__)
    return compare(entries, old), dict(
        mode="api" if live else "demo",
        context="channel_marketplace",
        requests=len(items) * 2 if live else 0,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument(
        "--authorized",
        action="store_true",
        help="confirm API access and data permissions",
    )
    configure(ap)
    args = ap.parse_args()
    try:
        ensure(not args.out.exists(), "choose a new output folder")
        rows, meta = run(args)
        args.out.mkdir(mode=0o700, parents=True, exist_ok=False)
        with (args.out / "report.csv").open("x", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(FIELDS)
            for row in rows:
                w.writerow([cell(row[k]) for k in FIELDS])
        for name, obj in [("report", rows), ("run", dict(meta, rows=len(rows)))]:
            (args.out / (name + ".json")).write_text(
                json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
        print(
            meta["mode"], len(rows), "rows", "partial" if meta.get("more") else "done"
        )
    except (
        OSError,
        TypeError,
        ValueError,
        ArithmeticError,
        http.client.HTTPException,
        KeyError,
        RecursionError,
        IndexError,
        AttributeError,
    ) as exc:
        detail = (
            str(exc)
            if type(exc) is ValueError
            and str(exc).startswith(("HTTP ", "choose a new", "missing or malformed"))
            else "check permission, input, coverage and destination"
        )
        ap.error("STOP: " + detail)


if __name__ == "__main__":
    main()
