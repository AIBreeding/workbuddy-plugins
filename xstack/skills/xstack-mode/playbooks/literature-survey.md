# Playbook: Literature Survey

Scan arXiv and OpenAlex by research direction and date window, present candidates for human triage, and prepare an ingest queue without auto-ingesting.

1. Confirm direction tag (`gene-mining`, `phenotype-prediction`, or `breeding-platform`) and explicit date window (`--from YYYY-MM-DD --to YYYY-MM-DD`). Ask only if missing.
2. Read `tools/paper-queries.yml` in `breeding-ai-workspace` (if present). Do not invent ad-hoc query strings when curated queries exist; if queries need tuning, run `uv run python tools/paper-scan.py probe --direction <direction>` first.
3. Run the dual-source scan:
   ```bash
   uv run python tools/paper-scan.py scan --direction <direction> --from <YYYY-MM-DD> --to <YYYY-MM-DD>
   ```
   If the tool reports query config drift since the previous scan, flag that the new batch is not directly comparable to the prior batch.
4. Present triage summary to the user: total hits, already-ingested count, new candidate count, and a ranked shortlist with title, venue, publication date, and `ingest_source` (`arxiv:`, `doi:`, or `url:` only; never `openalex:W<id>`).
5. Append the scan entry to `wiki/log.md` (`## [YYYY-MM-DD] scan | <direction> | <from> to <to> | <N> candidates (<M> new)`).
6. Stop before ingesting. Hand user-selected `ingest_source` items to the [paper-wiki-ingest](./paper-wiki-ingest.md) playbook.

**Reply:** direction, date window, candidate counts, drift warnings (if any), and the triage table.
