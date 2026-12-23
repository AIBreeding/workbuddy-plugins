# Playbook: Paper Reproduction

Execute and track a paper experiment reproduction across `wiki/reproductions/` and `projects/<name>/output/` with strict provenance and Results Diff.

1. Confirm `wiki/papers/<slug>.md` exists. If not, stop and run [paper-wiki-ingest](./paper-wiki-ingest.md) first.
2. Read `wiki/AGENTS.md` (§Reproduction Page) and `../../principle-reproducibility-by-default/SKILL.md`.
3. Confirm target project directory under `projects/<name>/` (using the paper's `directions` tag, e.g., `projects/genomic-selection/`).
4. Create the tracking page `wiki/reproductions/<date>-<paper-slug>-<exp>.md` starting at `Status: not-started` and initialize the code/data workspace at `projects/<name>/output/<date>-repro-<slug>/` (never place code inside `wiki/`).
5. Lock reproducibility metadata before running: repository commit hash, Python/R version, `uv.lock` or package versions, hardware specs, random seeds, dataset source contract (`docs/data-sources.md`), and exact command.
6. Run the reproduction and record every metric in the **Results Diff** table (`metric | paper | ours | diff | notes`). Audit numbers with `../../gs-benchmark-audit/SKILL.md`.
7. Update `Status` (`in-progress` → `reproduced` | `partial` | `failed`), log blockers under `Blockers` (move resolved ones to `Notes`, never delete), link the reproduction from `wiki/papers/<slug>.md` and `wiki/index.md`, and append to `wiki/log.md`.
8. Run `make memory-lint` and verify all outputs.

**Reply:** reproduction status, Results Diff table, recorded blockers, artifact paths, and lint verification output.
