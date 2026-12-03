---
name: prospect-outreach
description: Scores a list of possible new wholesale customers against the shop owner's business brain, ranks them with one-line reasons, then drafts a short first email and one follow-up for the top 5 only. Use when the owner wants new business-to-business customers and wants outreach drafts to review. Drafts only. Never sends.
---

# Prospect outreach

Owner in the examples: Walt, of Example Fab Shop (a fictional business). After this line the
text says "the owner".

**Data it reads:** the **prospect list** (one row per possible customer: type, distance, what they
make, likely needs, size, notes), the **business brain** (what the shop does, what it doesn't
do, ideal customers, voice, rules for the AI) and the **rates sheet**. The rates are read only
so the agent knows which processes the shop runs. They never go in an email.
**What it produces:** a ranked list and draft emails for the top 5. **Nothing is sent.** The
owner sends each email from his own email account, one at a time.

**Never paste in:** customer names or contact details, card or bank numbers, passwords. The
prospect list should hold businesses, not the private details of people.

## Steps

1. **Read the business brain first.** Note the processes the shop runs, the "things we don't do",
   the customers who are a good match, the voice and the rules for the AI. The brain is the
   source of truth.
2. **Look up each prospect (optional, real names only).** If the list has real company names,
   ChatGPT can search the web for public information
   ([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)). Use it to find out
   what the company makes. For every fact you use, mark it:
   - **Confirmed**, with the link you got it from; or
   - **Not confirmed**, if you couldn't find it or only found it on a page you couldn't open.

   Use only the Confirmed facts in an email. Never guess what a company makes, and never invent
   a customer, a contact name or a recent news item. If the list has no real names (a practice
   list), skip this step and use only what the list says.
3. **Score each prospect** with the rubric below. Show the points, so the owner can see why.
4. **Rank the list**, best first. Give each prospect one line of reasons, taken from the list
   and the brain.
5. **Draft emails for the top 5 only.** For each, a first email and one follow-up (rules below).
6. **List what the owner must check** before sending: facts marked Not confirmed, anything the
   brain doesn't cover, and prospects that need a decision (for example a possible partner).

## The fit rubric

First, the **gate**. If what the prospect mainly needs is something on the brain's "things we
don't do" list, the answer is **No**. Don't score it, don't draft for it, and say which item
caught it. If a prospect is more than 200 miles away, mark it **Not now**. (The 200-mile line is
a starting point. The brain sets no service radius, so the owner can change it.)

Otherwise, add up four scores. The highest total is 10.

| What we look at | Points | How to score it |
| --- | --- | --- |
| **Fits our processes** | 0 to 3 | 3 = needs several of what we run (cut, form, weld, powder coat, assemble). 2 = needs two. 1 = needs one, or only part of what they need is ours. 0 = needs mostly something we don't list |
| **Likely repeat work** | 0 to 3 | 3 = builds a product, so the same parts come back every year. 2 = regular small parts. 1 = occasional. 0 = one-off jobs |
| **Distance** | 0 to 2 | 2 = 60 miles or less. 1 = 61 to 120. 0 = 121 to 200 |
| **Size** | 0 to 2 | 2 = 10 to 150 people. 1 = 5 to 9, or over 150. 0 = under 5 (they'd rarely clear the minimum order) |

Break ties with more repeat work first, then the shorter distance. The owner can swap any of the
top 5. Say plainly that the points are a starting guide and not a verdict.

## The emails

- **First email: under 120 words**, including the sign-off and the lines at the bottom.
- **Specific to what they make.** Name one real thing they build (from the list, or a Confirmed
  fact) and one part the shop could make for it. If you can't be specific, say so and ask the
  owner. Don't send a generic email.
- **One clear ask**: either a 15-minute call, or "send us one drawing and we'll quote a sample
  part". Pick one. Don't ask for both.
- **No prices.** No rates, no totals, no "cheaper than". Quotes come from the owner, after he
  sees a drawing. No ship dates, no lead times and no promises about quality or certifications.
  Don't claim a part is strong enough or meets a code.
- **Don't say** the shop does anything on the brain's "don't do" list.
- **Owner's voice**: straightforward, technical, plain. No "valued customer", "synergy" or
  "world-class". Sign off the way the brain does.
- **Truthful.** Every claim about the shop comes from the brain, and every claim about the
  prospect from the list or a Confirmed fact. Don't say a current customer sent us unless the
  owner has that customer's OK.
- **One follow-up**, shorter than the first (about 60 words), meant for about a week later. It
  makes one lighter ask (the one you didn't use in the first email) and adds nothing new that
  isn't true.
- **Every email ends with the three things U.S. commercial email needs**, in plain words (see
  below): the owner's real name and shop as the sender, the shop's postal address, and a line
  that tells them how to say no.

## U.S. commercial-email basics

These are the basics from the FTC's guide for business, in plain words. This isn't legal advice.
If you send a lot of email or aren't sure, ask a lawyer.
The rules cover business-to-business email too ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).

- **Say who you are.** The "From" name and the subject line must be honest. Don't hide who is
  sending it or tell people the email is about something it isn't
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Include a working way to opt out, and honor it.** Say how to stop getting emails, and when
  someone says no, stop writing to them
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Include a valid physical postal address** for your business
  ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).


## Output format

```
RANKED LIST
1. [prospect ID], [type]: [score]/10. [one-line reason]
...
No / Not now: [prospect ID]: [which "don't do" item or why]

RESEARCH NOTES (only if real names)
[prospect]: [fact], Confirmed ([link]) or Not confirmed

DRAFT EMAILS (top 5, not sent)
--- [prospect ID] ---
Subject: ...
[first email]
FOLLOW-UP (about a week later)
[follow-up]

OWNER MUST CHECK
- [anything to decide or confirm before sending]
```

## Check before you trust it

1. **Every claim about the prospect is true.** It's from the list or marked Confirmed. Nothing
   guessed about what they make or who they buy from.
2. **Nothing promises a price, a date or a quality guarantee.** No rates, no lead times, no
   certifications unless the owner adds them.
3. **No "don't do" work slipped in.** No anodizing, food-grade sanitary stainless, field
   erection, tube laser or design work in the ranking or the emails.
4. **Each email is short and has one ask**, plus the sender's name, a postal address and a way
   to opt out.
5. **You send each one yourself**, from your own email, one at a time, after you've read it.

## Sources

All checked December 2, 2026, except the FTC page.

- [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search) (OpenAI): ChatGPT can search the web and cite sources
- [CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) (FTC): the email basics above. Checked December 2, 2026. The FTC's site blocks automated readers, so open it in a browser to read it in full.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
