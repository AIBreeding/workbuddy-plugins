---
name: research-swarm
description: Fan out parallel WorkBuddy Agent subagents across independent research slices (papers, crops, traits, datasets, or workspace modules) and aggregate into one structured synthesis. Use for /research-swarm or batch research tasks.
disable-model-invocation: true
---

# Research Swarm

Parallelize independent, non-overlapping research or verification slices and return one unified report.

## Rules Before Fan-Out

1. **Verify slice independence:** Confirm each worker writes only to its own disjoint output file (or runs read-only). Never let two parallel workers edit `wiki/index.md`, `wiki/log.md`, or the same `memory.md` concurrently; aggregate shared-file updates once in the main orchestrator after workers finish.
2. **Define a uniform output contract:** Every worker must return the same compact fields (e.g., `slice_id | status | key_findings | provenance | blockers`) so results aggregate cleanly without bloating the main context window.
3. **Spawn workers in parallel** via WorkBuddy's `Agent` tool (`subagent_type: "xstack-researcher"`, `run_in_background: true`):
   - Line 1 of each kickoff: `Read <path-to-xstack-mode>/worker.md before anything else.` plus the absolute path to `xstack-mode/SKILL.md`.
   - Pass file paths, not dumped file contents.
   - Omit `model` so workers inherit the active WorkBuddy session model unless the user specifies an available model ID.
4. **Verify and aggregate:** Inspect each worker's artifacts directly (never trust a bare summary), synthesize one compact table in the main thread, and apply any shared-file updates (`wiki/index.md`, `wiki/log.md`) sequentially once.
