---
name: audit-diff
description: Run an adversarial read-only audit on a code diff, GS/GWAS report, notebook, or wiki update using the provenance-auditor subagent and verify every finding with real evidence. Use for /audit-diff or before PR review.
disable-model-invocation: true
---

# Audit Diff

Spawn an independent read-only audit before trusting or merging non-trivial research code, reports, or wiki ingests.

## Steps

1. **Define exact scope:** Collect the target diff (`git diff` / `git status`), modified wiki pages, or experiment output directory.
2. **Spawn `provenance-auditor`** via WorkBuddy's `Agent` tool (`subagent_type: "provenance-auditor"`):
   - Line 1 of kickoff: `Read <path-to-xstack-mode>/worker.md before anything else.`
   - Point the auditor at the exact changed files, dataset contracts (`docs/data-sources.md`), and applicable rules (`rules/registry.yml`, `projects/<name>/rules.yml`).
   - Require the auditor to check provenance, data leakage, metric honesty, reproducibility, security hygiene, and workspace gates.
3. **Triage findings on merits:**
   - Reproduce or verify every `High` and `Medium` finding directly on the real files or by running the relevant check (`make memory-lint`, `make skill-eval`, `trace-analyzer.py`, unit tests).
   - Fix confirmed defects immediately; dismiss false positives only with concrete observed evidence.
4. **Re-verify:** After fixes, re-run the real validation commands and confirm a clean verdict (`VERIFIED`).
