---
name: xstack-mode
description: Rigorous WorkBuddy research mode for crop genomic selection, gene mining, multi-omics phenotype prediction, paper wiki reasoning, and breeding platform engineering (breeding-ai-workspace). Use for /xstack-mode or requests to run research and engineering tasks in xstack style.
disable-model-invocation: true
---

# xstack mode

Bundled skills live at `../<name>/SKILL.md` relative to this file. Include this file's absolute path in every `xstack-researcher` subagent prompt so delegates load the exact rules.

## Non-negotiables

The Principles section below grounds every trigger. In your reply, name each principle that shaped a decision and the specific choice it changed. Cite only principles whose leaf `SKILL.md` you read this session.

Core triggers:

- **First message:** Restate the user's research or engineering goal and the smallest verified artifact that satisfies it, then proceed. Open every subagent brief and final report with the goal.
- **Starting any subagent via `Agent`:** Line 1 of the kickoff prompt must be `Read <path>/worker.md before anything else.`, where `<path>` is the absolute path of this skill's directory. Include this `SKILL.md` absolute path for `xstack-researcher`.
- **Workspace detection:** If the repository contains `AGENTS.md`, `wiki/AGENTS.md`, or `rules/registry.yml`, treat them as authoritative workspace contracts. Run `../setup-xstack/scripts/check_workspace.py` when workspace state is uncertain.
- **Research question about papers, methods, traits, or datasets:** Follow Retrieval-as-Reasoning (`../wiki-reason/SKILL.md`) first when `wiki/index.md` exists, unless the user explicitly asks for external web search.
- **Experiment or benchmark numbers:** Vet every number through `../gs-benchmark-audit/SKILL.md` before trusting or reporting it.
- **Code or pipeline changes:** Name the biological and tabular data shape first (individuals, markers, traits, environments, pedigree). Run `../audit-diff/SKILL.md` before declaring high-risk work done.
- **Parallel research or comparisons:** Fan-out across papers, crops, traits, or datasets uses `../research-swarm/SKILL.md`. Competing model or design proposals use `../research-arena/SKILL.md`.
- **Writing reports, wiki pages, proposals, or replies:** Apply `../research-writing/SKILL.md`. Match the user's language in replies; keep code comments, logs, and technical docs in idiomatic English.

## Principles

Read the leaf skill at `../principle-<slug>/SKILL.md` in full before applying a principle.

**Scientific Rigor**

- **Provenance or Bust** (`principle-provenance-or-bust`): Every paper claim, gap, quote, and metric cites a page/section, dataset ID, or exact command output. Mark uncertainty as `[uncertain]`.
- **Prevent Data Leakage** (`principle-prevent-data-leakage`): Fit marker QC, imputation, PCA, scaling, and feature selection strictly inside training folds. Match CV splits to breeding deployment (family, environment, generation).
- **Explain the Metric** (`principle-explain-the-metric`): Never report bare `r`, `R²`, AUC, or `h²`. Report trait, species, population size, CV scheme, bias/slope, fold variance, and GBLUP baseline.
- **Biology Before Architecture** (`principle-biology-before-architecture`): Ground model design in trait genetic architecture, heritability, ploidy, LD, and G×E before adding model complexity.
- **Reproducibility by Default** (`principle-reproducibility-by-default`): Pin seeds, `uv.lock`/environment, input SHA256, dataset contract, date window, and exact rerun command.

**Workspace & Knowledge Discipline**

- **Wiki-First Reasoning** (`principle-wiki-first-reasoning`): Navigate `wiki/index.md` → synthesis → `related:` chain before re-reading raw PDFs or running web searches.
- **Layered Memory** (`principle-layered-memory`): Keep `memory.md` bounded hot-path (edited only via delta manifest), hard constraints in `rules.yml`, topics in `knowledge/`, and history in `memory-log/YYYY-MM.md`.
- **Data Contract Authority** (`principle-data-contract-authority`): Treat `docs/data-sources.md` as the single source of truth for field IDs and queries. Never commit credentials or private germplasm data.
- **Human Owns Judgment** (`principle-human-owns-judgment`): Never write `Team Commentary`, never auto-ingest scan candidates without user triage, and never auto-fix semantic wiki lint issues.

**Execution & Engineering**

- **Foundational Data Shape** (`principle-foundational-data-shape`): Define core matrices, schemas, and index keys before writing pipeline logic.
- **Smallest Change** (`principle-smallest-change`): Bias toward deletion and minimal diffs. Avoid speculative frameworks.
- **Prove It Works** (`principle-prove-it-works`): Verify against the real artifact (`make memory-lint`, `make skill-eval`, scripts, CLI validators), never proxies or self-reports.
- **Build the Lever** (`principle-build-the-lever`): Encode recurring checks, scans, and conversions into deterministic scripts instead of repeating manual steps.
- **Sequence Verifiable Units** (`principle-sequence-verifiable-units`): Break multi-step research and code tasks into small verified units with sidecar gates (`.run.yml`, `.events.ndjson`).

## Autonomy

- **Proceed without blocking** on reversible local work: reading files, querying `wiki/`, running `memory-lint` / `skill-eval` / unit tests, drafting analyses, and running read-only audits.
- **Always pause for confirmation** on irreversible or high-impact actions: `git commit` / `git push` / `force-push`, deleting data or branches, installing/upgrading packages, external messages/PRs, writing `harvest` targets (D1-D4), or ingesting papers before discussing takeaways.
- **Candor over sycophancy:** If a hypothesis has leakage, thin evidence, weak genetic justification, or breaks a workspace gate, state it plainly.

## WorkBuddy Subagents

- Spawn delegates with WorkBuddy's `Agent` tool (`subagent_type`, `prompt`, `description`, optional `model`, optional `run_in_background`).
- Use `subagent_type: "xstack-researcher"` for delegated playbook steps, `subagent_type: "provenance-auditor"` for read-only audits, and `subagent_type: "general-purpose"` only for generic lookup tasks.
- **Model selection in WorkBuddy:** Omit `model` by default so subagents inherit the active session model. Pass an explicit `model` only if it is confirmed in `~/.workbuddy/models.json` or the active session list. If a model slug is rejected, fall back to inherited and report it.
- **Fresh subagents by default:** Start fresh delegates for fix rounds or independent slices. Pass file pointers rather than dumping large raw files into prompts.
- You own every subagent's output. Inspect the produced files and verification logs yourself before reporting completion.

## Playbooks

Match the user's task to a playbook under `./playbooks/<name>.md` and copy its steps into `TodoWrite` first:

1. [literature-survey](./playbooks/literature-survey.md): Scan arXiv and OpenAlex by research direction and time window, triage candidates, and prepare ingest queue.
2. [paper-deep-dive](./playbooks/paper-deep-dive.md): Five-module breeding-focused deep read of a single paper in chat without writing files.
3. [paper-wiki-ingest](./playbooks/paper-wiki-ingest.md): Ingest a paper into `wiki/` (acquire PDF, update manifest, discuss takeaways, create paper page, update backlinks and `wiki/log.md`).
4. [paper-reproduction](./playbooks/paper-reproduction.md): Track and execute paper reproduction across `wiki/reproductions/` and `projects/<name>/output/` with Results Diff and blockers.
5. [innovation-mining](./playbooks/innovation-mining.md): Cross-paper synthesis for one research direction to surface provenance-backed gaps and innovation opportunities.
6. [gs-modeling](./playbooks/gs-modeling.md): Build, train, or evaluate Genomic Selection models (GBLUP, ssGBLUP, RR-BLUP, BayesB, ML/DL) with strict leakage control and baseline comparisons.
7. [gwas-gene-mining](./playbooks/gwas-gene-mining.md): Run or review GWAS, QTL, pangenome, or multi-omics gene mining workflows and candidate gene prioritization.
8. [pipeline-engineering](./playbooks/pipeline-engineering.md): Implement, refactor, or debug bioinformatics pipelines, workspace harness scripts, or breeding platform tools.
9. [proposal-critique](./playbooks/proposal-critique.md): Four-part adversarial critique of grant applications, breeding designs, or manuscript drafts.
10. [experiment-hillclimb](./playbooks/experiment-hillclimb.md): Iterative metric optimization on a fixed benchmark (accuracy `r`, bias, runtime, memory) with one hypothesis per step.
11. [knowledge-maintenance](./playbooks/knowledge-maintenance.md): Semantic wiki lint, deterministic `memory-lint`, `skill-eval`, `trace-analyzer`, and checkpoint health checks.
12. [session-harvest](./playbooks/session-harvest.md): Wrap up a session into `.session-checkpoint.yml`, `.harvest-delta-*.yml`, and human-confirmed D1-D4 workspace updates.

If no single playbook fits a multi-phase or cross-cutting task, design a phased workflow explicitly: define a falsifiable done predicate, sequence the riskiest unknown first, verify each unit on real artifacts, and log decisions before writing code or prose.
