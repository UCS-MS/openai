# Build your own price watch: a prompt for Codex

*A prompt you can give Codex to build your own version of the weekly vendor price watch, for
your suppliers' price sheet. Written for owners. You don't need to know how to code.*

**Before you start:** the owner (you) approves every result. Codex writes a small tool. Nothing
here sends, orders or pays for anything.

## What to have ready

1. **Your price sheet**, saved as a CSV. If you don't want to share real prices yet, use a copy
   with a few rows, or our made-up sample:
   [`sample-data/fab-shop/vendor-prices.csv`](../../sample-data/fab-shop/vendor-prices.csv).
2. **Your cost list**, if you have one, as a CSV.
3. **A folder** on your computer for the project.
4. **What not to share:** customer names and contact details, card or bank numbers, passwords.

## The prompt

Copy everything in the box. Fill in the `[brackets]` first.

```
Build me a small tool that reads my suppliers' weekly price sheet and writes a plain-language
report for me, the owner of [my business]. It only recommends. It must never order, email or
change anything, and it must make no internet connection.

MY FILES
- Price sheet: [file name]. Its columns are: [list your column headings, in order].
  Each row is [describe one row, for example "one supplier's price for one item for one week"].
  Dates look like [example, e.g. 2026-11-30 or 11/30/2026].
- [Optional] Cost list: [file name], columns: [headings].
- Open the files and look at them before you write anything. Tell me what you found.

WHAT THE REPORT MUST SAY, in plain words, with these headings:
1. "Cheapest this week": for each item, the cheapest supplier, its price, and how far under the
   next cheapest it is. If only one supplier sells an item, say so.
2. "Changed more than X% since last week": any supplier's price that moved by X% or more.
3. "Price rises that stuck": a price that is up X% or more compared with its lowest point in the
   last 6 weeks and is still up.
4. "One-week spikes": a price that jumped X% or more and was back near the old price the next
   week. Call these spikes, not rises. Tell me to phone the supplier, not to change suppliers.
5. "My cost list is out of date": my cost list compared with this week's cheapest price, if I
   give it a cost list.
X is 5 unless I say otherwise, and I should be able to change it when I run the tool.

RULES
- Use Python 3.9 or newer and nothing that needs installing. Standard library only.
- One file I can run with: python3 price_watch.py MY-PRICES.csv
- Handle the things real spreadsheets do: a missing week, a supplier with no price this week,
  an item only one supplier sells, a byte-order mark at the start of the file, Windows line
  endings, and prices written with a $ sign.
- If the file is wrong (a missing column, a price that isn't a number), stop and tell me in one
  plain sentence which row or column. Never guess.
- Also save the report as a single HTML page I can open from my computer, with real tables, and
  with the file name it was made from shown on it.
- Finish the report with: "This report only recommends. [My name] decides."
- Write tests with unittest. Include a small made-up example where a price jumps for one week
  and comes back (a spike) and another where it jumps and stays (a rise), and show that the
  tool tells them apart.
- Run the tests and run the tool on my file. Show me the real output. If something fails, say
  so. Do not tell me it works unless you ran it.
- When you're done, explain in plain words how to run it each week, and how to point it at a
  different price sheet.
```

## What to check in what Codex builds

Codex can build something that looks right and isn't. Check these before you rely on it.

1. **Run it on a file you already know the answer to.** Make a tiny sheet where you know which
   supplier is cheapest and that one price jumped. Does the report agree with you?
2. **Spike or rise?** Make one price jump for a single week then come back, and another that
   jumps and stays. The report must call the first a spike and the second a rise.
3. **Spot-check three prices** in the report against the supplier's own quote or invoice.
4. **Break the file on purpose.** Delete a column heading or type "abc" as a price. The tool
   should stop with a plain message, not a pile of error text and not a report with wrong numbers.
5. **Read what it can touch.** Ask Codex: "List every file this tool reads and writes, and every
   network connection it makes." The answer should be your price sheet, the report files you
   asked for, and no network at all. Nothing in it should send an email or place an order.

When all five pass, use it for a few weeks next to your usual way of checking prices before you
trust it alone.

---

*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
