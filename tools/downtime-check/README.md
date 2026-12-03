# downtime-check

Two small scripts for the shift-handoff job. One **scores** how well an AI pulled downtime out of
voice-note transcripts. The other **adds up** downtime into a weekly summary. Walt, the owner of
the demo business (Example Fab Shop, fictional), is the one who reads and approves the results.
Nothing here sends, posts or changes anything. It only reads CSV files and prints or writes a summary.

License: [Apache 2.0](../../LICENSE).

## What is in this folder

| File | What it is |
| --- | --- |
| `score.py` | Compares an AI's downtime list to the answer key and prints how many events it got right |
| `weekly_summary.py` | Turns a downtime list into a plain-language summary and an optional one-page web report |
| `sample-summary.html` | The summary report made from the answer key. Open it in any browser |
| `test_downtime_check.py` | Self-checks for the two scripts (you don't need to run this) |
| `test-fixtures/imperfect-output.csv` | **Hand-made for testing. It is NOT AI output.** It has deliberate mistakes so the tests can check that `score.py` finds them |

## What data it reads

- `../../sample-data/fab-shop/shift-notes/downtime-answer-key.csv`: the answer key. Columns:
  `note, date, shift, machine, cause, minutes`. One row per downtime event, made up for the demo.
- The CSV block the AI gives you, with the columns `note, machine, cause, minutes`.

All the sample data is made up. **Don't paste in** worker names (use roles like "second-shift
lead"), customer names or contact details, card or bank numbers, or passwords. Output goes to the
screen, or to the one HTML file you name.

## How to measure an AI's accuracy, step by step

You need Python 3.9 or newer (`python3 --version` tells you). Nothing to install.

1. **Run the prompt on the 10 notes.** Use the steps in
   [`prompts/20-shift-handoffs.md`](../../prompts/20-shift-handoffs.md). For each of the 10
   transcripts in `sample-data/fab-shop/shift-notes/`, you get a shift report and a CSV block.
2. **Save the CSV blocks** into one file, for example `ai-output.csv`, with one header line
   (`note,machine,cause,minutes`) and every event underneath. The `note` column is the transcript's
   file name, like `2026-11-09-day`.
3. **Run the score.** From the repo folder:

   ```
   python3 tools/downtime-check/score.py sample-data/fab-shop/shift-notes/downtime-answer-key.csv ai-output.csv
   ```

   To try it without any AI output, score the hand-made test file:

   ```
   python3 tools/downtime-check/score.py sample-data/fab-shop/shift-notes/downtime-answer-key.csv tools/downtime-check/test-fixtures/imperfect-output.csv
   ```

4. **Read the misses and the extras yourself.** The percent is a guide. The lists tell you what
   went wrong.
5. **Make the weekly summary** from the answer key, or from the AI's CSV once you've checked it:

   ```
   python3 tools/downtime-check/weekly_summary.py sample-data/fab-shop/shift-notes/downtime-answer-key.csv --html summary.html
   ```

   Open `summary.html` in your browser.

## What a "match" means

An AI event matches an answer-key event when **all three** are true:

1. it is in the **same note**;
2. it is the **same kind of machine** (the script looks for words: "saw" means the saw, "brake"
   the press brake, "plasma" or "compressor" the plasma table, "mig", "weld", "bay", "cell" or
   "positioner" the welding area, and so on). "Big saw" and "Saw" count as the same;
3. the **minutes are within 5** of the key. Change that with `--tolerance 10`.

Each key event can be matched once. **Percent matched** is matched events divided by events in the
key. **Extra** events are ones the AI listed that the key doesn't have, for example planned work
(a color change, a planned repair) or the material shortage, which are not downtime. **Minutes off**
adds up how far apart the minutes were on matched events.

The score is a measuring aid. It is not a judge. A person reads every miss and every extra: the AI
may have been fair about a rambling note, and the key may be wrong. If an AI writes "not said" for
minutes, the event can't match, and shows up as a miss.

## Check before you trust it

1. **The key is right.** Read two or three transcripts and check the key's rows against what the
   supervisor actually said.
2. **The AI saw all 10 notes.** The per-note lines should list all 10, each with a key count.
3. **Misses and extras were read by a person.** Don't quote the percent until you have.
4. **Planned work and the material shortage are not counted as downtime.** Look for them in the
   extras list.
5. **The summary matches the shift reports.** Pick one machine and add up its minutes by hand.

---

*Tool by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)*
