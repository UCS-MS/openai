# 20 · Shift handoffs from voice notes

Turn a supervisor's end-of-shift voice note into a shift report and a downtime list, in ChatGPT.
The examples use Example Fab Shop (a fictional demo business). Its owner, Walt, reads every draft
before the next shift sees it. Nothing here sends or posts anything.

License: [CC BY 4.0](../LICENSE-docs).

## Set up once

1. Follow [Set up ChatGPT Business](../setups/chatgpt-business.md). Set ChatGPT to **Always ask**.
2. Put the shift report template ([`templates/shift-report.md`](../templates/shift-report.md)) in
   a **Project**, so every chat can use it.

## What to paste in

- **One transcript at a time.** Your phone's voice-to-text or voice memo transcript is fine.
  The practice ones are in `sample-data/fab-shop/shift-notes/`.

## What NOT to paste in

- **Worker names.** Use roles: "the new hire", "second-shift lead", "maintenance".
- Health details if someone was hurt. Describe what happened to the equipment or process.
- Customer names or contact details, card or bank numbers, passwords.

## The prompt

```
Fill in the shift report from my notes below, using the layout of the attached shift report
template.
- Use only what I said. If a time, number or cause is missing, write "not said". Never guess.
- Put every machine stop or breakdown in the Downtime table, one row each.
- Copy safety items exactly. Don't soften them or leave anything out. If there is an injury or a
  near miss, say at the very top: "Safety item. Tell Walt today, not just in the report."
- Put the three most important handoff items in section 1.
- At the end, list anything in my notes that didn't fit the form.

Then give me a CSV block, in a code block, with exactly this header:
note,machine,cause,minutes
- One row per machine stop or breakdown. Same rows as the Downtime table.
- note is this name: [paste the note name, e.g. 2026-11-09-day]
- minutes is the number I said. If I didn't give one, write "not said".
- Leave OUT planned work (color changes, planned repairs) and material waits (idle because the
  steel for a job never arrived). List those under the CSV as "Not counted as downtime".
- A gas bottle running empty at a machine is a stop, so keep it in the CSV.

My notes:
[paste transcript]
```

## Doing all 10 notes

1. Use a **new chat for each note**, so one note can't bleed into the next.
2. Each time, change the `note is this name` line and paste that transcript.
3. Copy each CSV block's rows (not the header) into one file called `ai-output.csv`. Put the header
   `note,machine,cause,minutes` on line one, once.
4. Don't fix the AI's mistakes in the file. You are measuring what it did.

## Score it

From the repo folder:

```
python3 tools/downtime-check/score.py sample-data/fab-shop/shift-notes/downtime-answer-key.csv ai-output.csv
```

It prints how many events matched, which were missed, and which were extra. Read the misses and
extras yourself before you trust the percent. Then make the weekly summary:

```
python3 tools/downtime-check/weekly_summary.py ai-output.csv --html summary.html
```

Steps and what a "match" means are in [`tools/downtime-check/README.md`](../tools/downtime-check/README.md).

## Check before you trust it

1. **Every stop is there.** Count the stops you mentioned. The Downtime table and the CSV have the same number.
2. **No made-up numbers.** Minutes are the ones you said, or "not said".
3. **Safety is complete,** and any injury or near miss is flagged to the owner the same day.
4. **Planned work and material waits are listed apart,** not counted as downtime.
5. **You've read it** before the next shift or anyone else does.

---

*Prompt pack by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
