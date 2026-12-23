# xstack Researcher Guide

This guide walks through common daily workflows using `xstack` inside WorkBuddy with `breeding-ai-workspace`.

## 1. Verify workspace readiness

Run `/setup-xstack` when opening a fresh checkout of `breeding-ai-workspace`. It invokes `skills/setup-xstack/scripts/check_workspace.py` to verify `AGENTS.md`, `wiki/AGENTS.md`, `rules/registry.yml`, `docs/data-sources.md`, `tools/`, `uv`, and `.venv`.

## 2. Example prompts

**Literature scan for phenotype prediction:**

```text
/xstack-mode Scan new phenotype-prediction papers from 2026-01-01 to 2026-06-30 using tools/paper-queries.yml and present a triage table without auto-ingesting.
```

**Single-paper breeding deep read:**

```text
/paper-triage 精读这篇 arXiv:2605.25480，按 5 模块育种视角拆解，不落盘。
```

**Wiki ingest with human takeaway checkpoint:**

```text
/xstack-mode 摄论文 wiki/raw/articles/2026-06-28-arxiv-example.pdf，先刷新 manifest 并与我讨论核心论点，再写 wiki 页面。
```

**Genomic selection modeling & leakage audit:**

```text
/xstack-mode Build a 5-fold CV1/CV2 GBLUP vs BayesB comparison for maize grain yield in projects/genomic-selection/, lock seeds, audit leakage with provenance-auditor, and write a governed report.
```

**Proposal critique:**

```text
/critique-proposal 深挖一下这份作物多组学智能育种项目申请书，重点检查样本量、G×E 验证和基线对比。
```

**Session wrap-up:**

```text
/xstack-mode wrap up this session for projects/genomic-selection: write .session-checkpoint.yml, generate .harvest-delta if needed, and ask before updating AGENTS.md or memory-log.
```

## 3. WorkBuddy runtime conventions

- WorkBuddy invokes subagents via the `Agent` tool (`subagent_type: "xstack-researcher"`, `"provenance-auditor"`, or `"general-purpose"`).
- Subagents inherit the active session model by default; explicit model overrides only accept real IDs present in `~/.workbuddy/models.json`.
- Whenever you edit `xstack`, bump `version` in both `xstack/.codebuddy-plugin/plugin.json` and root `.codebuddy-plugin/marketplace.json` so WorkBuddy cache updates pick up the change.
