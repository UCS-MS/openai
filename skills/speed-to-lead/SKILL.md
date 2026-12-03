---
name: speed-to-lead
description: Reads one new customer inquiry plus the owner's business brain and price list, and drafts a short first reply, a quote checklist for the office and an urgency flag. Use when a new lead arrives and the owner wants a fast, in-voice answer to review. Drafts only. Never sends.
---

# Speed to lead

Owner in the examples: Dana, of Example Heating, Cooling & Plumbing (a fictional business).
After this line the text says "the owner".

**Data it reads:** one new inquiry (an email, form message or phone-message note), the
**business brain** (hours, service area, policies, safety rules, voice, rules for the AI) and
the **price list**. Nothing else.
**What it produces:** three things for the owner to review: a first reply, a quote checklist
and an urgency flag. **Nothing is sent, posted, booked or paid.** The owner reads it and sends
it, or has the office send it.

**Never paste in:** customer names, phone numbers or street addresses, card or bank numbers,
passwords. Use "the customer" or a lead number such as L-012. The office adds the contact
details when it sends.

## Steps

1. **Read the business brain first.** Find the service area, hours, "things we don't do",
   the safety section, the voice section and the rules for the AI. The brain is the source of
   truth. If the inquiry and the brain disagree, the brain wins.
2. **Read the inquiry.** Work out what the customer wants, how urgent it sounds, and whether it
   is a home job in the service area.
3. **Check for safety first.** If the inquiry mentions any of these:
   - a gas smell or a hissing sound;
   - a carbon monoxide alarm, or anyone dizzy, sick or with a headache that could be from fumes;
   - sparks, smoke or a burning smell;

   then **stop**. Don't write a normal reply, a price or a quote checklist. Output only:
   - the safety message, taken word for word from the brain's safety section (the brain says
     who to call and from where);
   - the flag `URGENT: SAFETY, tell the owner now`;
   - one line saying which words in the inquiry triggered it.

   If the brain has no safety message for that case, don't write one. Output the flag and say
   "The brain has no safety message for this. The owner needs to answer it by phone now."
   Never tell anyone it is safe to keep using an appliance.
4. **Check for a "polite no".** If the job is commercial, new construction or outside the
   service area (or anything else the brain lists under "things we don't do"), draft a short,
   kind no that follows the brain's wording, with no price and no questions. Flag it
   `OWNER REVIEWS`. Don't recommend a named business.
5. **Hand off the topics the brain says go to the owner**: complaints, billing disputes,
   warranty claims, financing and payment plans, job applications, sales pitches, anything
   involving insurance, injury or damage. For these, don't answer. Write one sentence saying the
   owner will follow up, and flag it `OWNER REVIEWS`. Never describe financing, interest or
   monthly payments.
6. **Otherwise, draft the first reply** in the owner's voice, using the brain's voice section
   and examples:
   - **Short and kind.** Two or three sentences, plus a short quote paragraph if there's a
     price. Answer first, next step second. Sign off the way the brain says.
   - **Answer only what the brain answers.** If the brain doesn't cover something, say the
     owner will check. Don't guess.
   - **Give a price only if the job is on the price list**, using the exact price and any
     seasonal special that is still running today. Say the final price is confirmed on site.
     If the job isn't on the list, give no price and write "the owner will price it after
     seeing the job". Never add up a total for something the list doesn't cover. Replacements
     of big equipment follow the brain: no price by email or phone.
   - **Ask at most 3 questions**, and only ones needed to book. Check the brain's quote
     checklist rule (for example: what's wrong or wanted, the area, who supplies the part, and
     whether it's after hours). Skip anything the customer already told you.
   - **Offer a call.** Give the business phone number from the brain.
   - **Never promise a time.** No arrival time, window, start date or "today". The office
     confirms a window by phone. No discounts, free visits or guarantees beyond what the brain
     says.
   - **Emergencies that aren't safety cases** (no heat, a burst pipe): point to the emergency
     line the brain describes, in the first sentence.
7. **Fill in the quote checklist** for the office (format below).
8. **Set the urgency flag.**

## Output format

```
FIRST REPLY (draft, not sent)
[the message]

QUOTE CHECKLIST (for the office)
- Job: [what the customer wants, in a few words]
- Price: [price-list code and price] or "Needs [owner]'s pricing"
- Questions still open: [what we asked, or what the owner must find out]
- Urgency: [flag]
- Handoff: [none, or what goes to the owner and why]

URGENCY FLAG
[URGENT: SAFETY | URGENT | SOON | ROUTINE | OWNER REVIEWS], one line on why
```

Flag meanings:

- **URGENT: SAFETY**: a safety case from step 3. The owner is told now.
- **URGENT**: no heat, no hot water, active leaking or backing up. Needs a call fast.
- **SOON**: wants service this week or in the next few days.
- **ROUTINE**: a tune-up, a price check or a flexible job.
- **OWNER REVIEWS**: a polite no, a handoff topic, or anything the brain doesn't cover.

## Check before you trust it

1. **No promises.** The reply names no arrival time, window or start date, and offers no
   discount.
2. **Every price is on the price list**, is the right price today, and is followed by "final
   price confirmed on site". No price for a job that isn't on the list.
3. **Safety cases got only the brain's safety message.** No advice added, no "it's probably
   fine".
4. **It sounds like the owner** and matches the brain's voice, sign-off and length. It asks
   no more than 3 questions.
5. **You've read it** and added the customer's name and contact details yourself before
   anything goes out.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
