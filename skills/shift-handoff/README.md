# shift-handoff

Turns a supervisor's rambling end-of-shift voice note (as text) into two things: a one-page shift
report and a short list of downtime events. The demo business is Example Fab Shop (fictional);
its owner, Walt, approves everything.

License: [Apache 2.0](../../LICENSE).

## What it does

1. Reads **one transcript** and the layout in [`templates/shift-report.md`](../../templates/shift-report.md).
2. Drafts the shift report in that layout.
3. Drafts a **CSV block** (`note,machine,cause,minutes`) of downtime only. Planned work and
   material waits are left out and listed separately.
4. Writes **"not said"** wherever the supervisor didn't say, instead of guessing.
5. Flags any injury or near miss to Walt the same day, at the top of the reply.

**It drafts only.** It never posts, sends or files anything. A person reads it first.

## Data it reads

- One transcript, such as `sample-data/fab-shop/shift-notes/2026-11-09-day.txt`.
- The shift report template.

**Don't paste in** worker names (use roles), customer names or contact details, card or bank
numbers, or passwords. If someone was hurt, describe what happened to the equipment or process,
not their health.

## How to use it

1. Put the `shift-handoff` folder in your agent's skills folder (the folder name differs by tool).
2. Give it one transcript and say "write the handoff".
3. Read the report. Fix it. Then post it where the next shift will see it.

For ten notes in a row, and for scoring the results, see
[`tools/downtime-check/`](../../tools/downtime-check/README.md). Without an agent, use
[`prompts/20-shift-handoffs.md`](../../prompts/20-shift-handoffs.md) in ChatGPT.

## Check before you trust it

1. **Every stop is there.** Count the stops in the transcript. The Downtime table and CSV have the same number.
2. **No made-up numbers.** Minutes and quantities are the supervisor's, or "not said".
3. **Safety is complete,** and an injury or near miss is flagged to Walt today.
4. **Planned work and material waits are not counted as downtime.**
5. **A person has read it** before the next shift does.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
