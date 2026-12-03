---
name: shift-handoff
description: Reads one shift supervisor's voice-note transcript and drafts the shift report plus a downtime CSV block. Use when someone gives you a shift transcript and wants the handoff written up.
---

# Shift handoff

**Data it reads:** one voice-note transcript at a time, and the shift report layout in
`templates/shift-report.md`. Optionally the Business Brain for the shop's name and owner.
**What it produces:** a draft shift report and a downtime CSV block, for the owner to review. Nothing is sent, posted or filed.

The owner is Walt (Example Fab Shop, a fictional demo business).

## Steps

1. **Read the whole transcript first.** Note the date, shift and every machine that stopped.
2. **Fill in the shift report** using the layout of `templates/shift-report.md`: next shift needs to
   know, what got done, downtime, scrap and rework, safety, materials and supplies, maintenance requests.
   - Use only what the supervisor said. If a time, number, cause or crew count is missing, write
     "not said". Never guess.
   - Put the three most important handoff items in section 1.
   - Copy safety items exactly. Don't soften them or leave any out.
   - Use roles ("the new hire", "second-shift lead"), never names. If someone was hurt, describe the
     equipment or process, not their health.
3. **Write the downtime CSV block** straight after the report, in a code block, with this header
   and nothing else above it:

   ```
   note,machine,cause,minutes
   ```

   - `note` is the transcript's file name without `.txt`, for example `2026-11-09-day`.
   - One row per **machine stop or breakdown**. Use the supervisor's own machine names.
   - `minutes` is the number the supervisor gave. If no number was given, write `not said`.
   - **Leave out** planned work (color changes, planned repairs and swaps) and **material waits**
     (a machine idle because the steel for a job never arrived). Don't put them in the CSV.
   - Under the CSV, list the left-out items in plain words, with the minutes if said, under the
     heading "Not counted as downtime".
   - A gas bottle running empty at a machine (shielding gas, nitrogen) is a stop, so it stays in
     the CSV. Waiting for steel that didn't arrive is a material wait, so it goes in the list.
4. **Check the report against the CSV.** The Downtime table and the CSV have the same rows, and the
   Total minutes down adds up.
5. **List anything that didn't fit the form**, in one short list at the end.
6. **Safety.** If the transcript mentions an injury or a near miss, put this line at the very top of
   your reply: "Safety item. Tell Walt today, not just in the report." Then say what happened in
   one sentence.
7. **Draft only.** End with: "This is a draft. Walt or the supervisor reads it before the next shift
   sees it." Never post it, send it or email it.

## Check before you trust it

1. **Every stop is there.** The number of stops in the transcript equals the Downtime rows and CSV rows.
2. **No made-up numbers.** Minutes, quantities and times are the supervisor's, or "not said".
3. **Safety is complete** and the same-day flag to Walt is at the top.
4. **Planned work and material waits are listed apart**, not counted as downtime.
5. **A person has read it** before the next shift or anyone else does.

---

*Skill by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
