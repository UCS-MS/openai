#!/usr/bin/env python3
"""Turn a downtime CSV into a plain-language summary.

Usage:
    python3 weekly_summary.py DOWNTIME.csv [--html out.html]

DOWNTIME.csv needs the columns note, machine, cause, minutes. A date column
is used if there is one. If not, the date is read from the start of the note
name (for example 2026-11-09-day).

It prints downtime by machine (worst first), the biggest causes, and downtime
by day. With --html it also writes one self-contained web page (inline CSS,
real tables, a simple bar chart) that opens straight from disk.

Machine names are grouped exactly as written (ignoring capital letters), so
"Plasma" and "plasma" are one machine. Check the names in your CSV first.

Standard library only. Python 3.9+.
"""
import argparse
import csv
import datetime
import html
import re
import sys
from collections import OrderedDict


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        lines = [ln for ln in f.read().splitlines()
                 if ln.strip() and not ln.strip().startswith("```")]
    reader = csv.DictReader(lines, skipinitialspace=True)
    if reader.fieldnames is None:
        raise ValueError("%s is empty" % path)
    reader.fieldnames = [h.strip().lower() for h in reader.fieldnames]
    for need in ("machine", "minutes"):
        if need not in reader.fieldnames:
            raise ValueError("%s has no '%s' column" % (path, need))
    rows = []
    for r in reader:
        m = re.search(r"\d+(?:\.\d+)?", r.get("minutes") or "")
        if not m:
            continue  # "not said" or blank: can't be counted
        date = (r.get("date") or "").strip()
        if not date:
            d = re.match(r"\d{4}-\d{2}-\d{2}", (r.get("note") or "").strip())
            date = d.group() if d else "unknown"
        rows.append({"date": date,
                     "machine": (r.get("machine") or "").strip(),
                     "cause": (r.get("cause") or "").strip(),
                     "minutes": int(round(float(m.group())))})
    return rows


def group(rows, keyfunc, labelfunc=None):
    """Sum minutes and count events by key. Returns list sorted worst first."""
    acc = OrderedDict()
    for r in rows:
        k = keyfunc(r)
        label = labelfunc(r) if labelfunc else k
        entry = acc.setdefault(k, {"label": label, "minutes": 0, "events": 0})
        entry["minutes"] += r["minutes"]
        entry["events"] += 1
    return sorted(acc.values(), key=lambda e: (-e["minutes"], e["label"]))


def weekday(date):
    try:
        return datetime.date.fromisoformat(date).strftime("%a")
    except ValueError:
        return ""


def summarize(rows):
    total = sum(r["minutes"] for r in rows)
    by_machine = group(rows, lambda r: r["machine"].lower(), lambda r: r["machine"])
    by_cause = group(rows, lambda r: (r["machine"].lower(), r["cause"].lower()),
                     lambda r: "%s: %s" % (r["machine"], r["cause"] or "cause not said"))
    by_day = sorted(group(rows, lambda r: r["date"]), key=lambda e: e["label"])
    dates = sorted({r["date"] for r in rows if r["date"] != "unknown"})
    return {"total": total, "events": len(rows), "by_machine": by_machine,
            "by_cause": by_cause, "by_day": by_day, "first": dates[0] if dates else "",
            "last": dates[-1] if dates else ""}


def hours(minutes):
    return "%d hr %02d min" % divmod(minutes, 60)


def plural(n, word):
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def text_report(s, top_causes=5):
    out = []
    out.append("Downtime summary, %s to %s" % (s["first"], s["last"]))
    out.append("=" * 40)
    if not s["events"]:
        return "\n".join(out + ["No downtime events found."])
    out.append("In total, machines were down %d minutes (%s) across %s."
               % (s["total"], hours(s["total"]), plural(s["events"], "event")))
    w = s["by_machine"][0]
    share = 100.0 * w["minutes"] / s["total"]
    out.append("The worst machine was %s: %d minutes over %s, %.0f%% of all downtime."
               % (w["label"], w["minutes"], plural(w["events"], "event"), share))
    out.append("")
    out.append("By machine (worst first)")
    for e in s["by_machine"]:
        out.append("  %-24s %4d min   %s" % (e["label"], e["minutes"], plural(e["events"], "event")))
    out.append("")
    out.append("Biggest causes")
    for e in s["by_cause"][:top_causes]:
        out.append("  %4d min  %s" % (e["minutes"], e["label"]))
    out.append("")
    out.append("By day")
    for e in s["by_day"]:
        out.append("  %s %-4s %4d min   %s" % (e["label"], weekday(e["label"]),
                                                 e["minutes"], plural(e["events"], "event")))
    out.append("")
    out.append("Read this as a draft. A person checks it against the shift reports.")
    return "\n".join(out)


CSS = """
:root{--bg:#fafaf7;--ink:#1f2328;--muted:#5a626b;--line:#d8d8d0;--bar:#2f5d8a;--bar-text:#1f2328;--card:#ffffff;--warn:#fff4d6}
@media (prefers-color-scheme:dark){:root{--bg:#16181b;--ink:#e8e8e3;--muted:#a3a9b0;--line:#3a3f45;--bar:#7fb0e0;--bar-text:#e8e8e3;--card:#1e2125;--warn:#3a3116}}
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--ink);margin:0;line-height:1.5}
main{max-width:52rem;margin:0 auto;padding:1.5rem 1rem 3rem}
h1{font-size:1.6rem;margin:.2rem 0}h2{font-size:1.15rem;margin:2rem 0 .5rem}
.note{background:var(--warn);padding:.5rem .8rem;border-radius:6px;font-size:.9rem}
.lead{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:.8rem 1rem}
table{border-collapse:collapse;width:100%;background:var(--card)}
caption{text-align:left;color:var(--muted);font-size:.9rem;padding-bottom:.3rem}
th,td{border-bottom:1px solid var(--line);padding:.4rem .6rem;text-align:left}
th.n,td.n{text-align:right}
svg{width:100%;height:auto;display:block;margin-top:.5rem}
svg text{fill:var(--bar-text);font-size:13px;font-family:inherit}
svg rect{fill:var(--bar)}
footer{margin-top:2rem;color:var(--muted);font-size:.85rem}
"""


def svg_chart(items, title):
    row_h, label_w, right_pad, bar_max = 28, 190, 120, 360
    height = row_h * len(items) + 8
    width = label_w + bar_max + right_pad
    top = max(e["minutes"] for e in items) or 1
    parts = ['<svg viewBox="0 0 %d %d" role="img" aria-label="%s">'
             % (width, height, html.escape(title, quote=True)),
             "<title>%s</title>" % html.escape(title)]
    for i, e in enumerate(items):
        y = i * row_h + 4
        bw = max(2, int(bar_max * e["minutes"] / top))
        parts.append('<text x="%d" y="%d" text-anchor="end">%s</text>'
                     % (label_w - 8, y + 17, html.escape(e["label"])))
        parts.append('<rect x="%d" y="%d" width="%d" height="20" rx="2"/>' % (label_w, y, bw))
        parts.append('<text x="%d" y="%d">%d min (%s)</text>'
                     % (label_w + bw + 6, y + 15, e["minutes"], plural(e["events"], "event")))
    parts.append("</svg>")
    return "\n".join(parts)


def table(caption, head, body):
    h = "".join('<th scope="col"%s>%s</th>' % (' class="n"' if n else "", html.escape(t))
                for t, n in head)
    rows = []
    for r in body:
        cells = "".join("<td%s>%s</td>" % (' class="n"' if head[i][1] else "", html.escape(str(c)))
                        for i, c in enumerate(r))
        rows.append("<tr>%s</tr>" % cells)
    return "<table><caption>%s</caption><thead><tr>%s</tr></thead><tbody>\n%s\n</tbody></table>" % (
        html.escape(caption), h, "\n".join(rows))


def html_report(s, source_name, top_causes=5):
    esc = html.escape
    if not s["events"]:
        body = "<p>No downtime events found.</p>"
    else:
        w = s["by_machine"][0]
        share = 100.0 * w["minutes"] / s["total"]
        lead = ("In total, machines were down %d minutes (%s) across %s. The worst machine was "
                "%s: %d minutes over %s, %.0f%% of all downtime."
                % (s["total"], hours(s["total"]), plural(s["events"], "event"),
                   w["label"], w["minutes"], plural(w["events"], "event"), share))
        body = "\n".join([
            '<p class="lead">%s</p>' % esc(lead),
            "<h2>Downtime by machine, worst first</h2>",
            svg_chart(s["by_machine"], "Downtime minutes by machine"),
            table("Downtime by machine", [("Machine", 0), ("Minutes down", 1), ("Events", 1)],
                  [(e["label"], e["minutes"], e["events"]) for e in s["by_machine"]]),
            "<h2>Biggest causes</h2>",
            table("Top %d causes" % top_causes, [("Cause", 0), ("Minutes down", 1)],
                  [(e["label"], e["minutes"]) for e in s["by_cause"][:top_causes]]),
            "<h2>Downtime by day</h2>",
            table("Downtime by day", [("Date", 0), ("Day", 0), ("Minutes down", 1), ("Events", 1)],
                  [(e["label"], weekday(e["label"]), e["minutes"], e["events"]) for e in s["by_day"]]),
        ])
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Downtime summary, %(first)s to %(last)s</title>
<style>%(css)s</style>
</head>
<body>
<main>
<p class="note">Demo business, fictional. All data made up.</p>
<h1>Downtime summary</h1>
<p>Period: %(first)s to %(last)s. Source: %(src)s</p>
%(body)s
<footer>Draft for the owner to check against the shift reports. Made by weekly_summary.py. Tool by UCS, Apache 2.0.</footer>
</main>
</body>
</html>
""" % {"first": esc(s["first"]), "last": esc(s["last"]), "css": CSS,
       "src": esc(source_name), "body": body}


def main(argv=None):
    p = argparse.ArgumentParser(description="Plain-language downtime summary from a CSV.")
    p.add_argument("downtime_csv")
    p.add_argument("--html", metavar="OUT.html", help="also write a one-file web page")
    args = p.parse_args(argv)
    try:
        rows = read_rows(args.downtime_csv)
    except (OSError, ValueError) as err:
        print("Could not read the file: %s" % err, file=sys.stderr)
        return 2
    s = summarize(rows)
    print(text_report(s))
    if args.html:
        name = args.downtime_csv.replace("\\", "/").split("/")[-1]
        with open(args.html, "w", encoding="utf-8") as f:
            f.write(html_report(s, name))
        print("\nWrote %s" % args.html)
    return 0


if __name__ == "__main__":
    sys.exit(main())
