# Playbook: Paper Wiki Ingest

Ingest one paper into the Karpathy-style LLM Paper Wiki (`wiki/`) with full provenance, cross-linking, and human takeaway confirmation.

1. Read `wiki/AGENTS.md` and `../../principle-provenance-or-bust/SKILL.md`.
2. **Acquire raw source:** Place the PDF at `wiki/raw/articles/<date>-<source>-<slug>.<ext>` (if not already present) and run `uv run python tools/wiki-manifest-build.py`. If the script flags `needs_review`, report the missing DOI/URL so `wiki/raw/manifest-overrides.yml` can be updated.
3. **Mandatory takeaway checkpoint:** Read the full paper and discuss its central argument, key claims (with page/section locations), methods, datasets, and affected wiki concepts with the user before writing any wiki page. Wait for confirmation.
4. **Create paper page:** Write `wiki/papers/<source>-<slug>.md` using the `wiki/AGENTS.md` Paper Page schema. Every claim must carry `(p. XX, §section)`; mark uncertain claims `[uncertain]`. Leave `Team Commentary` empty for human review.
5. **Update navigation and backlinks:**
   - Add the paper to the matching direction cluster(s) in `wiki/index.md`.
   - Scan `wiki/concepts/`, `wiki/methods/`, `wiki/datasets/`, `wiki/authors/`, and `wiki/debates/`: update existing pages with backlinks and refreshed `updated` dates; create minimal stub pages for missing high-value entities and log `PAGE NEEDED` in `wiki/log.md`.
6. **Check synthesis impact:** If the paper affects an existing synthesis cluster, propose an update without editing the synthesis automatically.
7. **Log and verify:** Append the ingest entry to `wiki/log.md`, then run `make memory-lint` (or `uv run python tools/memory-lint.py`) to verify frontmatter and relative links. Do not commit without explicit confirmation.

**Reply:** created/updated page list, `PAGE NEEDED` items, synthesis impact note, and `memory-lint` verification output.
