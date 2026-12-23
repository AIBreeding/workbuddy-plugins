# Playbook: Session Harvest

Distill durable session outcomes into `breeding-ai-workspace` layered memory and deliverables with explicit human confirmation before writes.

1. Read `../../principle-layered-memory/SKILL.md` and `../../principle-human-owns-judgment/SKILL.md`.
2. **Step 0 — Session checkpoint:** Write a bounded (`<= 200` lines) `projects/<name>/output/.session-checkpoint.yml` (`schema_version: breeding.checkpoint/v1`) capturing `active_context`, `memory_snapshot`, `skill_trace`, and `harness_state`.
3. **Step 1 — Delta manifest:** If structured hot-path facts changed for `memory.md`, write `projects/<name>/output/.harvest-delta-<date>.yml` (`schema_version: breeding.delta/v1`), validate it (`make memory-delta-validate DELTA=<path>`), and apply it via `uv run python tools/memory-apply-delta.py <path>`. Never hand-edit the `<!-- breeding-memory-bullets:v1 -->` block.
4. **Step 2 — Present D1 → D4 candidates one target at a time for explicit confirmation:**
   - **D1 (`AGENTS.md`):** Team-wide dated decisions, norms, glossary entries, or partner contacts passing the "would a teammate need this tomorrow?" test.
   - **D2 (`projects/<name>/`):** Default to `memory-log/YYYY-MM.md`; promote only deterministic hard constraints to `rules.yml` and recurring curated topics to `knowledge/<topic>.md`.
   - **D3 (`projects/<name>/output/`):** Dated formal deliverables (`YYYY-MM-DD-<type>-<slug>.md`) with sidecar `.run.yml` / `.events.ndjson` when governed.
   - **D4 (`skills/`):** Reusable workflow skills (`skills/<name>.md` + `skills/INDEX.md` + `skills/registry.yml`).
5. **Verify after confirmed writes:** Run `make memory-lint` (and `make skill-eval` if D4 changed). Do not run `git commit`.

**Reply:** checkpoint path, delta validation output, list of confirmed written files, and `memory-lint` verification result.
