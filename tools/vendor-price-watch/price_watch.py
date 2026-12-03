#!/usr/bin/env python3
"""Weekly vendor price watch.

Reads a weekly supplier price sheet (CSV) and writes a plain-language report:
who is cheapest this week, what moved, which rises look real, which jumps were
one-week spikes, and (optionally) which costs on your own cost list are stale.

It only recommends. It never orders, emails or changes anything.
Standard library only. Python 3.9 or newer.

    python3 price_watch.py PRICES.csv [--materials MATERIALS.csv]
            [--threshold 5] [--html report.html] [--md report.md]

License: Apache 2.0. Tool by UCS, https://github.com/UCS-MS/openai
"""
import argparse
import csv
import datetime
import html
import os
import re
import sys

# ---- Settings you can change ------------------------------------------------

OWNER_NAME = "Walt"          # shown in the report footer: "<name> decides."
RECENT_WEEKS = 6             # "price rises that stuck" look back this many weeks
COST_LIST_TOLERANCE = 1.0    # % difference before a cost-list line is "out of date"

# Column names we accept in your price sheet. Left side is what the tool uses;
# the list is every heading it will recognise (lower case). To use a sheet with
# other headings, add them here or rename the headings in your sheet.
PRICE_COLUMNS = {
    "week_starting": ["week_starting", "week", "week starting", "date", "week_of"],
    "supplier": ["supplier", "vendor"],
    "item": ["item", "material", "product", "description"],
    "unit": ["unit", "uom"],
    "price": ["price", "unit_price", "unit price", "cost"],
}
MATERIAL_COLUMNS = {
    "material": ["material", "item", "product"],
    "unit": ["unit", "uom"],
    "current_cost": ["current_cost", "cost", "price", "current cost"],
    "supplier": ["supplier", "vendor"],
}


class PriceFileError(Exception):
    """A problem with an input file, written in plain words for the owner."""


# ---- Reading files ----------------------------------------------------------

def _read_rows(path):
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as err:
        raise PriceFileError("Can't open %s (%s)." % (path, err.strerror or err))
    try:
        text = raw.decode("utf-8-sig")      # drops a BOM if there is one
    except UnicodeDecodeError:
        text = raw.decode("cp1252", errors="replace")   # older Excel exports
    lines = text.splitlines()               # handles CRLF and LF
    return list(csv.reader(lines))


def _map_header(header, wanted, path):
    names = [h.strip().lower() for h in header]
    mapping = {}
    for key, aliases in wanted.items():
        for alias in aliases:
            if alias in names:
                mapping[key] = names.index(alias)
                break
    missing = [k for k in wanted if k not in mapping]
    if missing:
        raise PriceFileError(
            "%s doesn't have the columns this tool needs. Missing: %s. "
            "The first row should read: %s. Found: %s."
            % (os.path.basename(path), ", ".join(missing), ",".join(wanted),
               ",".join(h.strip() for h in header) or "(empty row)"))
    return mapping


def _parse_date(text):
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    return None


def _parse_money(text):
    cleaned = re.sub(r"[$,\s]", "", text)
    try:
        value = float(cleaned)
    except ValueError:
        return None
    return value if value > 0 else None


def read_prices(path):
    """Return a list of dicts: week, supplier, item, unit, price."""
    rows = _read_rows(path)
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        raise PriceFileError("%s is empty." % os.path.basename(path))
    col = _map_header(rows[0], PRICE_COLUMNS, path)
    out = []
    for number, row in enumerate(rows[1:], start=2):
        def cell(key):
            i = col[key]
            return row[i].strip() if i < len(row) else ""
        week = _parse_date(cell("week_starting"))
        if week is None:
            raise PriceFileError(
                "Row %d of %s: can't read the date '%s'. Use year-month-day, like 2026-11-30."
                % (number, os.path.basename(path), cell("week_starting")))
        price = _parse_money(cell("price"))
        if price is None:
            raise PriceFileError(
                "Row %d of %s: can't read the price '%s' for %s (%s). Use a plain number."
                % (number, os.path.basename(path), cell("price"), cell("item"), cell("supplier")))
        if not cell("item") or not cell("supplier"):
            raise PriceFileError("Row %d of %s: the supplier or item is blank."
                                 % (number, os.path.basename(path)))
        out.append({"week": week, "supplier": cell("supplier"), "item": cell("item"),
                    "unit": cell("unit"), "price": price})
    if not out:
        raise PriceFileError("%s has headings but no prices." % os.path.basename(path))
    return out


def read_materials(path):
    """Return a list of dicts: material, unit, current_cost, supplier."""
    rows = [r for r in _read_rows(path) if any(c.strip() for c in r)]
    if not rows:
        raise PriceFileError("%s is empty." % os.path.basename(path))
    col = _map_header(rows[0], MATERIAL_COLUMNS, path)
    out = []
    for number, row in enumerate(rows[1:], start=2):
        def cell(key):
            i = col[key]
            return row[i].strip() if i < len(row) else ""
        cost = _parse_money(cell("current_cost"))
        if cost is None:
            raise PriceFileError(
                "Row %d of %s: can't read the cost '%s' for %s. Use a plain number."
                % (number, os.path.basename(path), cell("current_cost"), cell("material")))
        out.append({"material": cell("material"), "unit": cell("unit"),
                    "current_cost": cost, "supplier": cell("supplier")})
    return out


# ---- Small helpers ----------------------------------------------------------

def fmt_date(d):
    return "%s %d" % (d.strftime("%b"), d.day)


def fmt_date_year(d):
    return "%s %d, %d" % (d.strftime("%b"), d.day, d.year)


def fmt_price(value, unit=""):
    cents = abs(value * 100 - round(value * 100)) < 1e-6
    text = "$%.2f" % value if (cents and value >= 1) else "$%.3f" % value
    return text + ("/" + unit if unit else "")


def fmt_pct(value, signed=True):
    return ("%+.1f%%" if signed else "%.1f%%") % value


def pct_change(old, new):
    return (new - old) / old * 100.0


def _base_name(name):
    """'HR sheet 11 ga (4x8)' -> 'hr sheet 11 ga' so the cost list can match the price file."""
    return re.sub(r"\s*\([^)]*\)\s*$", "", name).strip().lower()


# ---- The analysis -----------------------------------------------------------

def _fill_missing_weeks(weeks):
    """If every supplier skipped a week, keep a blank slot for it so a gap is never
    mistaken for 'the very next week'."""
    out = [weeks[0]]
    for day in weeks[1:]:
        gap = (day - out[-1]).days
        while gap >= 14 and gap % 7 == 0:
            out.append(out[-1] + datetime.timedelta(days=7))
            gap -= 7
        out.append(day)
    return out


def analyze(prices, materials=None, threshold=5.0):
    """Work out everything the report needs. Pure data in, plain data out."""
    weeks = _fill_missing_weeks(sorted({r["week"] for r in prices}))
    widx = {w: i for i, w in enumerate(weeks)}
    last = len(weeks) - 1
    latest = weeks[-1]
    notes = []

    series = {}      # (item, supplier) -> {week index: price}
    units = {}
    duplicates = 0
    for r in prices:
        key = (r["item"], r["supplier"])
        if widx[r["week"]] in series.setdefault(key, {}):
            duplicates += 1
        series[key][widx[r["week"]]] = r["price"]     # a repeat line: the last one wins
        units[r["item"]] = r["unit"] or units.get(r["item"], "")
    if duplicates:
        notes.append("%d price line(s) repeated the same week, supplier and item. "
                     "The last one in the file was used." % duplicates)

    items = sorted({k[0] for k in series})
    by_item = {it: sorted(k[1] for k in series if k[0] == it) for it in items}

    # Weeks with no quote
    gaps = []
    for (item, supplier), s in sorted(series.items()):
        if last in s:
            first = min(s)
            missing = [weeks[i] for i in range(first, last + 1) if i not in s]
            if missing:
                gaps.append("%s from %s is missing %d week(s): %s."
                            % (item, supplier, len(missing),
                               ", ".join(fmt_date(w) for w in missing)))
        else:
            gaps.append("%s from %s has no quote for the week of %s, so it is left out "
                        "of this week's comparison." % (item, supplier, fmt_date(latest)))
    notes.extend(gaps)

    cheapest = []
    cheapest_by_item = {}
    for item in items:
        quotes = sorted(((series[(item, s)][last], s) for s in by_item[item]
                         if last in series[(item, s)]))
        if not quotes:
            notes.append("%s has no quotes for the week of %s." % (item, fmt_date(latest)))
            continue
        best_price, best_sup = quotes[0]
        row = {"item": item, "unit": units[item], "supplier": best_sup, "price": best_price,
               "next_supplier": None, "next_price": None, "gap_pct": None, "note": ""}
        cheapest_by_item[item] = row
        if len(quotes) > 1:
            row["next_price"], row["next_supplier"] = quotes[1]
            row["gap_pct"] = pct_change(quotes[1][0], best_price) * -1
        else:
            if len(by_item[item]) == 1:
                row["note"] = "Only %s sells this, so there is nothing to compare." % best_sup
            else:
                row["note"] = "Only %s quoted this week." % best_sup
        # who led before?
        leaders = []
        for i in range(last + 1):
            q = sorted((series[(item, s)][i], s) for s in by_item[item] if i in series[(item, s)])
            leaders.append(q[0][1] if len(q) > 1 else None)
        start = last
        while start > 0 and (leaders[start - 1] in (None, best_sup)):
            start -= 1
        if len(quotes) > 1 and start == 0 and last >= 3:
            row["note"] = "Cheapest every week in this file."
        if len(quotes) > 1 and start > 0:
            before = [x for x in leaders[:start] if x]
            if before and before[-1] != best_sup:
                row["note"] = ("%s has been cheapest since the week of %s. Before that it was %s."
                               % (best_sup, fmt_date(weeks[start]), before[-1]))
                row["leader_changed"] = True
        cheapest.append(row)

    changed, rises, spikes = [], [], []
    for (item, supplier), s in sorted(series.items()):
        unit = units[item]
        ordered = sorted(s)
        # --- one-week spikes (any time in the file)
        for i in ordered:
            if i - 1 in s and i + 1 in s:
                before, peak, after = s[i - 1], s[i], s[i + 1]
                if (pct_change(before, peak) >= threshold - 1e-9
                        and abs(pct_change(before, after)) < threshold / 2.0):
                    spikes.append({"item": item, "unit": unit, "supplier": supplier,
                                   "normal": before, "peak": peak, "week": weeks[i],
                                   "back": after, "pct": pct_change(before, peak)})
        if last not in s:
            continue
        now = s[last]
        earlier = [i for i in ordered if i < last]
        if not earlier:
            continue
        prev_i = earlier[-1]
        prev = s[prev_i]
        change = pct_change(prev, now)
        if abs(change) >= threshold - 1e-9:
            note = ""
            if prev_i != last - 1:
                note = "Compared with the week of %s (no quote last week)." % fmt_date(weeks[prev_i])
            elif change > 0:
                note = ("First week at this price. Check next week to see if it is a one-week "
                        "spike or a real rise.")
            changed.append({"item": item, "unit": unit, "supplier": supplier, "last_week": prev,
                            "this_week": now, "pct": change, "note": note})
        # --- rises that stuck
        window = [i for i in ordered if last - RECENT_WEEKS <= i < last]
        if window:
            low = min(s[i] for i in window)
            low_i = max(i for i in window if s[i] == low)
            second = s[earlier[-1]]
            if (pct_change(low, now) >= threshold - 1e-9
                    and pct_change(low, second) >= threshold / 2.0 - 1e-9):
                best = cheapest_by_item.get(item)
                rises.append({"item": item, "unit": unit, "supplier": supplier, "low": low,
                              "low_week": weeks[low_i], "now": now,
                              "pct": pct_change(low, now),
                              "cheapest": best["supplier"] if best else None,
                              "cheapest_price": best["price"] if best else None})
    changed.sort(key=lambda r: -abs(r["pct"]))
    rises.sort(key=lambda r: -r["pct"])
    spikes.sort(key=lambda r: (r["week"], r["item"]))

    stale = None
    unmatched = []
    if materials is not None:
        stale = []
        lookup = {}
        for item in items:
            lookup.setdefault(item.lower(), item)
            lookup.setdefault(_base_name(item), item)
        for m in materials:
            item = lookup.get(m["material"].lower()) or lookup.get(_base_name(m["material"]))
            if item is None or item not in cheapest_by_item:
                unmatched.append(m["material"])
                continue
            best = cheapest_by_item[item]
            diff = pct_change(m["current_cost"], best["price"])
            if abs(diff) >= COST_LIST_TOLERANCE - 1e-9:
                stale.append({"material": m["material"], "unit": m["unit"] or best["unit"],
                              "listed": m["current_cost"], "listed_supplier": m["supplier"],
                              "cheapest": best["price"], "cheapest_supplier": best["supplier"],
                              "pct": diff})
        stale.sort(key=lambda r: -abs(r["pct"]))
        listed = {_base_name(m["material"]) for m in materials}
        not_listed = [it for it in items if _base_name(it) not in listed]
        if unmatched:
            notes.append("%d item(s) on your cost list aren't in the price file, so they weren't "
                         "checked: %s." % (len(unmatched), ", ".join(unmatched)))
        if not_listed:
            notes.append("In the price file but not on your cost list: %s."
                         % ", ".join(not_listed))

    return {"latest": latest, "weeks": weeks, "threshold": threshold, "cheapest": cheapest,
            "changed": changed, "rises": rises, "spikes": spikes, "stale": stale,
            "notes": notes}


# ---- Turn the analysis into sections (shared by text, Markdown and HTML) ----

def build_sections(a):
    thr = ("%g" % a["threshold"])
    sections = []

    rows = []
    for r in a["cheapest"]:
        if r["next_supplier"]:
            vs = "%s %s" % (r["next_supplier"], fmt_price(r["next_price"], r["unit"]))
            gap = "%s less" % fmt_pct(r["gap_pct"], signed=False)
        else:
            vs, gap = "none to compare", ""
        rows.append([r["item"], r["supplier"], fmt_price(r["price"], r["unit"]), vs, gap, r["note"]])
    sections.append({"id": "cheapest", "title": "Cheapest this week",
                     "intro": "Lowest quote for each item in the week of %s." % fmt_date_year(a["latest"]),
                     "columns": ["Item", "Cheapest", "Price", "Next cheapest", "Cheaper by", "Note"],
                     "rows": rows, "empty": "No quotes this week."})

    rows = []
    for r in a["changed"]:
        rows.append([r["item"], r["supplier"], fmt_price(r["last_week"], r["unit"]),
                     fmt_price(r["this_week"], r["unit"]), fmt_pct(r["pct"]), r["note"]])
    sections.append({"id": "changed", "title": "Changed more than %s%% since last week" % thr,
                     "intro": "Any supplier price that moved this much in one week.",
                     "columns": ["Item", "Supplier", "Last week", "This week", "Change", "Note"],
                     "rows": rows,
                     "empty": "Nothing moved more than %s%% this week." % thr})

    rows = []
    for r in a["rises"]:
        if r["cheapest"] == r["supplier"]:
            what = "Still the cheapest quote."
        elif r["cheapest"]:
            what = "%s is now the cheapest, at %s." % (r["cheapest"], fmt_price(r["cheapest_price"], r["unit"]))
        else:
            what = ""
        rows.append([r["item"], r["supplier"],
                     "%s (week of %s)" % (fmt_price(r["low"], r["unit"]), fmt_date(r["low_week"])),
                     fmt_price(r["now"], r["unit"]), fmt_pct(r["pct"]), what])
    sections.append({"id": "rises", "title": "Price rises that stuck",
                     "intro": ("Up %s%% or more over the last %d weeks and still up. A real rise, so "
                               "re-check quotes that haven't been bought yet, and ask other suppliers."
                               % (thr, RECENT_WEEKS)),
                     "columns": ["Item", "Supplier", "Was", "Now", "Change", "What it means"],
                     "rows": rows, "empty": "No price rises that stuck."})

    rows = []
    for r in a["spikes"]:
        rows.append([r["item"], r["supplier"], fmt_price(r["normal"], r["unit"]),
                     fmt_price(r["peak"], r["unit"]), "week of %s" % fmt_date(r["week"]),
                     fmt_pct(r["pct"]), "Back to %s the next week." % fmt_price(r["back"], r["unit"])])
    sections.append({"id": "spikes", "title": "One-week spikes",
                     "intro": ("Jumped, then came back within a week. Worth a phone call to the "
                               "supplier, not a reason to change suppliers."),
                     "columns": ["Item", "Supplier", "Normal", "Spike", "When", "Change", "What happened"],
                     "rows": rows, "empty": "No one-week spikes."})

    if a["stale"] is not None:
        rows = []
        for r in a["stale"]:
            rows.append([r["material"], fmt_price(r["listed"], r["unit"]),
                         "%s (%s)" % (fmt_price(r["cheapest"], r["unit"]), r["cheapest_supplier"]),
                         fmt_pct(r["pct"])])
        sections.append({"id": "costlist", "title": "Your cost list is out of date",
                         "intro": ("Your cost list compared with this week's cheapest quote. Update the "
                                   "list before you quote jobs from it."),
                         "columns": ["Material", "Your list says", "Cheapest this week", "Difference"],
                         "rows": rows,
                         "empty": ("Every item we could match is within %g%% of this week's cheapest "
                                   "quote." % COST_LIST_TOLERANCE)})
    return sections


def _footer_lines():
    return ["This report only recommends. It never orders, emails or changes anything.",
            "%s decides." % OWNER_NAME]


def _header_lines(a, price_name, materials_name, note):
    src = price_name + (" and " + materials_name if materials_name else "")
    lines = ["Week of %s" % fmt_date_year(a["latest"]),
             "Made from the file: %s" % src]
    if note:
        lines.append(note)
    return lines


# ---- Plain-text report ------------------------------------------------------

def render_text(a, price_name, materials_name=None, note=None):
    out = ["WEEKLY VENDOR PRICE WATCH"] + _header_lines(a, price_name, materials_name, note) + [""]
    for sec in build_sections(a):
        out.append(sec["title"].upper())
        out.append(sec["intro"])
        out.append("")
        if not sec["rows"]:
            out.append("  " + sec["empty"])
        else:
            cols = sec["columns"]
            keep = [i for i in range(len(cols)) if any(r[i] for r in sec["rows"])]
            table = [[cols[i] for i in keep]] + [[r[i] for i in keep] for r in sec["rows"]]
            # the last column is free text, so don't pad it
            widths = [max(len(row[c]) for row in table) for c in range(len(keep))]
            for n, row in enumerate(table):
                cells = [row[c].ljust(widths[c]) for c in range(len(keep) - 1)] + [row[-1]]
                out.append("  " + "  ".join(cells).rstrip())
                if n == 0:
                    out.append("  " + "  ".join("-" * w for w in widths[:-1] + [len(row[-1])]))
        out.append("")
    if a["notes"]:
        out.append("NOTES ABOUT THE FILE")
        out.extend("  - " + n for n in a["notes"])
        out.append("")
    out.append("-" * 60)
    out.extend(_footer_lines())
    return "\n".join(out) + "\n"


# ---- Markdown report --------------------------------------------------------

def _md_cell(text):
    return text.replace("|", "/")


def render_md(a, price_name, materials_name=None, note=None):
    out = ["# Weekly vendor price watch", ""]
    for line in _header_lines(a, price_name, materials_name, note):
        out.append(line + "  ")
    out.append("")
    for sec in build_sections(a):
        out.extend(["## " + sec["title"], "", sec["intro"], ""])
        if not sec["rows"]:
            out.append("*%s*" % sec["empty"])
        else:
            cols = sec["columns"]
            keep = [i for i in range(len(cols)) if any(r[i] for r in sec["rows"])]
            out.append("| " + " | ".join(cols[i] for i in keep) + " |")
            out.append("| " + " | ".join("---" for _ in keep) + " |")
            for r in sec["rows"]:
                out.append("| " + " | ".join(_md_cell(r[i]) for i in keep) + " |")
        out.append("")
    if a["notes"]:
        out.extend(["## Notes about the file", ""])
        out.extend("- " + n for n in a["notes"])
        out.append("")
    out.extend(["---", ""])
    out.append("**%s**" % " ".join(_footer_lines()))
    out.extend(["", "*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · "
                "licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*"])
    return "\n".join(out) + "\n"


# ---- HTML report ------------------------------------------------------------

_CSS = """
:root {
  --bg: #f7f6f2; --card: #ffffff; --ink: #1d2733; --muted: #566270; --line: #d9d6cc;
  --accent: #1f4e79; --rise: #8a3b00; --rise-bg: #fdebd9; --spike: #5b3a8c; --spike-bg: #ece4f7;
  --ok: #1d5c35; --ok-bg: #e3f2e8;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #14181d; --card: #1c222a; --ink: #e8ecf0; --muted: #a3afbc; --line: #34404c;
    --accent: #8ec1f0; --rise: #ffc08a; --rise-bg: #3a2616; --spike: #cdb6f2; --spike-bg: #2b2140;
    --ok: #9fdcb3; --ok-bg: #1a2e22;
  }
}
* { box-sizing: border-box; }
body { margin: 0; padding: 1.5rem 1rem 3rem; background: var(--bg); color: var(--ink);
  font: 16px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
main { max-width: 62rem; margin: 0 auto; }
h1 { font-size: 1.7rem; margin: 0 0 .25rem; color: var(--accent); }
h2 { font-size: 1.2rem; margin: 0 0 .25rem; }
.meta { color: var(--muted); margin: 0 0 1.25rem; }
.meta p { margin: 0; }
.note { display: inline-block; margin-top: .5rem; padding: .15rem .6rem; border: 1px solid var(--line);
  border-radius: .4rem; background: var(--card); }
section { background: var(--card); border: 1px solid var(--line); border-radius: .6rem;
  padding: 1rem 1.1rem 1.1rem; margin: 0 0 1.1rem; }
section p.intro { margin: 0 0 .75rem; color: var(--muted); }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: .95rem; }
th, td { text-align: left; padding: .4rem .6rem; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-size: .8rem; text-transform: uppercase; letter-spacing: .03em; color: var(--muted); }
td.num { white-space: nowrap; }
.empty { margin: 0; padding: .5rem .75rem; border-radius: .4rem; background: var(--ok-bg); color: var(--ok); }
.tag { display: inline-block; padding: 0 .45rem; border-radius: .3rem; font-weight: 600; white-space: nowrap; }
.tag.up { background: var(--rise-bg); color: var(--rise); }
.tag.spike { background: var(--spike-bg); color: var(--spike); }
ul { margin: .25rem 0 0; padding-left: 1.2rem; }
footer { margin-top: 1.5rem; padding-top: 1rem; border-top: 2px solid var(--line); }
footer .decides { font-weight: 700; }
footer small { color: var(--muted); }
a { color: var(--accent); }
"""


def render_html(a, price_name, materials_name=None, note=None):
    esc = html.escape
    out = ['<!DOCTYPE html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           '<title>Weekly vendor price watch</title>', '<style>' + _CSS + '</style>', '</head>',
           '<body>', '<main>', '<h1>Weekly vendor price watch</h1>', '<div class="meta">']
    head = _header_lines(a, price_name, materials_name, None)
    for line in head:
        out.append('<p>%s</p>' % esc(line))
    if note:
        out.append('<p class="note">%s</p>' % esc(note))
    out.append('</div>')
    for sec in build_sections(a):
        out.append('<section aria-labelledby="h-%s">' % sec["id"])
        out.append('<h2 id="h-%s">%s</h2>' % (sec["id"], esc(sec["title"])))
        out.append('<p class="intro">%s</p>' % esc(sec["intro"]))
        if not sec["rows"]:
            out.append('<p class="empty">%s</p>' % esc(sec["empty"]))
        else:
            cols = sec["columns"]
            keep = [i for i in range(len(cols)) if any(r[i] for r in sec["rows"])]
            out.append('<div class="scroll"><table>')
            out.append('<caption class="sr" hidden>%s</caption>' % esc(sec["title"]))
            out.append('<thead><tr>' + ''.join('<th scope="col">%s</th>' % esc(cols[i]) for i in keep)
                       + '</tr></thead><tbody>')
            for r in sec["rows"]:
                cells = []
                for i in keep:
                    text = esc(r[i])
                    if cols[i] == "Change" and sec["id"] in ("changed", "rises") and r[i].startswith("+"):
                        text = '<span class="tag up">%s</span>' % text
                    elif cols[i] == "Change" and sec["id"] == "spikes":
                        text = '<span class="tag spike">%s</span>' % text
                    cells.append('<td>%s</td>' % text)
                out.append('<tr>' + ''.join(cells) + '</tr>')
            out.append('</tbody></table></div>')
        out.append('</section>')
    if a["notes"]:
        out.append('<section aria-labelledby="h-notes"><h2 id="h-notes">Notes about the file</h2><ul>')
        out.extend('<li>%s</li>' % esc(n) for n in a["notes"])
        out.append('</ul></section>')
    out.append('<footer>')
    out.append('<p>%s</p>' % esc(_footer_lines()[0]))
    out.append('<p class="decides">%s</p>' % esc(_footer_lines()[1]))
    out.append('<small>Tool by UCS &middot; <a href="https://github.com/UCS-MS/openai">'
               'github.com/UCS-MS/openai</a> &middot; licensed '
               '<a href="https://www.apache.org/licenses/LICENSE-2.0">Apache 2.0</a></small>')
    out.append('</footer></main></body></html>')
    return "\n".join(out) + "\n"


# ---- Command line -----------------------------------------------------------

def _write(path, text):
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as err:
        raise PriceFileError("Can't write %s (%s)." % (path, err.strerror or err))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Weekly vendor price watch: reads a supplier price sheet and writes a "
                    "plain-language report. It only recommends. It never orders or emails.")
    parser.add_argument("prices", metavar="PRICES.csv", help="weekly supplier prices")
    parser.add_argument("--materials", metavar="MATERIALS.csv",
                        help="your own cost list, to check it against this week's prices")
    parser.add_argument("--threshold", type=float, default=5.0,
                        help="percent move that counts as a change (default 5)")
    parser.add_argument("--html", metavar="FILE", help="also write a one-file HTML report")
    parser.add_argument("--md", metavar="FILE", help="also write a Markdown report")
    parser.add_argument("--note", metavar="TEXT", help="a short label to show under the title")
    args = parser.parse_args(argv)
    try:
        if args.threshold <= 0:
            raise PriceFileError("--threshold must be more than 0, for example 5.")
        prices = read_prices(args.prices)
        materials = read_materials(args.materials) if args.materials else None
        result = analyze(prices, materials, args.threshold)
        pname = os.path.basename(args.prices)
        mname = os.path.basename(args.materials) if args.materials else None
        print(render_text(result, pname, mname, args.note), end="")
        if args.html:
            _write(args.html, render_html(result, pname, mname, args.note))
        if args.md:
            _write(args.md, render_md(result, pname, mname, args.note))
    except PriceFileError as err:
        sys.stderr.write("Problem: %s\n" % err)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
