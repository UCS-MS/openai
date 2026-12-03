#!/usr/bin/env python3
"""Work out the inventory dashboard numbers a second, independent way.

Prints the same four things the dashboard shows (tiles, reorder list, slow movers, top
sellers) as plain text, so a person can compare them with the page.

Run from this folder, on the sample boutique data:
    python3 -I check_numbers.py
On your own files:
    python3 -I check_numbers.py path/to/products.csv path/to/sales.csv
Add --json to print the numbers as JSON (used to compare with the page's own code).

Rules (same as the page):
  * "Last 4 weeks" = the newest week in the sales file and the 3 weeks before it.
  * Reorder now = on_hand <= reorder_point. Weeks left = on_hand / (units in last 4 weeks / 4).
  * Slow mover = on_hand > 0 and 2 or fewer units sold in the last 4 weeks.
  * Top sellers = most units in the last 4 weeks (ties broken by SKU).
Tool by UCS. Apache 2.0. Standard library only.
"""
import csv
import datetime
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "sample-data", "gift-boutique"))


def cents(text):
    text = text.strip().replace("$", "").replace(",", "")
    whole, _, frac = text.partition(".")
    return int(whole) * 100 + int((frac + "00")[:2])


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def calculate(products_path, sales_path):
    products = read_rows(products_path)
    sales = read_rows(sales_path)
    by_sku = {p["sku"].strip(): p for p in products}

    weeks = sorted({s["week_starting"].strip() for s in sales})
    latest = datetime.date.fromisoformat(weeks[-1])
    cutoff = (latest - datetime.timedelta(days=21)).isoformat()

    units4, rev4, last_sold = {}, {}, {}
    cat_week = {}
    categories = sorted({p["category"].strip() for p in products})
    for c in categories:
        cat_week[c] = {w: 0 for w in weeks}
    for s in sales:
        sku, week = s["sku"].strip(), s["week_starting"].strip()
        if sku not in by_sku:
            continue
        units = int(s["units_sold_in_store"]) + int(s["units_sold_online"])
        cat_week[by_sku[sku]["category"].strip()][week] += units
        if week >= cutoff:
            units4[sku] = units4.get(sku, 0) + units
            rev4[sku] = rev4.get(sku, 0) + cents(s["revenue"])
        if units > 0 and week > last_sold.get(sku, ""):
            last_sold[sku] = week

    stock_value = sum(int(p["on_hand"]) * cents(p["unit_cost"]) for p in products)
    total_units4 = sum(units4.get(p["sku"].strip(), 0) for p in products)

    reorder = []
    for p in products:
        sku = p["sku"].strip()
        on_hand, point = int(p["on_hand"]), int(p["reorder_point"])
        if on_hand <= point:
            u = units4.get(sku, 0)
            # weeks left in tenths, rounded half up: on_hand / (u / 4) * 10
            x10 = (2 * on_hand * 40 + u) // (2 * u) if u > 0 else None
            reorder.append({
                "sku": sku, "product": p["product"], "on_hand": on_hand, "units4": u,
                "weeks_x10": x10, "suggested_qty": int(p["reorder_qty"]),
                "suggested_cost_cents": int(p["reorder_qty"]) * cents(p["unit_cost"]),
            })
    reorder.sort(key=lambda r: (r["on_hand"] / r["units4"] if r["units4"] else float("inf"), r["sku"]))

    slow = []
    for p in products:
        sku = p["sku"].strip()
        on_hand = int(p["on_hand"])
        if on_hand > 0 and units4.get(sku, 0) <= 2:
            slow.append({"sku": sku, "product": p["product"], "on_hand": on_hand,
                         "units4": units4.get(sku, 0), "cash_cents": on_hand * cents(p["unit_cost"]),
                         "last_sold": last_sold.get(sku)})
    slow.sort(key=lambda r: (-r["cash_cents"], r["sku"]))

    top = [{"sku": p["sku"].strip(), "product": p["product"], "units4": units4[p["sku"].strip()],
            "revenue4_cents": rev4.get(p["sku"].strip(), 0)}
           for p in products if units4.get(p["sku"].strip(), 0) > 0]
    top.sort(key=lambda r: (-r["units4"], r["sku"]))
    top = top[:10]

    return {
        "stock_value_cents": stock_value,
        "reorder_count": len(reorder),
        "slow_count": len(slow),
        "units_last4": total_units4,
        "window": [cutoff, weeks[-1]],
        "weeks": weeks,
        "reorder": reorder,
        "slow": slow,
        "top": top,
        "category_weekly": {c: [cat_week[c][w] for w in weeks] for c in categories},
    }


def money(c):
    return "${:,.2f}".format(c / 100.0)


def tenths(x10):
    return "no recent sales" if x10 is None else "%d.%d" % (x10 // 10, x10 % 10)


def show(r):
    out = io.StringIO()
    w = out.write
    w("Last 4 weeks = weeks starting %s to %s\n\n" % tuple(r["window"]))
    w("TILES\n")
    w("  Stock value at cost:        %s\n" % money(r["stock_value_cents"]))
    w("  At or below reorder point:  %d\n" % r["reorder_count"])
    w("  Slow movers:                %d\n" % r["slow_count"])
    w("  Units sold, last 4 weeks:   %d\n\n" % r["units_last4"])
    w("REORDER NOW (suggested only, the owner decides)\n")
    w("  %-8s %-40s %7s %9s %10s %9s %10s\n" % ("SKU", "Product", "On hand", "Avg/week", "Weeks left", "Sugg. qty", "Sugg. cost"))
    for x in r["reorder"]:
        w("  %-8s %-40s %7d %9.2f %10s %9d %10s\n" % (
            x["sku"], x["product"][:40], x["on_hand"], x["units4"] / 4.0, tenths(x["weeks_x10"]),
            x["suggested_qty"], money(x["suggested_cost_cents"])))
    w("  Total if all placed: %s\n\n" % money(sum(x["suggested_cost_cents"] for x in r["reorder"])))
    w("SLOW MOVERS (in stock, 2 or fewer units sold in the last 4 weeks)\n")
    w("  %-8s %-40s %7s %6s %-11s %10s\n" % ("SKU", "Product", "On hand", "Sold", "Last sold", "Cash tied"))
    for x in r["slow"]:
        w("  %-8s %-40s %7d %6d %-11s %10s\n" % (
            x["sku"], x["product"][:40], x["on_hand"], x["units4"], x["last_sold"] or "never", money(x["cash_cents"])))
    w("  Total cash tied up: %s\n\n" % money(sum(x["cash_cents"] for x in r["slow"])))
    w("TOP 10 SELLERS, last 4 weeks\n")
    w("  %-4s %-8s %-40s %6s %10s\n" % ("Rank", "SKU", "Product", "Units", "Sales"))
    for i, x in enumerate(r["top"], 1):
        w("  %-4d %-8s %-40s %6d %10s\n" % (i, x["sku"], x["product"][:40], x["units4"], money(x["revenue4_cents"])))
    w("\nUNITS PER WEEK BY CATEGORY (weeks starting %s)\n" % ", ".join(r["weeks"]))
    for c, vals in r["category_weekly"].items():
        w("  %-12s %s  total %d\n" % (c, " ".join("%3d" % v for v in vals), sum(vals)))
    return out.getvalue()


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) == 2:
        products_path, sales_path = args
    else:
        products_path = os.path.join(DEFAULT_DIR, "products.csv")
        sales_path = os.path.join(DEFAULT_DIR, "sales.csv")
    result = calculate(products_path, sales_path)
    if "--json" in argv:
        print(json.dumps(result, sort_keys=True))
    else:
        sys.stdout.write(show(result))


if __name__ == "__main__":
    main(sys.argv[1:])
