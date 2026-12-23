---
name: principle-sequence-verifiable-units
description: Apply to multi-step research workflows, paper ingests, model migrations, and code changes. Sequence work into small verifiable units where each unit passes its gate before the next begins.
disable-model-invocation: true
---

# Sequence Verifiable Units

Deliver work in small, ordered checkpoints where each step proves itself before advancing.

- Bracket every unit: baseline state → one focused change → run check → proceed or revert.
- Log key methodological decisions (`decision`, `evidence.used`) to `.events.ndjson` and skill invocations/skips to `.run.yml` when working inside `breeding-ai-workspace`.
- Keep pull requests and commits ordered cleanly: failing test or validator first, then implementation, then end-to-end verification.
