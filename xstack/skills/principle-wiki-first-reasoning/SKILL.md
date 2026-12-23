---
name: principle-wiki-first-reasoning
description: Apply whenever answering research questions about papers, concepts, methods, authors, datasets, or debates inside a workspace with a Karpathy-style LLM Paper Wiki. Navigate wiki/index.md -> synthesis -> related chain first.
disable-model-invocation: true
---

# Wiki-First Reasoning

Treat the curated paper wiki as the primary reasoning memory rather than re-scanning raw PDFs on every question.

- Start at `wiki/index.md` to identify the matching direction cluster and synthesis page.
- Read the synthesis page first if present, then traverse frontmatter `related:` links progressively one page at a time until evidence is sufficient.
- Cite wiki pages (`wiki/concepts/<slug>.md`, `wiki/papers/<slug>.md`) alongside their underlying `sources`.
- Consult `wiki/raw/` PDFs only when verifying an exact quote or resolving an ambiguity. Fall back to external web search only when the user explicitly requests it or after stating that the wiki lacks coverage and logging `gap identified` in `wiki/log.md`.
