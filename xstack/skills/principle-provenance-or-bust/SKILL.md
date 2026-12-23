---
name: principle-provenance-or-bust
description: Apply to every paper ingest, wiki query, synthesis gap, benchmark report, or proposal critique. Attach exact source provenance to every claim and mark uncertainty explicitly instead of fabricating.
disable-model-invocation: true
---

# Provenance or Bust

Every factual claim in research work must point back to a verifiable primary source.

- Paper pages cite `(p. XX, §section)` for each key claim and exact page numbers for direct quotes.
- Synthesis pages cite `[../papers/<slug>.md] §<section>` for every established finding and name the exact papers that omit or contradict a point for every gap.
- Experiment and governance reports cite exact dataset IDs from `docs/data-sources.md`, date windows, and rerun commands.
- When a source does not state a number or method detail, write `[uncertain]` or state that the source omits it. Never fill gaps from model training memory.
