# Prospect outreach

You have a list of businesses that might buy from you. This skill scores each one against what
your shop actually does, ranks them with a one-line reason each, and drafts a short first email
and one follow-up for your top 5. You read each one and send it yourself.

Walt, the owner of the demo business Example Fab Shop, is the one approving in the examples.
Nothing here is a real business.

**It drafts only. It never sends.** You send each email from your own email account, one at a
time. Please don't paste the drafts into a bulk-mail tool.

- **Last checked:** December 2, 2026 (except the FTC page, see [Sources](#sources))
- **Works with:** ChatGPT (see [the prompt pack](../../prompts/10-prospect-outreach.md)) and Codex.
  It is a plain `SKILL.md` folder in the open Agent Skills format.

## What data it reads

- **Your prospect list**: one row per business, with type, distance, what they make, what
  they'd likely need, size and a note. The demo one is
  [`sample-data/fab-shop/prospects.csv`](../../sample-data/fab-shop/prospects.csv) (25 made-up
  businesses, listed as "Prospect 01" to "Prospect 25").
- **Your Business Brain**: what you do, what you don't, your best customers, your voice and
  your rules for the AI. The demo one is
  [`sample-data/fab-shop/business-brain.md`](../../sample-data/fab-shop/business-brain.md).
- **Your rates**: [`sample-data/fab-shop/rates.csv`](../../sample-data/fab-shop/rates.csv). It is
  read so the skill knows what you run. **No price ever goes in an email.**

## What not to paste in

- Names, emails or phone numbers of the people at your customers or prospects.
- Card or bank numbers.
- Passwords.
- Your private price quotes for other customers.

## How the scoring works

First a gate. If a prospect mainly needs something you don't do (the demo shop doesn't anodize
aluminum, weld food-grade sanitary stainless, erect steel in the field, use a tube laser or
design parts), the answer is **No**. Anything over 200 miles is **Not now**.

The rest get up to 10 points:

- **Fits our processes**, 0 to 3.
- **Likely repeat work**, 0 to 3.
- **Distance**, 0 to 2.
- **Size**, 0 to 2.

The full rubric, with the cut-offs, is in [`SKILL.md`](SKILL.md). The brain sets no service
radius, so the distance and size cut-offs are starting points. Change them to match your shop.

## The research step (real names only)

If your list has real company names, ChatGPT can search the web for public information
([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)). The skill marks every
fact **Confirmed** (with a link) or **Not confirmed**, and only uses Confirmed facts in an email.
Search results can be wrong, so open the link before you trust it. The demo list has no real
names, so it skips this step.

## The email rules

- Under 120 words. Specific to what they make. One clear ask, such as a 15-minute call or a
  sample part quote.
- No prices, no dates, no promises.
- One short follow-up, about a week later.
- Every email carries your name and shop, your postal address and a way to say no. See the next
  section.

## U.S. commercial-email basics

In plain words, and not legal advice. The rules cover business-to-business email too ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
The FTC's guide for business covers these three points:

- **Be honest about who you are.** The "From" name and subject line must not mislead
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Give a working way to opt out, and honor it.** When someone says no, stop
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Include your valid physical postal address**
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).

Keep a short "do not contact" list, and check it before every send.


## How to use it

1. Put your business brain in a ChatGPT Project and set ChatGPT to **Always ask** (see the
   [setup guide](../../setups/chatgpt-business.md), Steps 5 and 6).
2. Attach your prospect list. Run the prompts in
   [`prompts/10-prospect-outreach.md`](../../prompts/10-prospect-outreach.md).
3. Read the ranking. Swap anyone you disagree with.
4. Read each email, fix it, and send it yourself.

## Check before you trust it

1. **Every claim about the prospect is true.** It comes from your list or is marked Confirmed.
   Nothing is guessed about what they make.
2. **Nothing promises a price, a date or a quality guarantee.**
3. **Nothing on your "we don't do" list** is in the ranking as a fit or in an email.
4. **Each email is short, has one ask**, and carries your name, postal address and a way to opt
   out.
5. **You send each one yourself,** one at a time, from your own email.

## Sources

All checked December 2, 2026, except the FTC page.

- [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search) (OpenAI)
- [CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) (FTC). Checked December 2, 2026. The FTC's site blocks automated readers, so open it in a browser to read it in full.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
