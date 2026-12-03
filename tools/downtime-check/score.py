#!/usr/bin/env python3
"""Score an AI's downtime list against the answer key.

Usage:
    python3 score.py ANSWER_KEY.csv AI_OUTPUT.csv [--tolerance 5]

ANSWER_KEY.csv  columns: note, machine, cause, minutes (date and shift are ignored)
AI_OUTPUT.csv   columns: note, machine, cause, minutes (the CSV block the AI wrote)

An AI event MATCHES a key event when:
  1. it is in the same note,
  2. its machine is in the same machine family (see FAMILIES below), and
  3. its minutes are within the tolerance (default 5) of the key's minutes.

Each key event can be matched once, and each AI event can be used once.
This is a measuring aid, not a verdict. A person should read the misses and
the extras: a "miss" can be a fair reading of a rambling note, and an
"extra" can be real downtime the answer key left out.

Standard library only. Python 3.9+.
"""
import argparse
import csv
import re
import sys

# Machine families. The first family whose keywords appear in the machine
# text wins, so the order matters. "compressor" is filed under plasma
# because the answer key counts the compressor problems as plasma downtime.
FAMILIES = [
    ("conveyor", ("conveyor",)),
    ("powder oven", ("oven", "burner")),
    ("positioner", ("positioner",)),
    ("saw", ("saw",)),
    ("brake", ("brake",)),
    ("plasma", ("plasma", "compressor")),
    ("laser", ("laser",)),
    ("welding", ("mig", "tig", "weld", "bay", "cell", "feeder")),
    ("powder coat", ("powder",)),
]
# Welding bays and the positioner are one family: each note has at most one
# welding event, so the family is enough to tell them apart.
MERGE = {"positioner": "welding"}


def family(machine):
    text = (machine or "").lower()
    for name, words in FAMILIES:
        if any(w in text for w in words):
            return MERGE.get(name, name)
    return re.sub(r"[^a-z0-9]+", " ", text).strip() or "unknown"


def note_id(value):
    value = (value or "").strip()
    return re.sub(r"\.txt$", "", value, flags=re.I)


def parse_minutes(value):
    """Return whole minutes, or None for blanks and 'not said'."""
    m = re.search(r"\d+(?:\.\d+)?", value or "")
    return int(round(float(m.group()))) if m else None


def read_events(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        lines = [ln for ln in f.read().splitlines()
                 if ln.strip() and not ln.strip().startswith("```")]
    reader = csv.DictReader(lines, skipinitialspace=True)
    if reader.fieldnames is None:
        raise ValueError("%s is empty" % path)
    reader.fieldnames = [h.strip().lower() for h in reader.fieldnames]
    for need in ("note", "machine", "minutes"):
        if need not in reader.fieldnames:
            raise ValueError("%s has no '%s' column (found: %s)"
                             % (path, need, ", ".join(reader.fieldnames)))
    events = []
    for row in reader:
        events.append({
            "note": note_id(row.get("note")),
            "machine": (row.get("machine") or "").strip(),
            "cause": (row.get("cause") or "").strip(),
            "minutes": parse_minutes(row.get("minutes")),
        })
    return events


def score(key, ai, tolerance=5):
    """Return a dict of results. key and ai are lists from read_events()."""
    notes = sorted({e["note"] for e in key} | {e["note"] for e in ai})
    result = {"notes": {}, "matched": [], "missed": [], "extra": [],
              "tolerance": tolerance}
    for note in notes:
        k = [e for e in key if e["note"] == note]
        a = [e for e in ai if e["note"] == note]
        # Candidate pairs, closest minutes first, so the best fits pair up.
        pairs = []
        for i, ke in enumerate(k):
            for j, ae in enumerate(a):
                if (family(ke["machine"]) == family(ae["machine"])
                        and ae["minutes"] is not None
                        and ke["minutes"] is not None
                        and abs(ae["minutes"] - ke["minutes"]) <= tolerance):
                    pairs.append((abs(ae["minutes"] - ke["minutes"]), i, j))
        pairs.sort()
        used_k, used_a, matched = set(), set(), []
        for diff, i, j in pairs:
            if i in used_k or j in used_a:
                continue
            used_k.add(i)
            used_a.add(j)
            matched.append((k[i], a[j], diff))
        missed = [e for i, e in enumerate(k) if i not in used_k]
        extra = [e for j, e in enumerate(a) if j not in used_a]
        result["notes"][note] = {"key": len(k), "matched": len(matched),
                                 "missed": len(missed), "extra": len(extra)}
        result["matched"] += [(note,) + m for m in matched]
        result["missed"] += missed
        result["extra"] += extra
    n_key = len(key)
    result["events_in_key"] = n_key
    result["percent"] = 100.0 * len(result["matched"]) / n_key if n_key else 0.0
    result["minutes_off"] = sum(m[3] for m in result["matched"])
    result["key_minutes"] = sum(e["minutes"] or 0 for e in key)
    result["ai_minutes"] = sum(e["minutes"] or 0 for e in ai)
    return result


def fmt_event(e):
    mins = "not said" if e["minutes"] is None else "%d min" % e["minutes"]
    cause = (" (%s)" % e["cause"]) if e["cause"] else ""
    return "%s: %s%s, %s" % (e["note"], e["machine"], cause, mins)


def report(r):
    out = []
    out.append("Downtime score (tolerance: %d minutes)" % r["tolerance"])
    out.append("=" * 40)
    out.append("Events in the answer key:   %d" % r["events_in_key"])
    out.append("Matched:                    %d" % len(r["matched"]))
    out.append("Missed (in key, not found): %d" % len(r["missed"]))
    out.append("Extra (AI listed, not in key): %d" % len(r["extra"]))
    out.append("Percent matched:            %.1f%%  (matched / events in key)"
               % r["percent"])
    out.append("Minutes off on matched events: %d total" % r["minutes_off"])
    out.append("Total minutes: key %d, AI %d" % (r["key_minutes"], r["ai_minutes"]))
    out.append("")
    out.append("Per note")
    for note, n in r["notes"].items():
        out.append("  %-18s key %d  matched %d  missed %d  extra %d"
                   % (note, n["key"], n["matched"], n["missed"], n["extra"]))
    out.append("")
    out.append("Missed events (a person should check each one):")
    out += ["  - " + fmt_event(e) for e in r["missed"]] or ["  (none)"]
    out.append("")
    out.append("Extra events (planned work, a material wait, or real downtime the key left out?):")
    out += ["  - " + fmt_event(e) for e in r["extra"]] or ["  (none)"]
    out.append("")
    out.append("This is a measuring aid. A person reviews the misses and the extras")
    out.append("before quoting any percentage.")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Score an AI downtime list against the answer key.")
    p.add_argument("answer_key")
    p.add_argument("ai_output")
    p.add_argument("--tolerance", type=int, default=5,
                   help="minutes either way that still count as a match (default 5)")
    args = p.parse_args(argv)
    try:
        key = read_events(args.answer_key)
        ai = read_events(args.ai_output)
    except (OSError, ValueError) as err:
        print("Could not read the files: %s" % err, file=sys.stderr)
        return 2
    print(report(score(key, ai, args.tolerance)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
