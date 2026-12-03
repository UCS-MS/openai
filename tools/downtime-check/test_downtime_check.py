"""Tests for score.py and weekly_summary.py. Run: python3 -I test_downtime_check.py"""
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python3 -I does not add the script folder itself

import score  # noqa: E402
import weekly_summary  # noqa: E402

KEY = os.path.join(HERE, "..", "..", "sample-data", "fab-shop", "shift-notes",
                   "downtime-answer-key.csv")
FIXTURE = os.path.join(HERE, "test-fixtures", "imperfect-output.csv")

# Total column of the presenter key in shift-notes/README.md.
PRESENTER_TOTALS = {
    "2026-11-09-day": 65, "2026-11-10-day": 60, "2026-11-11-second": 110,
    "2026-11-12-day": 50, "2026-11-13-second": 50, "2026-11-16-day": 90,
    "2026-11-17-second": 45, "2026-11-18-day": 55, "2026-11-19-second": 110,
    "2026-11-20-day": 45,
}


class AnswerKeyTests(unittest.TestCase):
    def setUp(self):
        self.key = score.read_events(KEY)

    def test_event_count(self):
        # The presenter key lists 21 events (2+2+2+2+3+2+2+2+2+2).
        self.assertEqual(len(self.key), 21)

    def test_per_note_totals_match_presenter_key(self):
        totals = {}
        for e in self.key:
            totals[e["note"]] = totals.get(e["note"], 0) + e["minutes"]
        self.assertEqual(totals, PRESENTER_TOTALS)

    def test_crlf_line_endings(self):
        with open(KEY, "rb") as f:
            data = f.read()
        self.assertEqual(data.count(b"\n"), data.count(b"\r\n"))

    def test_planned_work_and_shortage_not_in_key(self):
        causes = " ".join(e["cause"].lower() for e in self.key)
        for word in ("color change", "bearing swap", "plate", "shortage"):
            self.assertNotIn(word, causes)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.key = score.read_events(KEY)

    def test_key_against_itself_is_100_percent(self):
        r = score.score(self.key, self.key)
        self.assertEqual(len(r["matched"]), 21)
        self.assertEqual(r["percent"], 100.0)
        self.assertEqual(r["missed"], [])
        self.assertEqual(r["extra"], [])
        self.assertEqual(r["minutes_off"], 0)

    def test_imperfect_fixture(self):
        r = score.score(self.key, score.read_events(FIXTURE))
        self.assertEqual(len(r["matched"]), 18)
        self.assertEqual(len(r["missed"]), 3)
        self.assertEqual(len(r["extra"]), 4)
        self.assertEqual(r["minutes_off"], 3)
        self.assertAlmostEqual(r["percent"], 100.0 * 18 / 21)
        missed = sorted((e["note"], e["machine"]) for e in r["missed"])
        self.assertEqual(missed, [("2026-11-10-day", "MIG bay 3"),
                                  ("2026-11-11-second", "Powder coat oven"),
                                  ("2026-11-16-day", "Powder coat conveyor")])
        extras = sorted((e["note"], e["minutes"]) for e in r["extra"])
        self.assertEqual(extras, [("2026-11-11-second", 60), ("2026-11-12-day", 120),
                                  ("2026-11-18-day", 45), ("2026-11-20-day", 60)])

    def test_tolerance_changes_result(self):
        ai = score.read_events(FIXTURE)
        tight = score.score(self.key, ai, tolerance=0)
        loose = score.score(self.key, ai, tolerance=5)
        self.assertLess(len(tight["matched"]), len(loose["matched"]))

    def test_machine_families(self):
        f = score.family
        self.assertEqual(f("Saw"), f("Big saw"))
        self.assertEqual(f("Weld positioner bay 1"), f("Welding positioner"))
        self.assertEqual(f("MIG cell 1"), f("MIG bay 3"))
        self.assertNotEqual(f("Powder coat oven"), f("Powder coat conveyor"))
        self.assertNotEqual(f("Press brake"), f("Big saw"))

    def test_not_said_minutes_do_not_match(self):
        self.assertIsNone(score.parse_minutes("not said"))
        self.assertEqual(score.parse_minutes("25 min"), 25)

    def test_command_line_runs(self):
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "score.py"), KEY, KEY],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0)
        self.assertIn("Percent matched:            100.0%", out.stdout)


class WeeklySummaryTests(unittest.TestCase):
    def setUp(self):
        self.s = weekly_summary.summarize(weekly_summary.read_rows(KEY))

    def test_totals(self):
        self.assertEqual(self.s["total"], sum(PRESENTER_TOTALS.values()))
        self.assertEqual(self.s["total"], 680)
        self.assertEqual(self.s["events"], 21)
        self.assertEqual(sum(e["minutes"] for e in self.s["by_machine"]), 680)
        self.assertEqual(sum(e["minutes"] for e in self.s["by_day"]), 680)

    def test_worst_machine_first(self):
        top = self.s["by_machine"][0]
        self.assertEqual((top["label"], top["minutes"], top["events"]), ("Big saw", 180, 4))
        mins = [e["minutes"] for e in self.s["by_machine"]]
        self.assertEqual(mins, sorted(mins, reverse=True))

    def test_by_day_matches_presenter_key(self):
        by_day = {e["label"]: e["minutes"] for e in self.s["by_day"]}
        for note, mins in PRESENTER_TOTALS.items():
            self.assertEqual(by_day[note[:10]], mins)

    def test_html_is_self_contained(self):
        page = weekly_summary.html_report(self.s, "downtime-answer-key.csv")
        self.assertIn("<table>", page)
        self.assertIn("<svg", page)
        self.assertIn("var(--bar)", page)
        self.assertIn("Demo business, fictional. All data made up.", page)
        self.assertIsNone(re.search(r"https?://|<script|<link", page))

    def test_sample_summary_file_is_current(self):
        path = os.path.join(HERE, "sample-summary.html")
        with open(path, encoding="utf-8") as f:
            self.assertEqual(f.read(),
                             weekly_summary.html_report(self.s, "downtime-answer-key.csv"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
