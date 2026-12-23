---
name: principle-layered-memory
description: Apply when reading or writing workspace and project memory in breeding-ai-workspace. Respect the four-tier boundary between rules.yml, bounded memory.md, curated knowledge/, and append-only memory-log/.
disable-model-invocation: true
---

# Layered Memory

Keep hot context small and deterministic constraints machine-checkable.

- Read order when entering `projects/<name>/`: check `output/.session-checkpoint.yml` (if `< 24h` old), then `README.md`, `memory.md`, and `rules.yml`. Read `knowledge/<topic>.md` only when relevant; never preload `memory-log/` by default.
- Write routing: deterministic hard rules go to `rules.yml`; bounded active constraints go to `memory.md` strictly via a `.harvest-delta-*.yml` manifest and `tools/memory-apply-delta.py`; recurring topics go to `knowledge/<topic>.md`; chronological history defaults to `memory-log/YYYY-MM.md`.
- Never treat `memory.md` as an unbounded append-only log, and never hand-edit its `<!-- breeding-memory-bullets:v1 -->` block.
