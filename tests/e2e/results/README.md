# E2E result records

This directory contains only completed or honestly blocked real-client records. Do not pre-create sixteen files that look like executed results.

Copy [`../result-template.md`](../result-template.md) after a run starts and name it:

```text
<project-id>__<client-id>__<YYYYMMDD>.md
```

Allowed client IDs are `claude-code`, `codex`, `gemini-cli`, and `opencode`. Example:

```text
GH-MATURE__codex__20260809.md
```

A record whose model session never started stays represented as `NOT RUN` in [`../matrix.md`](../matrix.md); it does not need a placeholder file. A `BLOCKED` record must state the command, last observable client event, external blocker, and whether any model tokens or side effects occurred.

Keep raw JSONL, debug logs, and terminal recordings outside Git if they contain session, machine, account, or provider metadata. Put only their protected location, digest, and necessary redaction notes in the Markdown record.
