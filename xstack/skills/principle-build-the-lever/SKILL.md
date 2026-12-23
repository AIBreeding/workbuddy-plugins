---
name: principle-build-the-lever
description: Apply to any non-trivial check, batch analysis, manifest update, or validation workflow. Build a small, deterministic, rerunnable script rather than repeating manual work by hand.
disable-model-invocation: true
---

# Build the Lever

Turn repeatable research and governance checks into small deterministic scripts that any teammate or CI runner can rerun.

- Do one unit by hand to confirm the exact shape, then encode the check or transform into a standalone script (e.g., `tools/`, `scripts/`).
- Make scripts idempotent and safe to rerun; emit structured `--json` output when downstream tools consume the result.
- Prefer a small focused script over a general-purpose framework, and commit it alongside a unit test when it guards a recurring invariant.
