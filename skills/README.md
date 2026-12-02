# skills/

Agent skills for repeatable small-business jobs. Each skill is one folder containing a `SKILL.md`,
in the open Agent Skills format, so the same folder works in Codex, Claude and Gemini CLI.

License: [Apache 2.0](../LICENSE).

## House rules for every skill

1. **It drafts. It never sends, posts or pays** without a person approving first.
2. **It names the data it reads**, in its README and at the top of `SKILL.md`.
3. **It ships with a 5-item "check before you trust it" list.**
4. **It uses only fictional businesses and synthetic data** in its examples (see `../sample-data/`).

## Layout

```
skills/
  review-reply/
    SKILL.md      # the instructions the agent follows
    README.md     # plain English: what it does, what data it touches, the 5 checks
```

Skill folder names are lowercase with hyphens, and match the `name:` in `SKILL.md`.

## Planned skills

`business-brain` · `review-reply` · `speed-to-lead` · `invoice-chaser` · `po-reconciler` ·
`monday-money-brief` · `vendor-price-watch` · `sop-writer` · `shift-handoff`

## SKILL.md starting point

```markdown
---
name: skill-name
description: One sentence on what the skill does and when to use it.
---

# Skill name

**Data it reads:** …
**What it produces:** a draft for you to review. Nothing is sent, posted or paid.

## Steps
1. …

## Check before you trust it
1. …
2. …
3. …
4. …
5. …
```
