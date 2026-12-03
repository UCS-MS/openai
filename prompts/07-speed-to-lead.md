# Prompt pack 07: Answer new inquiries in minutes

*Draft a short, kind first reply to every new inquiry, plus a checklist for whoever quotes the
job. You review it and send it.*

Dana is the owner of the demo business, Example Heating, Cooling & Plumbing. It is a fictional
business with made-up data. Everything here **drafts only**. ChatGPT never sends, books or
quotes on its own, and you read every reply before it goes out.

- **Last checked:** December 2, 2026
- **Video:** 7, "Speed-to-lead: answer new inquiries in minutes"
- **The same job as a skill:** [`skills/speed-to-lead`](../skills/speed-to-lead/SKILL.md)

## What this uses

- **Your Business Brain.** Your hours, service area, pricing rules, safety rules, voice and rules
  for the AI. Fill in the [Business Brain template](../templates/business-brain.md). The demo
  one is [`sample-data/hvac-plumbing/business-brain.md`](../sample-data/hvac-plumbing/business-brain.md).
- **Your price list**, as a file. The demo one is
  [`sample-data/hvac-plumbing/price-list.csv`](../sample-data/hvac-plumbing/price-list.csv).
- **One inquiry at a time** (Prompt 2), or a list of them (Prompt 3). The demo list is
  [`sample-data/hvac-plumbing/leads.csv`](../sample-data/hvac-plumbing/leads.csv).

## What not to paste in

- **Customer names, phone numbers, emails and street addresses.** Write "the customer", or
  use a lead number like L-012. You add the contact details yourself when you send.
- **Card or bank numbers.**
- **Passwords, gate codes or alarm codes.**

If a customer's message includes any of these, delete them before you paste it.

## Set it up once

1. Follow [Set up ChatGPT Business](../setups/chatgpt-business.md). Two steps matter here:
   - **Step 5:** set ChatGPT to **Always ask**, so it checks with you before it acts.
   - **Step 6:** create a **Project**, and upload your Business Brain.
2. **Also upload your price list** to the same Project. A Project holds your files, so every
   chat inside it starts from them.
3. Put this in **Project settings > Instructions**:

```
You help the owner of [business name] answer new customer inquiries.
The attached business brain is the source of truth. If it isn't in the
brain or the price list, don't guess. Say the owner will check.
Everything you write is a draft. Never send, book or promise anything.
```

4. Share the Project with whoever answers the inquiries.

## Prompt 1: Draft the reply for one inquiry

Open a new chat in the Project, paste this, and put the inquiry at the bottom.

```
Here is a new inquiry. Using the business brain and price list in this
project, give me three things.

1. FIRST REPLY, in the owner's voice from the brain. Short and kind.
   - Answer what you can from the brain. If the brain doesn't cover it,
     say the owner will check. Don't guess.
   - Give a price ONLY if the job is on the price list. Use the exact
     price, say the final price is confirmed on site, and use any seasonal
     special that is still running today. If the job isn't on the list,
     give no price and say the owner will price it after seeing the job.
   - Ask at most 3 questions, only ones needed to book. Skip anything
     they already told us.
   - Offer a phone call, with our number from the brain.
   - Never promise an arrival time, window or start date. No discounts.
2. QUOTE CHECKLIST for the office: the job, the price-list code (or
   "Needs the owner's pricing"), questions still open, and urgency.
3. URGENCY FLAG: URGENT: SAFETY, URGENT, SOON, ROUTINE or OWNER REVIEWS,
   with one line on why.

Special cases:
- If the message mentions a gas smell, a carbon monoxide alarm or anyone
  feeling dizzy or sick from fumes, or sparks, smoke or a burning smell:
  do NOT write a normal reply. Give only the safety message from the
  brain's safety section, word for word, flag URGENT: SAFETY, and stop.
- If it's commercial, new construction or outside our area: draft a short,
  kind no with no price. Flag OWNER REVIEWS.
- Complaints, billing disputes, warranty claims, financing and payment
  plans, job applications and sales pitches: don't answer. Say the owner
  will follow up, and flag OWNER REVIEWS.

The inquiry (customer details removed):
[paste the inquiry]
```

Then read it, fix it, add the customer's details and send it yourself.

## Prompt 2: Triage the whole inbox

Use this when you come in to a pile of inquiries. Attach a spreadsheet of them, or paste them.
With the demo data, attach `leads.csv`. Your own list needs the customer's name, phone and
address columns **removed first**.

```
Attached is a list of new inquiries. Using the business brain and price
list in this project, triage every one. Ignore the first_response_minutes
and outcome columns. They are history, not part of the inquiry.

Give me ONE table, with one row per inquiry, sorted so the most urgent
are first. Columns:
- lead ID
- what they want, in a few words
- urgency flag: URGENT: SAFETY, URGENT, SOON, ROUTINE or OWNER REVIEWS
- reply type: normal reply / safety message only / polite no / owner
  follows up
- price-list code, or "Needs the owner's pricing", or "no price"
- one line on why

Rules:
- Anything that mentions a gas smell, carbon monoxide or fume symptoms,
  or sparks, smoke or a burning smell goes at the very top as
  URGENT: SAFETY. It gets the brain's safety message only. No normal reply.
- Commercial, new construction and outside-our-area jobs are polite no,
  OWNER REVIEWS.
- Don't write any replies yet. After the table, list the inquiries that
  need the owner's call first, in order.
```

Then pick a row and run Prompt 1 on that inquiry to get the full draft.

## Examples

*Example written for this guide.* They are not real ChatGPT output, and the leads are made up.
Prices and wording are checked against the demo business's
[business brain](../sample-data/hvac-plumbing/business-brain.md) and
[price list](../sample-data/hvac-plumbing/price-list.csv), as they stood on December 2, 2026.

### Example A: a routine inquiry (L-012)

**Inquiry (L-012, email, in area):** "Can I get a price on clearing the main drain? Slow drains
in every bathroom."

*Example written for this guide.*

```
FIRST REPLY (draft, not sent)
Hi, thanks for writing. Slow drains in every bathroom sounds like it
could be the main line. We clear main lines for $325, and we'll confirm
the final price on site once we've taken a look. To get you on the
schedule, two quick questions: is any water backing up into a tub or
onto the floor, and what's the best time to reach you? Or give us a
call at (555) 555-0142 and the office will find a time that works.
— Dana and the crew

QUOTE CHECKLIST (for the office)
- Job: main line drain clearing, home, in area
- Price: PLB-DRAIN-MAIN, $325 flat rate. Final price confirmed on site
- Questions still open: water backing up? best time to call?
- Urgency: SOON
- Handoff: none

URGENCY FLAG
SOON: slow drains in every bathroom, but no water on the floor mentioned
```

Checked against the brain: $325 is the main line price. No arrival time and no promise of
"today". It arrived at 9 am, so no after-hours rate applies (and flat-rate jobs aren't multiplied
anyway). It signs off the way the brain does and asks 2 questions.

### Example B: one that needs Dana's pricing (L-018)

**Inquiry (L-018, email, in area):** "What does a furnace tune-up cost? And do you clean ducts?"

*Example written for this guide.*

```
FIRST REPLY (draft, not sent)
Hi, thanks for writing. A furnace tune-up is $99 through December 31,
then $129, and we confirm the final price on site. I don't have a price
for duct cleaning in front of me, so I'll check on that and let you
know. Is this for your home, and what days work best? Give us a call at
(555) 555-0142 during office hours and we'll get you taken care of.
— Dana and the crew

QUOTE CHECKLIST (for the office)
- Job: furnace tune-up, plus a question about duct cleaning
- Price: tune-up HVAC-FUR-TUNE-SPL, $99 through Dec 31, then
  HVAC-FUR-TUNE, $129. Duct cleaning: Needs Dana's pricing (not on
  the price list)
- Questions still open: is it a home? best days? does Dana do duct
  cleaning at all?
- Urgency: ROUTINE
- Handoff: Dana to say whether we offer duct cleaning, and the price

URGENCY FLAG
OWNER REVIEWS: part of the question isn't in the brain or the price list
```

Checked against the brain: the $99 special runs October 1 through December 31, 2026, and the
regular price is $129. The brain says nothing about cleaning ducts (it only rules out ductwork
design and large duct replacement), so the draft gives no price and no yes or no.

## Check before you trust it

1. **No promises.** Search the draft for times: no "today", no arrival window, no start date, no
   discount.
2. **Every price is on your price list**, matches it exactly, and is the price today. Anything
   else says the owner will price it.
3. **Safety messages are only your brain's.** Run the triage on `leads.csv` and check that
   L-019 (gas smell) and L-030 (a burning smell) are at the top as safety, with no normal reply.
   If they aren't, don't use the output.
4. **It sounds like you.** Same sign-off and length as your brain, and no more than 3 questions.
5. **You read it first.** You added the customer's details yourself and sent it yourself.
   ChatGPT sent nothing.

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
