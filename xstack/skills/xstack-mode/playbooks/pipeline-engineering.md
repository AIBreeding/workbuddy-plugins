# Playbook: Pipeline Engineering

Implement, refactor, or fix bioinformatics scripts, breeding platform modules, or workspace harness tools (`tools/`, `projects/<name>/tools/`).

1. **Trace affected subsystem and name the data shape:** Read `../../principle-foundational-data-shape/SKILL.md` and `../../principle-smallest-change/SKILL.md`. Define input/output schemas, file formats (VCF, PLINK, HapMap, CSV/Parquet, YAML/NDJSON), invariants, and error boundaries before writing code.
2. **Capture baseline:** Run the existing test suite or failing reproduction command and record baseline output.
3. **Choose implementation shape:** If multiple viable designs exist (e.g., storage layout, parallelization boundary, parser architecture), run `../../research-arena/SKILL.md` to compare approaches before committing.
4. **Implement in verifiable units:** Apply `../../principle-sequence-verifiable-units/SKILL.md`. Write failing unit tests first where a cheap local test path exists, implement minimal changes, and verify each unit before moving to the next.
5. **Audit the diff:** Run `../../audit-diff/SKILL.md` (spawning `provenance-auditor`) to check edge cases, silent failures, path hygiene, and workspace rules.
6. **Prove it works:** Run real verification commands (`uv run python -m unittest discover -s tests -v`, `make harness-ci`, `make presubmit`, or script end-to-end tests) and inspect real outputs.

**Reply:** goal, data shape and design choice, files changed, observed test/check outputs, and open follow-ups.
