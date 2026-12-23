---
name: principle-human-owns-judgment
description: Apply during literature scans, wiki ingests, semantic wiki lint, innovation synthesis, and session harvest. Separate objective LLM extraction from subjective team decisions.
disable-model-invocation: true
---

# Human Owns Judgment

Research prioritization, paper acceptance, and subjective commentary belong to the human researchers.

- Leave every `Team Commentary` section in `wiki/papers/` and `wiki/syntheses/` blank for human editing.
- Never auto-ingest papers directly from `paper-scan` outputs; always present candidates for human triage first.
- During `paper-ingest`, discuss takeaways and key claims with the user before writing wiki pages.
- During semantic `wiki-lint`, produce a prioritized issue list without auto-fixing pages.
- During `session-harvest`, show each D1-D4 diff and wait for explicit confirmation before writing.
