# Weekly vendor price watch

*Last checked: December 2, 2026. A demonstration on a fictional business (Example Fab Shop, owner Walt). The sample prices are made up.*

Every Monday, this tool reads your suppliers' price sheet and writes a one-page report in plain
words: who is cheapest this week, what moved, which price rises are real, and which jumps were
only a one-week blip. It **recommends only**. It never orders, emails or changes anything. The
owner decides what to do.

## What it reads, and where the output goes

| It reads | What it is |
| --- | --- |
| A price sheet (CSV) | One row per supplier, item and week, with the columns `week_starting`, `supplier`, `item`, `unit`, `price`. Sample: [`../../sample-data/fab-shop/vendor-prices.csv`](../../sample-data/fab-shop/vendor-prices.csv) |
| Your cost list (CSV), optional | The costs you quote from, with the columns `material`, `unit`, `current_cost`, `supplier`. Sample: [`../../sample-data/fab-shop/materials.csv`](../../sample-data/fab-shop/materials.csv) |

- **Output:** the report prints on screen. If you add `--html report.html` or `--md report.md`,
  it also saves those files, in the folder you name. Nothing else is written.
- **It stays on your computer.** It makes no internet connection and sends nothing anywhere.
- **What not to put in the sheet:** customer names or contact details, card or bank numbers, and
  passwords. A price sheet doesn't need any of them.

## What's in the report

1. **Cheapest this week.** The lowest quote for each item, and how far under the next cheapest it is. It also tells you when the cheapest supplier changed.
2. **Changed more than 5% since last week.** Any one supplier's price that moved that much in a week.
3. **Price rises that stuck.** Up 5% or more over the last 6 weeks and still up. Time to re-check open quotes and ask other suppliers.
4. **One-week spikes.** Jumped, then came back the next week. Worth a phone call, not a change of supplier.
5. **Your cost list is out of date.** Only when you give it your cost list. It lists materials where your number is 1% or more away from this week's cheapest quote.

A note at the bottom lists anything odd in the file: a supplier that skipped a week, an item only one supplier sells, or items on your cost list that the price sheet doesn't cover.

The 5% is yours to change with `--threshold`. Use `--threshold 3` to see smaller moves.

## Install Python (one time)

The tool is one Python file. It needs Python 3.9 or newer and nothing else. No add-ons to install.

- **Mac:** download the macOS installer from [python.org/downloads](https://www.python.org/downloads/)
  and double-click it. Python's own guide says the download is a standard installer package that
  runs natively on both Apple Silicon and Intel Macs
  ([Python docs](https://docs.python.org/3/using/mac.html)).
- **Windows:** download the Python install manager from [python.org/downloads](https://www.python.org/downloads/)
  or install it from the Microsoft Store. Afterwards, the `python` and `py` commands should work
  in a terminal ([Python docs](https://docs.python.org/3/using/windows.html)).

Check it worked. Open Terminal (Mac) or PowerShell (Windows) and type:

```
python3 --version
```

On Windows, type `python --version` instead. You should see a version number that starts with `Python 3`. Any
3.9 or newer is fine.

## Run it each week

1. **Add this week's prices** to the bottom of your price sheet, one row per supplier and item, with the Monday date in `week_starting`. Save it as CSV.
2. **Open Terminal or PowerShell in this folder** (`tools/vendor-price-watch`).
3. **Try it on the sample data first:**

```
python3 price_watch.py ../../sample-data/fab-shop/vendor-prices.csv --materials ../../sample-data/fab-shop/materials.csv
```

4. **Run it on your own sheet.** Replace the file names with yours (on Windows, use `python` instead of `python3`):

```
python3 price_watch.py my-prices.csv --materials my-costs.csv --html report.html --md report.md
```

5. **Read the report** (open `report.html` in your browser), then decide. Nothing has been ordered or sent.

Handy extras:

```
python3 price_watch.py my-prices.csv --threshold 3
python3 price_watch.py --help
```

`sample-report.html` and `sample-report.md` in this folder are what the sample data produces.

If something is wrong with your file, the tool says so in one plain line (for example, which
column is missing or which row has a price it can't read) and stops. It never guesses.

## Use your own suppliers' price sheet

Your sheet has to be one row per **supplier, item and week**. The tool finds the columns by
their heading names. It already accepts a few alternatives, such as `vendor` for `supplier`,
`material` for `item` and `date` for `week_starting`. It reads dates like `2026-11-30` or
`11/30/2026`, and prices with or without a `$`.

- **Easiest:** rename the headings in your sheet to `week_starting, supplier, item, unit, price`.
- **Or:** open `price_watch.py` in any text editor and add your heading to the matching list at
  the top, under `PRICE_COLUMNS`. Save it and run again.
- **Sheet with one column per supplier?** Reshape it to one row per supplier and item first.
  You can ask ChatGPT to do the reshaping, then check a few prices by eye.
- **Item names must match** from week to week and across suppliers. "A36 plate 1/4 in" and
  "A36 Plate 1/4" count as two different items.
- **Other settings** sit at the top of `price_watch.py`: the name in the footer (`OWNER_NAME`),
  how many weeks back counts as "recent" (`RECENT_WEEKS`), and how far off the cost list can be
  before it is flagged (`COST_LIST_TOLERANCE`).

## How it decides

- A **rise that stuck** is a price that is at least the threshold above its lowest point in the last 6 weeks, and was already up a week ago.
- A **spike** is a jump of at least the threshold that is back near the old price a week later. The tool only calls it a spike when it has all three weeks.
- A price that jumps this week can't be sorted yet. It shows under "Changed", with a note to check next week.
- **Cheapest** uses only the quotes for the latest week. A supplier with no quote that week is left out and noted.

## Run the tests

```
python3 -m unittest -v
```

The tests check that the four planted signals in the sample data are found and labeled
correctly, that a spike isn't mistaken for a rise, and that a bad file gets a clear message.

## Check before you trust it

1. **Spot-check one price.** Pick one line in the report and find the same price on the supplier's latest quote or invoice.
2. **Is the sheet current?** The report says "Week of ..." at the top. It must be this Monday. If it isn't, you're reading old news.
3. **Is a "spike" really a spike?** Look at the next week's price. If it hasn't come back, treat it as a rise and call the supplier.
4. **Do item names and units match?** The tool compares like with like only if the names are the same. A "per lb" price next to a "per ton" price will look like a huge change.
5. **Read the cost list line before you quote from it.** Update your numbers yourself. The tool never changes your cost list.

## Sources

All checked December 2, 2026.

- [Python downloads](https://www.python.org/downloads/)
- [Using Python on macOS](https://docs.python.org/3/using/mac.html) (Python docs)
- [Using Python on Windows](https://docs.python.org/3/using/windows.html) (Python docs)

---

*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
