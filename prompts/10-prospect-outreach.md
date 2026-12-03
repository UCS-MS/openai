# Prompt pack 10: Find new wholesale customers and write outreach that gets replies

*Score a list of possible customers, rank them, and draft a short first email and a follow-up for
the best five. You read each one and send it yourself.*

Walt is the owner of the demo business, Example Fab Shop. It is fictional, and the prospect list
is made up. Everything here **drafts only**. ChatGPT never sends an email, and you send each one
from your own email account, one at a time.

- **Last checked:** December 2, 2026 (except the FTC page, see [Sources](#sources))
- **Video:** 10, "Find new wholesale customers and write outreach that gets replies"
- **The same job as a skill:** [`skills/prospect-outreach`](../skills/prospect-outreach/SKILL.md)

## What this uses

- **Your prospect list** as a file: type, distance, what they make, likely needs, size, notes.
  The demo one is [`sample-data/fab-shop/prospects.csv`](../sample-data/fab-shop/prospects.csv).
- **Your Business Brain**: what you do, what you don't, your best customers, your voice and your
  rules. Fill in the [Business Brain template](../templates/business-brain.md). The demo one is
  [`sample-data/fab-shop/business-brain.md`](../sample-data/fab-shop/business-brain.md).
- **Your rates** ([`rates.csv`](../sample-data/fab-shop/rates.csv)) are optional. They tell
  ChatGPT which processes you run. No price goes in an email.

## What not to paste in

- **Names, personal emails or phone numbers** of people at your customers or prospects. Keep the
  list to businesses.
- **Quotes or prices you gave other customers.**
- **Card or bank numbers, and passwords.**
- Don't give ChatGPT permission to send anything. Keep **Always ask** on.

## Set it up once

1. Follow [Set up ChatGPT Business](../setups/chatgpt-business.md). Two steps matter here:
   - **Step 5:** set ChatGPT to **Always ask**.
   - **Step 6:** create a **Project** and upload your Business Brain.
2. Upload your prospect list to the same Project, or attach it to the chat.
3. If your list has **real company names**, ChatGPT can search the web for public information
   about each one ([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)). If you
   use the demo list, there's nothing to look up.

## Prompt 1: Score and rank

```
Attached is my prospect list. Using my business brain, score every
prospect and give me a ranked list.

First, the gate:
- If what a prospect mainly needs is on my "things we don't do" list,
  mark it NO and say which item. Don't score it.
- If a prospect is over 200 miles away, mark it NOT NOW.

Then score the rest, up to 10 points:
- Fits our processes (0 to 3): 3 = needs several of what we run,
  2 = two, 1 = one or only part, 0 = mostly something we don't list.
- Likely repeat work (0 to 3): 3 = builds a product, so the same parts
  come back. 2 = regular small parts. 1 = occasional. 0 = one-off.
- Distance (0 to 2): 2 = 60 miles or less, 1 = 61 to 120, 0 = 121 to 200.
- Size (0 to 2): 2 = 10 to 150 people, 1 = 5 to 9 or over 150,
  0 = under 5.

Give me a table: rank, prospect ID, type, the four scores, total, and
ONE line of reasons taken from the list and the brain. Break ties with
more repeat work, then shorter distance. List the NO and NOT NOW ones
at the bottom. Use only what's in my files. Don't guess.
```

Read the ranking. If you'd put someone else in the top 5, swap them. The points are a guide, not
a verdict.

## Prompt 2 (real company names only): Look up what they make

Skip this with the demo list.

```
For my top 5 prospects, search the web for what each company makes.
For every fact, mark it CONFIRMED with the link, or NOT CONFIRMED if you
couldn't find it or couldn't open the page. Don't guess and don't invent
anything. I'll check the links myself.
```

Open each link before you rely on a fact. Search results can be incomplete or wrong
([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)).

## Prompt 3: Draft the emails

```
Draft emails for my top 5 prospects only. For each one, write:
1. A FIRST EMAIL, under 120 words in total, in my voice from the brain.
   - Name one real thing they make (from the list, or a CONFIRMED fact)
     and one part we could make for it.
   - ONE clear ask: either a 15-minute call, or "send me one drawing
     and I'll quote a sample part". Pick one.
   - No prices, rates, totals, lead times or dates. No claims about
     quality or certifications. Never say a part is strong enough or
     meets a code.
   - Nothing from my "things we don't do" list.
   - Don't say a current customer sent us.
2. ONE FOLLOW-UP of about 60 words, for about a week later, with the
   other ask.
3. End every email with my name and shop, my postal address from the
   brain, and one line saying how to opt out of more emails.

Then list what I must check before sending: anything not confirmed,
and anything the brain doesn't cover. Leave the greeting as
[first name]. I'll fill it in.
```

## Example

*Example written for this guide.* It isn't real ChatGPT output. Prospect 03 is a made-up
conveyor builder: 25 miles away, about 45 people, building light-duty conveyor frames, and likely
to need side rails, supports, guards and powder coat
([`prospects.csv`](../sample-data/fab-shop/prospects.csv)). The shop's facts come from the
[business brain](../sample-data/fab-shop/business-brain.md).

*Example written for this guide.*

```
Subject: Side rails and guards for your conveyor frames

Hi [first name],

I'm Walt, owner of Example Fab Shop. We're a 30-person steel fab shop
about 25 miles from you. We cut, form, weld and powder coat parts for
conveyor builders, like side rails, supports and guards.

Would a 15-minute call be worth your time? If you have a part you buy
out today, I'd like to hear what it is and how we could fit.

— Walt, Example Fab Shop
1200 Industrial Way, light-industrial park north of town · (555) 555-0188 · sales@example.com
If you'd rather not hear from me, reply "no thanks" and I won't write again.

FOLLOW-UP (about a week later)
Hi [first name],

Following up on my note last week. If a call is a hassle, there's an
easier way: send me one drawing for a part you'd like priced, and I'll
quote it as a sample. No obligation.

— Walt, Example Fab Shop
1200 Industrial Way, light-industrial park north of town · (555) 555-0188 · sales@example.com
Not for you? Reply "no thanks" and I won't write again.

OWNER MUST CHECK
- The list says a current customer mentioned this prospect. The draft
  doesn't name them. Don't, unless that customer says it's OK.
- The list doesn't say the prospect's current supplier or what they buy
  out. The email only asks.
```

Checked against the brain: the shop is 30 people, on Industrial Way, and does cutting, forming,
welding and powder coat. Quotes come from Walt, so the email promises no price and no date.
The first email is 100 words with the sign-off and lines at the bottom.

## Before you send: the email basics

In plain words, and not legal advice. The rules cover business-to-business email too
([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)). For U.S. business email, the FTC's guide says to:

- be honest about who is sending it, in the "From" name and the subject line
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business));
- give a working way to opt out, and stop writing to anyone who says no
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business));
- include your valid physical postal address
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).

Keep a short "do not contact" list in a spreadsheet and check it before you send.


## Check before you trust it

1. **Every claim about the prospect is true.** It's in your list or marked CONFIRMED with a link
   you opened. Nothing is guessed about what they make or who they buy from.
2. **Nothing promises a price or a date.** No rates, totals, lead times or ship dates, and no
   quality or certification claims you haven't made yourself.
3. **Nothing from your "we don't do" list** is in the ranking as a fit or in an email. Check the
   NO list against your brain.
4. **Each email is short and has one ask**, plus your name, postal address and a way to opt out.
5. **You send each one yourself,** from your own email, one at a time, after you've read it.

## Sources

All checked December 2, 2026, except the FTC page.

- [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search) (OpenAI)
- [CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) (FTC). Checked December 2, 2026. The FTC's site blocks automated readers, so open it in a browser to read it in full.

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
