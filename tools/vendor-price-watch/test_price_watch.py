"""Tests for price_watch.py. Run from this folder:  python3 -m unittest -v"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import price_watch as pw  # noqa: E402

SAMPLE = os.path.join(HERE, "..", "..", "sample-data", "fab-shop", "vendor-prices.csv")
MATERIALS = os.path.join(HERE, "..", "..", "sample-data", "fab-shop", "materials.csv")
HEADER = "week_starting,supplier,item,unit,price\r\n"


def write_tmp(test, text, name="prices.csv", binary=False):
    folder = tempfile.mkdtemp()
    test.addCleanup(lambda: __import__("shutil").rmtree(folder, ignore_errors=True))
    path = os.path.join(folder, name)
    with open(path, "wb") as handle:
        handle.write(text if binary else text.encode("utf-8"))
    return path


def series_csv(item, supplier, prices, unit="lb", start="2026-09-28"):
    """One supplier's weekly prices as CSV text (no header). Weeks run every 7 days."""
    import datetime
    day = datetime.date.fromisoformat(start)
    lines = []
    for p in prices:
        if p is not None:                       # None = a missing week
            lines.append("%s,%s,%s,%s,%s\r\n" % (day.isoformat(), supplier, item, unit, p))
        day += datetime.timedelta(days=7)
    return "".join(lines)


def find(rows, item, supplier=None):
    return [r for r in rows if r["item"] == item and (supplier is None or r["supplier"] == supplier)]


class SampleFileSignals(unittest.TestCase):
    """The four signals planted in sample-data/fab-shop/vendor-prices.csv."""

    @classmethod
    def setUpClass(cls):
        cls.result = pw.analyze(pw.read_prices(SAMPLE), pw.read_materials(MATERIALS), 5.0)

    def test_latest_week(self):
        self.assertEqual(self.result["latest"].isoformat(), "2026-11-30")

    def test_plate_rise_for_supplier_a_stuck(self):
        rises = find(self.result["rises"], "A36 plate 1/4 in", "Supplier A")
        self.assertEqual(len(rises), 1)
        self.assertAlmostEqual(rises[0]["pct"], 7.9, places=1)
        self.assertEqual(rises[0]["low_week"].isoformat(), "2026-10-19")
        self.assertEqual(rises[0]["cheapest"], "Supplier B")
        self.assertEqual(len(find(self.result["rises"], "A36 plate 1/2 in", "Supplier A")), 1)

    def test_supplier_b_cheapest_on_plate_now(self):
        for item in ("A36 plate 1/4 in", "A36 plate 1/2 in"):
            row = find(self.result["cheapest"], item)[0]
            self.assertEqual(row["supplier"], "Supplier B")
            self.assertIn("Before that it was Supplier A", row["note"])

    def test_supplier_c_cheapest_on_tube_every_week(self):
        row = find(self.result["cheapest"], "Square tube 2x2x1/8")[0]
        self.assertEqual(row["supplier"], "Supplier C")
        self.assertIn("every week", row["note"])

    def test_hr_sheet_jump_is_a_spike_not_a_rise(self):
        spikes = find(self.result["spikes"], "HR sheet 11 ga", "Supplier B")
        self.assertEqual(len(spikes), 1)
        self.assertEqual(spikes[0]["week"].isoformat(), "2026-10-12")
        self.assertAlmostEqual(spikes[0]["pct"], 15.0, delta=0.5)
        self.assertEqual(find(self.result["rises"], "HR sheet 11 ga"), [])

    def test_gas_rise_from_supplier_e_stuck(self):
        rises = find(self.result["rises"], "Shielding gas 75/25 cylinder", "Supplier E")
        self.assertEqual(len(rises), 1)
        self.assertAlmostEqual(rises[0]["pct"], 18.0, delta=1.0)

    def test_nothing_else_is_flagged(self):
        self.assertEqual(len(self.result["rises"]), 3)
        self.assertEqual(len(self.result["spikes"]), 1)

    def test_text_report_has_every_section_and_footer(self):
        text = pw.render_text(self.result, "vendor-prices.csv", "materials.csv")
        for heading in ("CHEAPEST THIS WEEK", "CHANGED MORE THAN 5% SINCE LAST WEEK",
                        "PRICE RISES THAT STUCK", "ONE-WEEK SPIKES",
                        "YOUR COST LIST IS OUT OF DATE", "Walt decides."):
            self.assertIn(heading, text)

    def test_html_report_is_self_contained(self):
        page = pw.render_html(self.result, "vendor-prices.csv", "materials.csv")
        self.assertIn("Made from the file: vendor-prices.csv and materials.csv", page)
        self.assertIn("<table>", page)
        self.assertIn("--bg:", page)                  # CSS custom properties
        for banned in ("http://", "<script", "src=", "@import", "url("):
            self.assertNotIn(banned, page)
        # the only links are the licence footer, and they are plain text links
        self.assertEqual(page.count("href="), 2)


class SpikeVersusRise(unittest.TestCase):
    def analyze(self, prices, threshold=5.0):
        text = HEADER + series_csv("Widget", "Supplier A", prices)
        path = write_tmp(self, text)
        return pw.analyze(pw.read_prices(path), None, threshold)

    def test_one_week_jump_then_back_is_a_spike(self):
        r = self.analyze([10, 10, 12, 10, 10, 10])
        self.assertEqual(len(r["spikes"]), 1)
        self.assertEqual(r["rises"], [])

    def test_jump_that_stays_is_a_rise(self):
        r = self.analyze([10, 10, 12, 12, 12, 12])
        self.assertEqual(r["spikes"], [])
        self.assertEqual(len(r["rises"]), 1)
        self.assertAlmostEqual(r["rises"][0]["pct"], 20.0)

    def test_jump_in_the_latest_week_is_a_change_to_watch_not_yet_a_rise(self):
        r = self.analyze([10, 10, 10, 10, 10, 12])
        self.assertEqual(len(r["changed"]), 1)
        self.assertIn("First week", r["changed"][0]["note"])
        self.assertEqual(r["rises"], [])
        self.assertEqual(r["spikes"], [])

    def test_gradual_climb_counts_as_a_rise(self):
        r = self.analyze([10, 10, 10, 10.3, 10.6, 10.9])
        self.assertEqual(len(r["rises"]), 1)

    def test_price_that_fell_back_is_not_a_rise(self):
        r = self.analyze([10, 10, 12, 11, 10, 10])
        self.assertEqual(r["rises"], [])


class Threshold(unittest.TestCase):
    def test_threshold_decides_what_is_flagged(self):
        path = write_tmp(self, HEADER + series_csv("Widget", "Supplier A", [10, 10, 10, 10, 10.6, 10.6, 10.6]))
        prices = pw.read_prices(path)
        self.assertEqual(len(pw.analyze(prices, None, 5.0)["rises"]), 1)
        self.assertEqual(len(pw.analyze(prices, None, 10.0)["rises"]), 0)
        self.assertEqual(len(pw.analyze(prices, None, 3.0)["rises"]), 1)

    def test_changed_since_last_week_uses_threshold(self):
        path = write_tmp(self, HEADER + series_csv("Widget", "Supplier A", [10, 10, 10, 10.7]))
        prices = pw.read_prices(path)
        self.assertEqual(len(pw.analyze(prices, None, 5.0)["changed"]), 1)
        self.assertEqual(len(pw.analyze(prices, None, 8.0)["changed"]), 0)

    def test_heading_shows_the_threshold(self):
        path = write_tmp(self, HEADER + series_csv("Widget", "Supplier A", [10, 10, 10]))
        result = pw.analyze(pw.read_prices(path), None, 8.0)
        self.assertIn("CHANGED MORE THAN 8% SINCE LAST WEEK", pw.render_text(result, "p.csv"))


class AwkwardFiles(unittest.TestCase):
    def test_bom_and_crlf_are_fine(self):
        raw = b"\xef\xbb\xbf" + (HEADER + series_csv("Widget", "Supplier A", [10, 11])).encode()
        rows = pw.read_prices(write_tmp(self, raw, binary=True))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["item"], "Widget")

    def test_lf_only_and_dollar_signs_are_fine(self):
        text = "week_starting,supplier,item,unit,price\n2026-09-28,Supplier A,Widget,lb,\"$1,200.50\"\n"
        rows = pw.read_prices(write_tmp(self, text))
        self.assertAlmostEqual(rows[0]["price"], 1200.50)

    def test_week_missing_for_everyone_does_not_make_a_fake_spike(self):
        text = HEADER + series_csv("Widget", "Supplier A", [10, 10, None, 12, 10, 10])
        result = pw.analyze(pw.read_prices(write_tmp(self, text)), None, 5.0)
        self.assertEqual(result["spikes"], [])        # can't call it a spike across a gap

    def test_missing_week_is_reported_in_notes(self):
        text = (HEADER + series_csv("Widget", "Supplier A", [10, 10, None, 10, 10])
                + series_csv("Widget", "Supplier B", [11, 11, 11, 11, 11]))
        result = pw.analyze(pw.read_prices(write_tmp(self, text)), None, 5.0)
        self.assertTrue(any("missing 1 week" in n for n in result["notes"]))

    def test_supplier_with_no_quote_this_week_is_left_out(self):
        text = (HEADER + series_csv("Widget", "Supplier A", [10, 10, 10, 10])
                + series_csv("Widget", "Supplier B", [9, 9, 9, None]))
        result = pw.analyze(pw.read_prices(write_tmp(self, text)), None, 5.0)
        row = result["cheapest"][0]
        self.assertEqual(row["supplier"], "Supplier A")
        self.assertIn("Only Supplier A quoted this week", row["note"])
        self.assertTrue(any("no quote for the week" in n for n in result["notes"]))

    def test_item_with_one_supplier(self):
        text = HEADER + series_csv("Widget", "Supplier A", [10, 10, 10, 10])
        result = pw.analyze(pw.read_prices(write_tmp(self, text)), None, 5.0)
        row = result["cheapest"][0]
        self.assertIsNone(row["next_supplier"])
        self.assertIn("Only Supplier A sells this", row["note"])
        self.assertIn("none to compare", pw.render_text(result, "p.csv"))

    def test_bad_price_names_the_row(self):
        text = HEADER + "2026-09-28,Supplier A,Widget,lb,call for price\r\n"
        with self.assertRaises(pw.PriceFileError) as ctx:
            pw.read_prices(write_tmp(self, text))
        self.assertIn("Row 2", str(ctx.exception))

    def test_bad_date_names_the_row(self):
        text = HEADER + "last tuesday,Supplier A,Widget,lb,10\r\n"
        with self.assertRaises(pw.PriceFileError) as ctx:
            pw.read_prices(write_tmp(self, text))
        self.assertIn("Row 2", str(ctx.exception))

    def test_other_heading_names_are_accepted(self):
        text = "Date,Vendor,Material,UOM,Unit Price\n2026-09-28,Supplier A,Widget,lb,10\n"
        rows = pw.read_prices(write_tmp(self, text))
        self.assertEqual(rows[0]["supplier"], "Supplier A")


class CostList(unittest.TestCase):
    def test_stale_cost_found_and_name_in_parentheses_matches(self):
        prices = write_tmp(self, HEADER + series_csv("HR sheet 11 ga", "Supplier A", [80, 80, 80, 80], "sheet"))
        mats = write_tmp(self, "material,unit,current_cost,supplier\r\n"
                               "HR sheet 11 ga (4x8),sheet,70.00,Supplier A\r\n"
                               "Mystery bar,ft,1.00,Supplier D\r\n", name="m.csv")
        result = pw.analyze(pw.read_prices(prices), pw.read_materials(mats), 5.0)
        self.assertEqual(len(result["stale"]), 1)
        self.assertAlmostEqual(result["stale"][0]["pct"], 14.29, places=1)
        self.assertTrue(any("Mystery bar" in n for n in result["notes"]))

    def test_sample_cost_list_is_current(self):
        result = pw.analyze(pw.read_prices(SAMPLE), pw.read_materials(MATERIALS), 5.0)
        self.assertEqual(result["stale"], [])

    def test_no_materials_means_no_cost_list_section(self):
        result = pw.analyze(pw.read_prices(SAMPLE), None, 5.0)
        self.assertNotIn("COST LIST", pw.render_text(result, "p.csv"))


class CommandLine(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "price_watch.py")] + list(args),
                              capture_output=True, text=True)

    def test_bad_header_gives_plain_message_and_nonzero_exit(self):
        path = write_tmp(self, "when,who,what\r\n2026-09-28,Supplier A,Widget\r\n")
        done = self.run_tool(path)
        self.assertNotEqual(done.returncode, 0)
        self.assertTrue(done.stderr.startswith("Problem:"))
        self.assertIn("week_starting", done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        self.assertEqual(done.stdout, "")

    def test_empty_file_gives_plain_message(self):
        done = self.run_tool(write_tmp(self, ""))
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("empty", done.stderr)
        self.assertNotIn("Traceback", done.stderr)

    def test_missing_file_gives_plain_message(self):
        done = self.run_tool(os.path.join(tempfile.gettempdir(), "no-such-prices-file.csv"))
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("Can't open", done.stderr)
        self.assertNotIn("Traceback", done.stderr)

    def test_bad_materials_header_is_reported(self):
        mats = write_tmp(self, "a,b,c\r\n1,2,3\r\n", name="m.csv")
        done = self.run_tool(SAMPLE, "--materials", mats)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("m.csv", done.stderr)

    def test_sample_run_writes_all_three_outputs(self):
        folder = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__("shutil").rmtree(folder, ignore_errors=True))
        html_path, md_path = os.path.join(folder, "r.html"), os.path.join(folder, "r.md")
        done = self.run_tool(SAMPLE, "--materials", MATERIALS, "--html", html_path, "--md", md_path)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("ONE-WEEK SPIKES", done.stdout)
        with open(html_path, encoding="utf-8") as h:
            self.assertIn("Made from the file", h.read())
        with open(md_path, encoding="utf-8") as m:
            self.assertIn("## Price rises that stuck", m.read())

    def test_threshold_must_be_positive(self):
        done = self.run_tool(SAMPLE, "--threshold", "0")
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("Problem:", done.stderr)


if __name__ == "__main__":
    unittest.main()
