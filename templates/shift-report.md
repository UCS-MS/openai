# Shift report

*A one-page handoff from one shift to the next. The supervisor talks through the shift for two
minutes, and AI fills in this form.*

**Business:** [Business name]
**Date:** [date] · **Shift:** [day / second / night] · **Hours:** [start–end]
**Filled in by:** [role, e.g. "day-shift lead"] · **Crew on shift:** [number]

---

## 1. Next shift needs to know

The three most important things, in plain words.

1. [e.g. "Brake is back up but the back gauge drifts. Check the first part."]
2. [ ]
3. [ ]

## 2. What got done

| Job / order | Where (machine or area) | Planned | Done | Notes |
| --- | --- | --- | --- | --- |
| [job] | [e.g. plasma, saw, weld cell 2] | [qty] | [qty] | [e.g. "waiting on paint"] |
| [job] | [ ] | [ ] | [ ] | [ ] |

## 3. Downtime

Any time a machine or area was stopped.

| Machine / area | About when | Minutes down | Why | Fixed? | Follow-up |
| --- | --- | --- | --- | --- | --- |
| [machine] | [time] | [minutes] | [cause] | [yes / no / partly] | [who or what's next] |
| [machine] | [ ] | [ ] | [ ] | [ ] | [ ] |

**Total minutes down:** [total]

## 4. Scrap and rework

| Job / part | Quantity | Why |
| --- | --- | --- |
| [part] | [qty] | [e.g. "wrong hole spacing, program fixed"] |

## 5. Safety

- **Injuries:** [none, or what happened]
- **Near misses:** [none, or what happened]

**Any injury or near miss goes to [Owner's name] the same day**, not just in this report.

## 6. Materials and supplies

- **Running low:** [e.g. "11 ga sheet, about 2 days left"]
- **Ran out / waiting on:** [ ]

## 7. Maintenance requests

- [machine: what needs looking at]

---

## Fill it in from a voice note

1. **At the end of the shift, record a 2-minute voice note.** Walk through the list in order:
   - what got done;
   - anything that stopped, when, for how long, and why;
   - scrap;
   - safety;
   - materials running low;
   - what the next shift needs to know.

   Rough times are fine ("around ten").
2. **Turn it into text** with your phone's voice-to-text or voice memo transcript.
3. **In ChatGPT, attach this template, then paste in your transcript** with this prompt:

```
Fill in the attached shift report from my notes below.
- Use only what I said. If a time, number or cause is missing, write
  "not said". Never guess.
- Put every stop or breakdown in the Downtime table, one row each.
- Copy safety items exactly. Don't soften or leave anything out.
- Put the three most important handoff items in section 1.
- At the end, list anything in my notes that didn't fit the form.

My notes:
[paste transcript]
```

4. **Read it, fix it, then post it** where the next shift will see it.

When you paste notes into AI, use roles ("the new hire", "second-shift lead"), not names. If
someone was hurt, describe what happened to the equipment or process, not their health details.

## Check before you trust it

1. **Every stop is there.** Count the stops you mentioned. The Downtime table has the same number.
2. **No made-up numbers.** Minutes, quantities and times are the ones you said, or "not said".
3. **Safety is complete** and says what you said.
4. **The handoff is right.** Section 1 holds what the next shift actually needs first.
5. **You've read it** before anyone else does.

---

*Template by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
