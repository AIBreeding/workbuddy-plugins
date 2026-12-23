# Playbook: Knowledge Maintenance

Audit the health of `wiki/`, layered project memories, skill routing, and execution traces without unauthorized auto-fixes.

1. **Run deterministic workspace checks first:**
   ```bash
   make memory-lint
   make skill-eval
   make checkpoint-age
   ```
   If `.events.ndjson` files changed, also run `uv run python tools/trace-analyzer.py <paths>`.
2. **Run semantic wiki lint** (if `wiki/` exists): Inspect all 8 semantic defect classes from `wiki/AGENTS.md` (duplicate pages, stale pages > 3 months with newer related ingests, inter-page contradictions, mentioned-but-missing pages, orphan pages, overgrown pages > 300 lines, weak/stub pages, thin single-source support). Do not scan `wiki/raw/` and do not repeat deterministic findings already reported by `memory-lint.py`.
3. **Produce prioritized report:** Group findings into `High`, `Medium`, and `Low` severity with exact file paths and concrete recommended actions.
4. **Do not auto-fix semantic wiki issues:** Append the lint summary line to `wiki/log.md` (`## [YYYY-MM-DD] lint | <N> issues found (H high, M medium, L low)`) and let the user prioritize fixes.

**Reply:** deterministic check pass/fail summary, prioritized semantic lint report, and proposed next cleanup tasks.
