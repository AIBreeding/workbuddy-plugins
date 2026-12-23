---
name: paper-triage
description: Scan, deep-read, or ingest crop breeding and genomics papers aligned with breeding-ai-workspace (arXiv/OpenAlex scan, 5-module breeding deep read, or Karpathy LLM-Wiki ingest). Triggers include 精读这篇, deep read, 扫一下 arxiv, scan papers, 摄论文, ingest paper.
---

# Paper Triage

Handle the full literature funnel cleanly without mixing scan, deep-read, and ingest responsibilities.

## Mode Selection

Pick exactly one mode from the user's intent:

1. **Scan (`扫一下 arxiv`, `最近有什么新论文`, `scan papers`):**
   - Follow [literature-survey](../xstack-mode/playbooks/literature-survey.md).
   - Require `direction` (`gene-mining` | `phenotype-prediction` | `breeding-platform`) and date window (`--from`, `--to`).
   - Never auto-ingest scan results. Hand off only `arxiv:` / `doi:` / `url:` `ingest_source` values (never `openalex:W<id>`).
2. **Deep Read (`精读这篇`, `deep read`, `拆解这篇`):**
   - Follow [paper-deep-dive](../xstack-mode/playbooks/paper-deep-dive.md).
   - Output the 5 fixed sections in plain text (zero LaTeX, zero LLM buzzword substitution, strictly breeding terminology).
   - Keep output in chat only; do not write files to `wiki/` or `projects/`.
3. **Wiki Ingest (`摄论文`, `ingest paper`, `加一篇论文`):**
   - Follow [paper-wiki-ingest](../xstack-mode/playbooks/paper-wiki-ingest.md).
   - Mandatory gate: discuss central argument and key claims with the user before creating `wiki/papers/<source>-<slug>.md`.
   - Update `wiki/raw/manifest.yml` via `tools/wiki-manifest-build.py`, attach `(p. XX, §section)` provenance to every claim, leave `Team Commentary` blank, update backlinks across affected concept/method/dataset/author/debate pages, and append to `wiki/log.md`.
