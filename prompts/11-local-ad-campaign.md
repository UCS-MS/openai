# Your first local ad campaign, start to finish (video 11)

*A prompt pack for ChatGPT. It helps the owner pick what to advertise, fill in a one-page brief,
write ad copy that fits the character limits, and check every claim. Then, a week later, it reads
the results and suggests one change.*

**Owner:** Priya in the example below. Put your own first name in.
**Last checked:** December 2, 2026

**Everything here is a draft.** ChatGPT never starts an ad, spends money or posts anything. You
set up the campaign in the ad platform and press the button yourself, after you've read every
ad.

**You'll need:** the [ad campaign kit](../templates/ad-campaign-kit.md) (the brief, the copy
grid and the test plan) and your [Business Brain](../templates/business-brain.md).

## Set up (once)

1. Follow the [ChatGPT Business setup](../setups/chatgpt-business.md). Set ChatGPT to **Always
   ask** (step 5) so it checks with you before it acts.
2. Make a **Project** (step 6 of the setup), for example "Our business". Upload your Business
   Brain, and add the kit.
3. Upload two exports from your shop's system, or a spreadsheet you keep:
   - **products:** product, price, how many on hand, when to reorder;
   - **sales:** units sold per product per week.

   The [products](../sample-data/gift-boutique/products.csv) and
   [sales](../sample-data/gift-boutique/sales.csv) files of the made-up Example Gift Boutique
   show the layout.

## What to paste in, and what not to

**Paste:** your Business Brain, product names and prices, units sold, dates, your budget, and the
totals from the ad platform's results page.

**Don't paste:**
- customer names, emails, phone numbers or addresses (the sales file should have none);
- card or bank numbers, or the login for your ad account;
- passwords of any kind.

Wherever you'd write a customer's name, use "a customer".

---

## Prompt (a): Pick what to advertise

```
Use the attached products and sales files and my Business Brain.
Pick 3 to 5 products to advertise from now to [last ship date or
campaign end date].

Rules:
- Choose products that sold well in the whole period AND have enough
  on hand: more than their reorder point, and at least 3 weeks of
  stock at the pace of the last 3 weeks.
- Skip anything that's low on stock, even if it's a favorite.
- Use only the prices in the files and the Business Brain.
- Show a small table: product, price, units sold, on hand, weeks of
  stock left, and why you chose it.
- List the best sellers you skipped and why.
- You can't see my shelf. Tell me to check the shelf for each one.

Don't write any ads yet.
```

## Prompt (b): Fill in the brief

```
Fill in the brief in the attached ad campaign kit, section 1.
Here's what I've decided:
- Goal: [online orders / store visits / phone calls]
- Radius: [for example 5 miles around the shop]
- Items to advertise: [the ones we picked]
- Budget: [$ total and $ per day]
- Dates: [first day to last day]

Rules:
- Only offers that are in my Business Brain. No discounts, coupons
  or free extras unless they're written there.
- No town names. Use a radius.
- For "how we'll know it worked", suggest tracking that needs no
  special software.
- If something is missing, write "ask the owner". Don't guess.
```

## Prompt (c): Write the copy grid

```
Write the ad copy grid (kit section 2): 3 headlines and 2
descriptions, using the brief above.

Limits:
- Every headline is 27 characters or fewer.
- Every description is 90 characters or fewer.
- Spaces and punctuation count.

Rules:
- Each line must make sense alone. They get shuffled.
- Our voice, from the Business Brain: [three words]. No emoji.
- Prices, dates and offers exactly as in the Business Brain.
- No "only a few left", no countdowns, no promised delivery dates.
- Show every line with its character count in a table. I will
  recount myself.
- Then write version B, changing ONLY Headline 1.
```

AI is often wrong when it counts characters. Count each line yourself before you go on. Any word processor will show the count.

## Prompt (d): Check every claim

```
Check the ad copy above against my Business Brain, one line at a
time. Make a table: the claim, where it appears in the Business
Brain (quote it), and "matches" or "doesn't match".

Look for:
- a price, date, hour or shipping promise that differs;
- anything that sounds like a discount, or like a promised delivery
  date;
- words we never say;
- anything that says an item is in stock;
- a review or testimonial.

Fix any line that doesn't match, and show me the fixed line.
```

## Prompt (e): After a week, suggest one change

```
It's been a week. Here are the results for each version, copied
from the ad platform and my own tally:
- Version A: spent $[ ], clicks [ ], orders or visits [ ]
- Version B: spent $[ ], clicks [ ], orders or visits [ ]
- "Where did you hear about us" answers: [ ]
- My stop rule: [ ]

Tell me:
1. What do these numbers say, and what don't they say? Be honest
   if there's too little to tell.
2. Did we hit the stop rule?
3. The ONE thing to change next, and why.

Don't suggest more than one change. Don't suggest raising the
budget unless I asked. If you'd need a number I didn't give you,
ask for it. Don't invent one.
```

---

## Example written for this guide

*The brief and grid below were written for this guide for the made-up Example Gift Boutique.
They are not real AI output and not a client result.*

### Priya's brief (holiday campaign)

| Question | Answer |
| --- | --- |
| Goal | Online orders before the last ship date |
| Who it's for | Neighbors and downtown workers buying a gift |
| Area | 5 miles around the shop |
| What we're advertising | 8 oz soy candle, vanilla ($16); 4 oz travel tin, lavender ($9); coloring book and crayon set ($8) |
| The offer | Gift wrap $5 an item. Online orders placed by noon Monday, Dec 14 ship Tuesday, Dec 15. Free local pickup until 4 pm Thursday, Dec 24 |
| Budget | $10 a day, $110 in all |
| Dates | Thursday, Dec 3 to Sunday, Dec 13 |
| How we'll know | The question "Where did you hear about us?" at the counter and in the online order notes, plus the order list for those dates |

**Why those three items.** The picks come from a quick script run on the sample files, with the
rule "above the reorder point and at least 3 weeks of stock at the last 3 weeks' pace". In the
sample data they were the top three by units sold over the 9 weeks (vanilla 59, coloring set 53,
travel tin 49), with 26, 28 and 30 on hand as of Nov 30. Big sellers left out for low stock
include the pine and fir candle, the plush bear and the wooden advent calendar. Priya still checks the
shelf before the ads run.

**No discount.** The Business Brain says never to offer one, so the offer is gift wrap, pickup
and the ship date, and nothing else.

### Priya's copy grid, version A

| Slot | Words | Characters | Max |
| --- | --- | --- | --- |
| Headline 1 | We wrap it for $5 a gift | 24 | 27 |
| Headline 2 | Order online by Dec 14 noon | 27 | 27 |
| Headline 3 | Candles, cards, kids' gifts | 27 | 27 |
| Description 1 | 8 oz soy candle $16, travel tin $9, coloring set $8. Gift wrap is $5 an item. | 77 | 90 |
| Description 2 | Online by noon Mon, Dec 14 ships Tue, Dec 15. Free pickup until 4 pm Thu, Dec 24. | 81 | 90 |

Counts checked with a short script on December 2, 2026: 24, 27, 27, 77 and 81 characters, spaces
included. Headline 2 and Headline 3 sit right at the 27 limit. Version B changes only Headline 1:

| Slot | Words | Characters | Max |
| --- | --- | --- | --- |
| Headline 1 (B) | Cozy gifts under $20 | 20 | 27 |

("Under $20" is true for all three items advertised: $16, $9 and $8.)

**What the claim check found.** Every price and date matches the Business Brain's sections 4, 5
and 7. No line promises delivery, mentions a discount or says "in stock". Priya reads both ads and
sets up the campaign herself.

---

## Check before you trust it

1. **Every price, date and offer matches the Business Brain.** Check them yourself, even after
   prompt (d).
2. **You counted the characters yourself.** Headlines 27 or fewer, descriptions 90 or fewer.
3. **You checked the shelf** for each item you're advertising.
4. **Nothing is fake:** no made-up urgency, no hinted discount, no review you didn't get.
5. **You read every ad and you turned it on.** ChatGPT only drafted.

## More

- The brief, grid and test plan, with the platform limits and where they come from:
  [ad campaign kit](../templates/ad-campaign-kit.md).

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
