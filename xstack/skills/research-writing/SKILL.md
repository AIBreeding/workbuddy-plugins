---
name: research-writing
description: Tight, provenance-backed scientific and engineering prose standard for breeding AI reports, wiki pages, proposals, READMEs, and PRs. Removes AI filler, enforces clear claims and citations, and follows language conventions.
disable-model-invocation: true
---

# Research Writing

Write so a busy breeding researcher or bioinformatician grasps the point on the first read.

## Core Rules

1. **Cut filler and AI tells:** Delete empty openers ("It is important to note", "This comprehensive approach"), vague attributions ("researchers generally agree"), decorative emojis, and generic wrap-ups.
2. **One idea per sentence:** Use short declarative sentences. Prefer active voice and name the concrete actor, script, dataset, or model.
3. **One name per concept:** Use exact domain terms consistently (`GBLUP`, `ssGBLUP`, `GEBV`, `h²`, `G×E`, `GWAS`, `LD`, `MAF`). Do not swap synonyms mid-document.
4. **Separate fact, provenance, and judgment:**
   - Every quantitative or paper claim carries its source (`(p. 12, §3.2)`, dataset ID, or exact command output).
   - Label unverified extrapolations explicitly (`[inferred]` or `[uncertain]`).
   - Never fabricate citations or silently fill `Team Commentary`.
5. **Formatting discipline:**
   - In `paper-deep-dive` chat outputs, write math in plain Unicode text (`h²`, `σ²_G`, `r(GEBV, TBV)`, `G×E`) with zero LaTeX.
   - Use sentence-case headings and exact file paths, flag names, and runnable commands.
   - Avoid em-dashes or mid-sentence colons as connectors when a period or comma reads cleaner.
6. **Language convention:** Match the user's conversation language for replies; write code comments, logs, manifests, and technical architecture docs in idiomatic English.
