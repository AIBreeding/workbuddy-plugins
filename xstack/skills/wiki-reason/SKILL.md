---
name: wiki-reason
description: Karpathy-style LLM Paper Wiki Retrieval-as-Reasoning query, semantic wiki lint, and direction-scoped innovation gap synthesis for breeding-ai-workspace. Triggers include 查一下, 知识库里, look up, lint wiki, wiki 体检, 挖创新点, gap 分析, innovation scan.
---

# Wiki Reason

Operate on `wiki/` using Retrieval-as-Reasoning rather than brute-force repo grep or raw PDF rereading.

## Mode Selection

1. **Query (`查一下`, `找一下`, `之前有没有`, `知识库里`, `look up`, `retrieve`):**
   - Read `wiki/AGENTS.md` if not yet loaded.
   - Cascade strictly in 3 steps:
     1. Read `wiki/index.md` to locate the target direction cluster and any existing synthesis page.
     2. Read the synthesis page (if present), then follow `related:` frontmatter links one page at a time until evidence is sufficient.
     3. Answer strictly from wiki pages with clickable relative paths plus underlying `sources`. Do not re-read `wiki/raw/` PDFs unless verifying an exact verbatim quote.
   - If the wiki lacks coverage, say so explicitly instead of padding from training memory, and log `## [YYYY-MM-DD] query | gap identified | <topic>` in `wiki/log.md`.
   - If the answer is substantial (> 1 paragraph) and likely reusable, propose saving a synthesis page and wait for confirmation.
2. **Semantic Lint (`lint wiki`, `查 wiki 问题`, `wiki 体检`):**
   - Follow [knowledge-maintenance](../xstack-mode/playbooks/knowledge-maintenance.md).
   - Check the 8 semantic categories (duplicates, stale pages, contradictions, mentioned-but-missing pages, orphans, overgrown pages > 300 lines, weak/stub pages, thin single-source support).
   - Output a prioritized `High / Medium / Low` report and append one summary line to `wiki/log.md`. Never auto-fix.
3. **Innovation Scan (`挖创新点`, `gap 分析`, `innovation scan`):**
   - Follow [innovation-mining](../xstack-mode/playbooks/innovation-mining.md).
   - Require one direction tag (`gene-mining` | `phenotype-prediction` | `breeding-platform`) and date window; abort if `< 5` ingested papers exist. Every gap must cite specific wiki papers; leave `Team Commentary` empty.
