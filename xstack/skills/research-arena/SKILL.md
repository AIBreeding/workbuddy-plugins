---
name: research-arena
description: Run competing parallel proposals or prototypes (e.g., GBLUP vs BayesB vs multi-omics architecture, or competing pipeline designs) using WorkBuddy Agent subagents and judge them on fixed criteria. Use for /research-arena or contested design choices.
disable-model-invocation: true
---

# Research Arena

When a modeling, experimental, or pipeline design admits multiple legitimate shapes, spawn parallel subagents to propose or prototype alternatives, then synthesize the strongest design.

## Steps

1. **Frame the arena brief:** State the goal, biological/data constraints, fixed benchmark or evaluation contract, and exact comparison axes (e.g., leakage risk, predictive accuracy vs interpretability, compute/memory cost, maintenance complexity).
2. **Spawn 2–3 fresh `xstack-researcher` runners in parallel** via WorkBuddy's `Agent` tool (`run_in_background: true`):
   - Line 1 of each prompt must be `Read <path-to-xstack-mode>/worker.md before anything else.` plus the absolute path to `xstack-mode/SKILL.md`.
   - Give each runner an isolated target directory or worktree if writing prototype files so runners never collide on shared state.
   - Assign distinct design hypotheses (for example: Runner A = linear mixed model / ssGBLUP baseline + biological priors; Runner B = regularized kernel / gradient boosting on multi-omics features; Runner C = lightweight neural encoder with G×E covariates).
   - In WorkBuddy, omit `model` unless multiple real model IDs are configured in `~/.workbuddy/models.json`; if multiple configured models exist, assign distinct models across runners and report which model ran each arm.
3. **Judge objectively:** Spawn `provenance-auditor` (read-only) to evaluate all runner outputs side by side against the fixed criteria, flagging any unverified assumptions, leakage traps, or hidden complexity.
4. **Converge:** Present a compact comparison table, select the winning design (or explicitly merge the best verified parts), and state the tradeoffs transparently.
