# tools/

Small tools that each do one job. Examples are a quote calculator, a vendor price
watcher and an inventory dashboard. Each tool gets its own folder.

License: [Apache 2.0](../LICENSE).

Every tool's README is written for a non-programmer and covers:

1. what it does, in one or two sentences;
2. what data it reads and where any output goes;
3. how to run it, step by step;
4. the 5-item "check before you trust it" list.

Tools run on the sample data in `../sample-data/` out of the box.

Each tool also has a `CODEX-PROMPT.md`: a prompt you can give Codex to build your own version for
your own spreadsheet columns.
