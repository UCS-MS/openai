# workflows/

The same job set up on each platform, so a team can compare and pick one. Each job gets a
folder, with one file per platform:

```
workflows/
  speed-to-lead/
    README.md                  # the job, the data, the approvals, the 5 checks
    chatgpt-scheduled-task.md
    claude-workflow.md
    workspace-studio-flow.md
    copilot-agent.md
```

License: [Apache 2.0](../LICENSE).

Every workflow follows the same house rules as `../skills/`: it drafts and never sends, posts or
pays without a person's OK, it names the data it reads, and it has a 5-item "check before you
trust it" list.
