# vendor-price-watch (skill)

*A demonstration on a fictional business (Example Fab Shop, owner Walt). The sample prices are made up.*

Every Monday, an agent reads your supplier price sheet and writes a plain-language brief for the
owner: who is cheapest, what moved, which rises are real, and which jumps were one-week spikes.
It **drafts only**. It never orders, emails a supplier or changes your cost list. The owner
decides.

This is the Agent Skills version: one folder, [`SKILL.md`](SKILL.md), that works in Codex and in other
agents that read skills. Only the install folder differs. If you'd rather run a program than talk to an
agent, use the [price watch tool](../../tools/vendor-price-watch/README.md). It follows the same
rules. If you'd rather not install anything, use the
[ChatGPT prompts](../../prompts/18-vendor-price-watch.md).

## Data it reads

- **The weekly price sheet** (CSV): `week_starting`, `supplier`, `item`, `unit`, `price`. Try it
  with [`sample-data/fab-shop/vendor-prices.csv`](../../sample-data/fab-shop/vendor-prices.csv).
- **Your cost list** (CSV, optional): `material`, `unit`, `current_cost`, `supplier`. Sample:
  [`sample-data/fab-shop/materials.csv`](../../sample-data/fab-shop/materials.csv).

**Don't put in the files:** customer names or contact details, card or bank numbers, passwords.
A price sheet doesn't need any.

## What you get

A short brief in plain words, in this order: a one-line headline, up to three suggested actions,
then five sections: cheapest this week, changed more than 5% since last week, price rises that
stuck, one-week spikes, and (if you gave it your cost list) your cost list is out of date. Each
change shows the old price, the new price and the percent, so you can check it.

## Install

Copy the `vendor-price-watch` folder into your agent's skills folder. Where that is depends on
the agent: check its own documentation. Then ask, for example: "Run the vendor price watch on
this week's price sheet" and attach the CSV.

## Check before you trust it

1. **Spot-check one price.** Pick one number in the brief and find it in the supplier's latest quote or in the CSV.
2. **Right week.** The brief names the latest week it used. It must be this Monday.
3. **Spike or rise.** Each spike must be back down the next week. Each rise must still be up.
4. **Arithmetic.** Do three of the percent changes yourself from the old and new prices.
5. **Nothing was sent.** No order, email or change to the cost list happened. You update the cost list.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
