# A prompt to build your own version

This is a prompt you can give Codex to build your own version of an inventory dashboard, for your
own spreadsheet columns. You do not need it to use the dashboard in this folder.

**Before you start**

- Use a **copy** of your sheet, or a few made-up rows. Don't paste customer names or contact
  details, card or bank numbers, or passwords.
- Codex will draft the page. Open it and try it on your sample rows before you trust it.
- The owner decides what to order. The dashboard only drafts a list.

## The prompt

Fill in the parts in [brackets], then paste everything below the line.

---

```
Build me a small inventory dashboard as ONE self-contained file, index.html.
It must open by double-clicking it (no server), use no libraries and no internet, and
never upload anything. I will pick my CSV files in the page; they stay on my computer.

About my business: [what you sell, in one sentence].

My files (these are my real column names):
- Stock file: [list your columns, e.g. sku, name, supplier, cost, on_hand, reorder_at, reorder_qty]
- Sales file: [list your columns, e.g. week_starting, sku, units_sold, revenue]
My dates look like [e.g. 2026-11-23 or 11/23/2026].

Show:
1. Summary tiles: stock value at cost, number of items at or below reorder point,
   number of slow movers, and units sold in the last 4 weeks.
2. A "Reorder now" table: items where on hand is at or below the reorder point. Include
   average units sold per week over the last 4 weeks and weeks of stock left. Suggest the
   reorder quantity from my sheet, labelled "suggested - I decide".
3. A "Slow movers" table: items in stock with [your rule, e.g. 2 or fewer units sold in 4
   weeks], with cash tied up at cost.
4. My top 10 sellers over the last 4 weeks.
5. A simple chart of weekly units by [category / supplier], plus the same numbers in a table.
6. A button to download the reorder list as a CSV file. It is a DRAFT. It must never order
   or send anything.

Rules for the page:
- If my file is missing a column, say so in plain words and name the columns it expects.
- Handle a byte-order mark at the start of the file, Windows line endings, and quoted
  fields that contain commas.
- Use real HTML tables with header cells, labels on every input, readable contrast, a layout
  that works on a phone, and a print style.
- Put colours and fonts in CSS variables at the top so I can change them.
- Include a button that loads a few made-up sample rows so I can try it first.

When you are done, also write a short Python script (standard library only) that works out
the same reorder list and slow movers from my CSV files and prints them as text, so I can
check the page's numbers.
```

---

## Check before you trust it

1. **Try it on made-up rows first**, not your real sheet.
2. **Add up one item by hand** and compare it with the page.
3. **Count the low-stock items** in your sheet and compare with the tile.
4. **Break it on purpose:** open a file with a column renamed. The page should name the missing column.
5. **Confirm nothing is sent.** The page should have no outside links, and the download should draft a list and order nothing.

---

*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
