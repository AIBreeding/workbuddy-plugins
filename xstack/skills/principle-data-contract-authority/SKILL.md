---
name: principle-data-contract-authority
description: Apply before writing data queries, ETL scripts, or governance reports. Consume docs/data-sources.md as the single source of truth for field IDs, auth prewarm steps, and known schema traps.
disable-model-invocation: true
---

# Data Contract Authority

Never re-derive field IDs, phenotype units, or database query shapes from scratch when a data contract exists.

- Read `docs/data-sources.md` before querying public genomic databases or internal breeding data systems.
- Declare dataset IDs, reference genome assembly versions, date windows, and multi-day/multi-season aggregation rules in every governed output (`rule:source-dataset-declared`, `rule:date-window-declared`).
- Never write API keys, tokens, cookies, passwords, private keys, production IPs, or proprietary germplasm dumps into repository files, prompts, or plugin packages.
