# Playbook: Experiment Hillclimb

Iteratively improve one defined research or engineering metric (e.g., GS predictive ability `r`, calibration slope toward `1.0`, GWAS runtime, or pipeline memory) using disciplined scientific loops.

1. **Freeze the benchmark:** Lock the dataset version, train/validation/test split (never tune on the final held-out test set), evaluation script, random seeds, and baseline number. Record baseline output verbatim.
2. **State the target and guardrails:** Define the primary metric, non-regression guardrails (e.g., bias slope within `[0.85, 1.15]`, runtime budget, zero leakage), and stop criteria.
3. **Run the hypothesis loop:** For each iteration:
   - State one falsifiable biological or algorithmic hypothesis.
   - Make the smallest isolated change that tests only that hypothesis.
   - Run the frozen evaluation script and log `iteration | hypothesis | change | baseline | new | delta | keep/revert` to a dated TSV log under `projects/<name>/output/`.
   - Audit every apparent win with `../../gs-benchmark-audit/SKILL.md` to rule out leakage, variance noise, or measurement error.
   - Keep only statistically meaningful improvements that respect all guardrails; revert everything else cleanly.
4. **Final holdout verification:** Evaluate the winning configuration once on the untouched test split (or forward generation) and report both CV and holdout metrics.

**Reply:** frozen benchmark spec, iteration log path, before/after comparison table, audit verdict, and remaining bottlenecks.
