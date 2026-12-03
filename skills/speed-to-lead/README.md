# Speed to lead

A new inquiry comes in. This skill drafts a short first reply in your voice, a checklist for
whoever will quote the job, and a flag for how urgent it is. You read it, fix it and send it.
Dana, the owner of the demo business Example Heating, Cooling & Plumbing, is the one approving
in the examples. Nothing here is a real business.

**It drafts only. It never sends, posts, books or pays.** You send every reply yourself, or
have your office do it.

- **Last checked:** December 2, 2026
- **Works with:** ChatGPT (see [the prompt pack](../../prompts/07-speed-to-lead.md)) and Codex.
  It is a plain `SKILL.md` folder in the open Agent Skills format.

## Why speed

In the fictional sample leads for the demo business, the leads answered within an hour got
booked and the slow ones didn't. Counting the numbers (see the next section):

- 30 made-up leads. Remove 3 that were never a fit (a restaurant, a job 50 miles out and a
  new-build job), which leaves 27.
- **14** of the 27 were answered within 60 minutes. **11 of those 14 booked.** The other 3 were
  two quotes still waiting and one lost job.
- **13** were answered after more than 60 minutes, or never. **0 of those 13 booked.**

This is **made-up sample data**, built to show the pattern. It is not a result from any real
business, and the real gap in your business will be different. Fast replies also tend to be
daytime ones, so speed isn't the only thing going on. Check your own numbers: write down when
each inquiry came in and when you first answered it.

### How we counted

From [`sample-data/hvac-plumbing/leads.csv`](../../sample-data/hvac-plumbing/leads.csv):
"answered within 60 minutes" means `first_response_minutes` is 60 or less. An empty value
means no reply. "Booked" means the `outcome` column says `booked`. The 3 "not a fit" leads are
L-010, L-020 and L-028.

## What data it reads

- **One inquiry at a time**: the text of an email, web form or phone message.
- **The business brain**: your hours, service area, pricing rules, safety rules, voice and
  rules for the AI. The demo one is
  [`sample-data/hvac-plumbing/business-brain.md`](../../sample-data/hvac-plumbing/business-brain.md).
  Make yours from the [Business Brain template](../../templates/business-brain.md).
- **The price list**:
  [`sample-data/hvac-plumbing/price-list.csv`](../../sample-data/hvac-plumbing/price-list.csv).

## What not to paste in

- Customer names, phone numbers, emails and street addresses. Use "the customer" or a lead
  number.
- Card or bank numbers.
- Passwords or door codes.

## What you get back

1. **A first reply.** Short and kind, in your voice. It answers what your brain answers, gives
   a price only if the job is on your price list (and says the final price is confirmed on
   site), asks no more than 3 questions needed to book, offers a call, and never promises a
   time.
2. **A quote checklist** for the office: the job, the price-list code or "Needs Dana's
   pricing", what's still open, and how urgent.
3. **An urgency flag.**

Two cases skip the normal reply:

- **Safety.** A gas smell, a carbon monoxide alarm or fume symptoms, or sparks, smoke or a
  burning smell. The skill gives only the safety message from your brain and flags the owner.
  For the demo business, a gas smell gets the brain's message, which tells everyone to leave the
  house and call the gas company's emergency number or 911 from outside, then call the
  emergency line. It adds nothing else. The same goes for carbon monoxide (get outside, call
  911) and sparks, smoke or burning (get out, call 911).
- **Not a fit.** Commercial, new construction or outside your area gets a polite no, flagged for
  the owner to review.

## How to use it

1. Put the business brain and price list in a ChatGPT Project (see the
   [setup guide](../../setups/chatgpt-business.md), Step 6). Set ChatGPT to **Always ask**
   (Step 5).
2. Paste in one inquiry, with the customer's details taken out.
3. Read the three parts. Fix anything off.
4. Add the customer's name and contact details, and send it yourself.

The copy-paste version, with a "triage the whole inbox" prompt, is in
[`prompts/07-speed-to-lead.md`](../../prompts/07-speed-to-lead.md). The instructions the agent
follows are in [`SKILL.md`](SKILL.md).

## Check before you trust it

1. **No promises.** No arrival time, window or start date, and no discount.
2. **Every price is on your price list** and is the price today (watch for a seasonal special
   that has ended). Anything not on the list says the owner will price it.
3. **Safety cases got only your safety message**, with nothing added. Test it with a made-up
   gas-smell message before you rely on it.
4. **It sounds like you**, signs off your way and asks 3 questions or fewer.
5. **You've read it** and added the customer's details yourself before sending.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
