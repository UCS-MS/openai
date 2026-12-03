---
name: vendor-price-watch
description: Reads a weekly supplier price CSV and writes a plain-language brief for the owner covering the cheapest supplier per item, price changes, rises that stuck, one-week spikes and an out-of-date cost list. Use every Monday, or when the owner asks what changed in supplier prices. Drafts only.
---

# Vendor price watch

**Data it reads:** the weekly supplier price sheet (a CSV with the columns `week_starting`, `supplier`, `item`, `unit`, `price`, one row per supplier, item and week) and, if the owner gives it, the shop's cost list (`material`, `unit`, `current_cost`, `supplier`). Nothing else. No customer names, card or bank numbers, or passwords belong in either file.

**What it produces:** a short brief for the owner (Walt, in our example). It is a draft to review and a recommendation only. It never places an order, emails a supplier, changes the cost list or pays anything. The owner decides.

## Steps

1. **Read the files first.** Open the price CSV. Say which weeks it covers, how many suppliers and items it has, and which week is the latest. If a column is missing or a price isn't a number, stop and say exactly which, in plain words. Do not guess a fix.
2. **Use only the numbers in the file.** Never use prices you remember or find elsewhere. If something can't be worked out from the file, write "not in the file".
3. **Cheapest this week.** For each item, using only the latest week, name the cheapest supplier, its price per unit, and how far it is under the next cheapest (in dollars and percent). If only one supplier sells an item, or only one quoted this week, say so. If the cheapest supplier changed during the file, say since which week.
4. **Changed more than 5% since last week.** List each supplier price that moved 5% or more against the previous week. Use a different percent if the owner gives one. Show last week's price, this week's and the percent.
5. **Price rises that stuck.** A price is at least 5% above its lowest point in the last 6 weeks, and it was already up last week too. Show the low, the date of the low, the price now and the percent. Say whether that supplier is still the cheapest, or which supplier is now.
6. **One-week spikes.** A price that jumped 5% or more and was back near the old price the next week. Call it a spike, never a rise. Recommend a phone call to that supplier to ask what happened. Do not recommend changing suppliers. If a price jumped this week and you can't yet tell, say "watch next week".
7. **Cost list check (only if given).** Compare each material on the cost list with this week's cheapest price for the same item. List the ones that differ by 1% or more. Items with the same name apart from a size note in brackets, like "(4x8)", are the same item. Say which items on one list are missing from the other.
8. **Write the brief.** In this order: one-sentence headline; what to do first (at most three actions, each worded as a suggestion, such as "Ask Supplier B and C to quote plate before the next order"); then the five sections above as short tables or lists. Use the owner's words and the exact item names from the file. Short sentences. No jargon.
9. **Show your arithmetic** for any change you report: old price, new price, percent. A reader should be able to check each one against the file.
10. **End with:** "This is a draft and a recommendation. Nothing has been ordered or sent. [Owner] decides."

## Rules

- Never order, email, post or pay. Never contact a supplier. Offer a short draft message only if the owner asks, and mark it as a draft.
- Never change the cost list. Report differences and let the owner update it.
- Don't call a one-week jump a rise, and don't call a rise a spike. If in doubt, say you're not sure and why.
- Don't give advice beyond prices: no buy-now-or-wait forecasts, nothing about steel markets. You only know what is in the file.
- Don't repeat private details if any appear in the file. Leave them out.

## Check before you trust it

1. **Spot-check one price.** Pick one number in the brief and find it in the supplier's latest quote or in the CSV.
2. **Right week.** The brief names the latest week it used. It must be this Monday.
3. **Spike or rise.** For each spike, look at the next week's price. It must be back down. For each rise, it must still be up.
4. **Arithmetic.** Do three of the percent changes yourself from the old and new prices.
5. **Nothing was sent.** No order, email or change to the cost list happened. Update the cost list yourself.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
