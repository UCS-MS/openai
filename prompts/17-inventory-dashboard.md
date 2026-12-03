# Inventory check in ChatGPT (no install)

*Upload your stock sheet and your sales sheet, and ask ChatGPT, one step at a time, what to
reorder, what is not selling and what sells best. Everything here is a draft. The owner decides
what to order. This works the same way for the fictional **Example Gift Boutique** (owner Priya)
in `sample-data/gift-boutique/`, which is a demonstration, not a client result.*

If you would rather not use ChatGPT, the [inventory dashboard tool](../tools/inventory-dashboard/)
does the same job in your browser, and nothing leaves your computer.

## What to upload

Two CSV files (export each sheet with **Save As > CSV**):

- **Stock file:** `sku, product, category, supplier, unit_cost, retail_price, on_hand, reorder_point, reorder_qty`
- **Sales file:** `week_starting, sku, units_sold_in_store, units_sold_online, revenue`

Try it first with `sample-data/gift-boutique/products.csv` and `sales.csv`.

**Do not upload:** customer names or contact details, card or bank numbers, passwords, supplier
bank details, or a sheet that mixes in any of those. Delete those columns first.

**Where to do it:** put the two files in a ChatGPT **Project** so you can come back to them. A
Project holds your files, and **Always ask** makes ChatGPT check with you before it acts. See
[Set up ChatGPT Business](../setups/chatgpt-business.md).

## The prompts, in order

Replace `[brackets]`. Paste one at a time and read each answer before the next.

**1. Check it read the files**

```
I attached my stock file and my sales file. Don't analyze yet. Tell me:
how many products, which columns each file has, and the first and last week_starting
in the sales file. If a column I expect is missing, say which one.
```

**2. Reorder list**

```
Use the last 4 weeks of sales: the newest week_starting and the 3 weeks before it.
List every product where on_hand is at or below reorder_point. For each, show:
sku, product, supplier, on_hand, reorder_point, units sold in the last 4 weeks,
average units per week (that total divided by 4), weeks of stock left
(on_hand divided by that average), and the reorder_qty from my sheet as the
suggested order. Sort by weeks of stock left, lowest first. Show your arithmetic for
the top 3. Don't invent numbers. This is a draft; I decide what to order.
```

**3. Slow movers**

```
List every product with on_hand above 0 and 2 or fewer units sold (store plus online)
in the last 4 weeks. For each show sku, product, on_hand, units sold in the last 4
weeks, the last week it sold, and cash tied up (on_hand times unit_cost). Sort by cash
tied up, biggest first, and give the total. Remind me that a brand-new item may just
not have had time to sell.
```

**4. Top sellers**

```
Show my 10 best sellers by units sold in the last 4 weeks (store plus online), with
units and revenue for each. Break ties by sku.
```

**5. A chart**

```
Make a chart of units sold per week, stacked by category, for every week in the sales
file. Label the weeks and categories in plain text, and also give me the same numbers
as a table.
```

**6. A draft list to look over**

```
Turn the reorder list from step 2 into a table I can copy into a spreadsheet: sku,
product, supplier, suggested order qty, estimated cost (qty times unit_cost). Mark it
"DRAFT - not ordered". Don't contact anyone or order anything.
```

## Cross-check one number by hand

Pick one item from the reorder list. In your sales file, add its units (store plus online) for
the last 4 weeks. Divide by 4, then divide on_hand by that.

*Example written for this guide.* For the sample boutique's pine and fir candle (CAN-103), the last
4 weeks add up to 70 units. That is 17.5 a week, and with 7 on hand it has about 0.4 weeks left.
If ChatGPT's number for your item doesn't match yours, don't use the list yet. Ask it to show
the rows it added.

## Check before you trust it

1. **It read the right files:** product count and week dates in step 1 match your sheets.
2. **One item checks out by hand** using the steps above.
3. **The low-stock count is right:** filter your stock sheet for on hand at or below reorder point and compare.
4. **No made-up items or numbers:** every sku in its answer is in your stock file.
5. **Nothing was ordered.** It's a draft, and you decide every quantity.

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
