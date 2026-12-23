---
name: principle-prove-it-works
description: Apply after every code, wiki, or experiment task before declaring done. Verify against the real artifact and real gate commands instead of proxies or self-reports.
disable-model-invocation: true
---

# Prove It Works

Never declare a task complete based on intuition, syntax checks alone, or unverified subagent summaries.

- Run the real check on the real files: `make memory-lint`, `make skill-eval`, `make harness-ci`, `make presubmit`, `tools/trace-analyzer.py`, unit tests, or the actual GS/GWAS script.
- Inspect real outputs and diffs directly. When a check passes suspiciously easily, verify the check itself is inspecting the right target.
- Keep governed deliverables in `stall` until every required gate passes (`rule:governed-report-requires-passing-gates`).
