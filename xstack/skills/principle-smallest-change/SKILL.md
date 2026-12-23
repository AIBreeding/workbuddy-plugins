---
name: principle-smallest-change
description: Apply when designing refactors, sizing diffs, or adding helper scripts and abstractions. Bias toward deletion and the smallest change that solves the research or engineering problem.
disable-model-invocation: true
---

# Smallest Change

Fewer clear lines beat speculative frameworks and layered boilerplate.

- Consolidate each configuration or domain rule behind one authoritative source (`rules/registry.yml`, `docs/data-sources.md`, `tools/paper-queries.yml`) instead of duplicating it across files.
- Keep diffs scoped tightly to the active task; remove dead code and unused scripts rather than wrapping them.
- Add abstractions only when they eliminate real duplication or prevent invalid states.
