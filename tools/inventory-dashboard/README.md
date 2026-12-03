# Inventory dashboard

Turn two spreadsheets (what is on your shelves, and what sold each week) into one page that shows
what to reorder, what is not selling, and what is selling best. It is a demonstration on a
fictional business, Example Gift Boutique, owned by Priya. It is not a client result.

- **It drafts only.** It never orders, emails or pays anything. The "reorder list" is a draft for
  the owner to look over.
- **Last checked:** December 2, 2026

## What it reads, and where it goes

It reads **two CSV files** that you choose:

| File | One row is | Columns it needs |
| --- | --- | --- |
| Stock file (`products.csv`) | one product | `sku, product, category, supplier, unit_cost, retail_price, on_hand, reorder_point, reorder_qty` |
| Sales file (`sales.csv`) | one product in one week | `week_starting, sku, units_sold_in_store, units_sold_online, revenue` |

**Nothing is uploaded.** The page reads your files inside your own browser. It has no way to send
them anywhere: no server, no tracking, no outside libraries. The only thing it ever writes is the
reorder list you click **Download** for, and that goes to your own Downloads folder.

**Don't put in** customer names or contact details, card or bank numbers, or passwords. You don't
need any of them here. A stock and sales sheet has none.

## Open it

1. Download this folder (or the whole repo as a ZIP and unzip it).
2. Open the `inventory-dashboard` folder. Keep `index.html` and `sample-data.js` together.
3. **Mac:** double-click `index.html`. **Windows:** double-click `index.html`.
   (If it opens in a text editor instead, right-click it and choose **Open with**, then your web
   browser.)
4. Click **Try it with the sample boutique data** to see it work. A yellow banner reminds you the
   data is made up.

It works with no internet. A web host can also serve the same two files as a plain page.

## Use your own spreadsheet

1. In your spreadsheet program, make sure the first row has **exactly** the column names above.
   Extra columns are fine and the order does not matter.
2. Use **File > Save As** or **Export** and choose **CSV (UTF-8)**. Do this once for the stock
   sheet and once for the sales sheet.
3. In the page, choose the stock file and the sales file (or drag both onto the box).
4. If a column is missing or a number is not a number, the page says which one. Fix the sheet and
   choose it again.

Dates in `week_starting` look like `2026-11-23`. `unit_cost` and `retail_price` are plain amounts
like `6.40`.

## How the numbers are worked out

- **Last 4 weeks** = the newest week in your sales file and the 3 weeks before it.
- **Reorder now:** items where `on_hand` is at or below `reorder_point`. **Weeks of stock left** =
  on hand divided by the average units sold per week over the last 4 weeks. The suggested order is
  the `reorder_qty` from your sheet. It is a suggestion: the owner decides.
- **Slow movers:** items in stock with **2 or fewer units sold in the last 4 weeks**. Cash tied up
  = on hand times unit cost. A brand-new item can land here only because it has not had time to
  sell.
- **Top 10 sellers:** most units sold in the last 4 weeks, in store plus online.
- **Stock value** = on hand times unit cost, added up.

Want to change what counts as slow? In `index.html`, find `SLOW_MAX_UNITS` near the top of the
script.

## Check the numbers a second way

`check_numbers.py` works out the same lists separately and prints them as plain text. It needs
Python 3.9 or newer and nothing else:

```
python3 -I check_numbers.py
python3 -I check_numbers.py path/to/products.csv path/to/sales.csv
```

If you change the sample files in `../../sample-data/gift-boutique/`, run
`python3 -I make_sample_data.py` to refresh `sample-data.js`.

## Change how it looks

The colours and fonts are the `--color-*` and `--font-*` lines at the top of the style block in
`index.html`. Change them and nothing else needs to move. The page prints cleanly: use your
browser's Print.

## Check before you trust it

1. **Pick one item from the reorder list** and add up its last 4 weeks of sales in the sales file by
   hand. It matches the page's "Avg units per week" (the page shows that total divided by 4).
2. **Count the low-stock items.** Filter your stock sheet to on hand at or below reorder point.
   The count matches the tile.
3. **Spot-check cash tied up.** Take one slow mover: on hand times unit cost matches the page.
4. **Look at the date line.** "Last 4 weeks" shows the dates you expect. Old sales data makes
   everything look slow.
5. **Read the reorder list as a draft.** It orders nothing, and you decide every quantity.

---

*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
