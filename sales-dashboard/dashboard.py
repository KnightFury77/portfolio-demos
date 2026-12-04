"""Turn a sales CSV (date,product,quantity,price) into a one-file HTML dashboard.

Usage: python dashboard.py sales.csv dashboard.html
"""
import csv
import html
import sys
from collections import defaultdict


def summarise(rows):
    by_day, by_product, units = defaultdict(float), defaultdict(float), 0
    for line, row in enumerate(rows, start=2):
        try:
            qty, price = int(row["quantity"]), float(row["price"])
            day, product = row["date"].strip(), row["product"].strip()
        except (KeyError, TypeError, ValueError, AttributeError) as error:
            raise ValueError(f"line {line}: bad or missing value ({error})") from None
        by_day[day] += qty * price
        by_product[product] += qty * price
        units += qty
    return {
        "revenue": sum(by_day.values()),
        "units": units,
        "days": sorted(by_day.items()),
        "products": sorted(by_product.items(), key=lambda item: -item[1]),
    }


def bars(pairs):
    top = max((value for _, value in pairs), default=0) or 1
    return "".join(
        f'<div class="row"><span>{html.escape(name)}</span>'
        f'<i style="width:{max(value, 0) / top * 100:.1f}%"></i><b>₹{value:,.0f}</b></div>'
        for name, value in pairs
    )


def render(data):
    best = data["products"][0][0] if data["products"] else "-"
    cards = [("Revenue", f"₹{data['revenue']:,.0f}"), ("Units sold", f"{data['units']:,}"), ("Best seller", best)]
    card_html = "".join(f'<div class="card"><small>{k}</small><h2>{html.escape(v)}</h2></div>' for k, v in cards)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Sales dashboard</title>
<style>
body{{font:15px system-ui,sans-serif;background:#f4f6fb;color:#1c2333;max-width:960px;margin:auto;padding:20px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}}
.card{{background:#fff;border-radius:12px;padding:16px;margin-bottom:14px}} h2,h3{{margin:6px 0}}
.row{{display:grid;grid-template-columns:130px 1fr 90px;gap:10px;align-items:center;margin:7px 0}}
.row i{{display:block;height:14px;background:#4667d9;border-radius:4px}} .row b{{text-align:right}}
</style>
<h1>Sales dashboard</h1><div class="cards">{card_html}</div>
<div class="card"><h3>Revenue by day</h3>{bars(data['days'])}</div>
<div class="card"><h3>Revenue by product</h3>{bars(data['products'])}</div>
</html>"""


def main(argv):
    if len(argv) != 3:
        sys.exit(__doc__)
    with open(argv[1], newline="", encoding="utf-8-sig") as source:
        try:
            data = summarise(csv.DictReader(source))
        except ValueError as error:
            sys.exit(f"{argv[1]}: {error}")
    with open(argv[2], "w", encoding="utf-8") as target:
        target.write(render(data))
    print(f"Wrote {argv[2]}")


if __name__ == "__main__":
    main(sys.argv)
