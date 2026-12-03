# Weekly vendor price watch in ChatGPT (no install)

*Each Monday, upload your supplier price sheet to ChatGPT and ask it, one step at a time, who is
cheapest, what moved, and whether a jump is a real rise or a one-week blip. Everything here is a
draft and a recommendation. Walt, the owner in our example, decides what to do. This uses the
fictional **Example Fab Shop** in `sample-data/fab-shop/`, a demonstration, not a client result.*

If you'd rather run a small program on your own computer, the
[vendor price watch tool](../tools/vendor-price-watch/README.md) does the same job and makes no
internet connection.

## What to upload

Each Monday, attach the **price sheet** to a new chat. It is a CSV file (export with **Save As >
CSV**) with one row per supplier, item and week:

`week_starting, supplier, item, unit, price`

Optional: your **cost list**, with `material, unit, current_cost, supplier`.

Try it first with `sample-data/fab-shop/vendor-prices.csv` and `materials.csv`.

**Do not upload:** customer names or contact details, card or bank numbers, passwords, or a
sheet that mixes any of those in. Delete those columns first.

**Where to do it:** put the cost list in a ChatGPT **Project** so it is there every week. A
Project holds your files, and **Always ask** makes ChatGPT check with you before it acts. See
[Set up ChatGPT Business](../setups/chatgpt-business.md).

**A scheduled task can remind you, but it can't do the work.** Scheduled tasks can't read
project files ([setups/chatgpt-business.md](../setups/chatgpt-business.md#step-6-give-chatgpt-your-business-facts)),
so a Monday scheduled task can only remind the owner to upload the new sheet. You still attach
the file and run the prompts below yourself.

## The prompts, in order

Replace `[brackets]`. Paste one at a time and read each answer before the next.

**1. Check it read the file**

```
I attached my supplier price sheet. Don't analyze yet. Tell me: how many rows, which
columns it has, the first and last week_starting, how many suppliers, and the exact item
names. If a column I expect is missing, or any price isn't a number, say which row. Don't
fix anything yourself.
```

**2. Cheapest this week**

```
Use only the latest week_starting in the file. For each item, show the cheapest supplier,
its price and unit, the next cheapest supplier and price, and how much less the cheapest is
(dollars and percent of the next cheapest). If only one supplier quoted an item, say so.
Use the exact item names from the file. Use only numbers from the file. This is a draft.
```

**3. What changed since last week**

```
For every supplier and item, compare the latest week with the week before it. List only the
ones that moved [5]% or more. Show last week's price, this week's price and the percent
change, and show the arithmetic. Don't guess a reason.
```

**4. Rises that stuck, and one-week spikes**

```
Look at each supplier's price for each item across all the weeks.
- A "rise that stuck": the latest price is at least [5]% above that supplier's lowest price
  in the last 6 weeks, and last week's price was already up too. Show the low price and its
  week, the price now, the percent, and whether that supplier is still the cheapest.
- A "one-week spike": the price jumped at least [5]% from one week to the next, and was back
  near the old price the week after. Call these spikes, never rises. Show the normal price,
  the spike price, the week and the percent.
Keep the two lists separate. If a price jumped this week and I can't tell yet which it is,
put it under "watch next week". Show your arithmetic for each line.
```

**5. Is my cost list out of date?** (only if you attached it)

```
Compare each material on my cost list with this week's cheapest price for the same item.
Ignore a size note in brackets, like "(4x8)", when matching names. List the ones where my
number is [1]% or more away from the cheapest price: my number, this week's cheapest, the
supplier and the percent. Then list items on one list that are missing from the other. Don't
change my list. I'll update it myself.
```

**6. The brief for the owner**

```
Write a short brief for the owner from the answers above. First a one-sentence headline.
Then at most three suggested actions, each worded as a suggestion, such as "Ask Supplier B
and C to quote before the next order". Then the five sections: cheapest this week, changed
since last week, rises that stuck, one-week spikes, cost list. For a spike, suggest a phone
call to ask what happened, not changing suppliers. Use short sentences and the exact item
names. Don't add anything that isn't in the file. End with: "This is a draft and a
recommendation. Nothing has been ordered or sent. The owner decides."
```

ChatGPT drafts and the owner acts. Don't ask it to email a supplier or place an order. If it
offers to, say no.

## Check before you trust it

1. **Spot-check one price against the supplier's quote.** Pick one price in the answer and compare it with the supplier's own latest quote or invoice. If it doesn't match, the sheet or the answer is wrong.
2. **Right week.** The answer names the latest week it used. It must be this Monday.
3. **Spike or rise.** For each spike, look at the next week's price in your sheet: it must be back down. For each rise, it must still be up.
4. **Do the arithmetic.** Work out three of the percent changes yourself from the old and new price.
5. **Nothing was sent.** No order, email or change to your cost list happened. You update the cost list yourself.

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
