# xstack

Rigorous WorkBuddy research workflow plugin for crop genomic selection, gene mining, multi-omics phenotype prediction, and intelligent design breeding (`breeding-ai-workspace`).

`xstack` is built from first principles for the WorkBuddy Agent Plugins 1.0.0 runtime and the research conventions of the CAAS Big Data Intelligent Design Breeding Innovation Team.

## Install

Installing `xstack` takes two separate steps: register this repository as a marketplace, then install the `xstack` plugin from that marketplace. Adding the marketplace alone only lists `xstack`; it does not install or enable the plugin, so `/xstack-mode` will not appear until step 4 is done.

WorkBuddy desktop installs plugins through its UI, not through slash commands (there is no `/plugin` or `/reload-plugins` command in the desktop chat).

### Desktop app (recommended)

1. Open **插件管理 / Plugin Management** from the sidebar and switch to the **插件市场 / Marketplace** view.
2. Click **添加市场 / Add Marketplace**.
3. Enter the marketplace source:
   - GitHub: `AIBreeding/workbuddy-plugins`
   - Local checkout: `/path/to/workbuddy-plugins`
4. Find `xstack` in the marketplace list and click **安装 / Install**. Confirm in **插件管理 / Plugin Management** that `xstack` is installed and enabled.
5. Open a new conversation (or restart WorkBuddy), type `/`, and confirm `/xstack-mode` appears.

Plugins and skills are loaded when a conversation session starts, so a conversation that was already open during installation keeps its old skill list. Start a new conversation after installing or enabling `xstack` to use `/xstack-mode`. Installed plugin versions are cached under `~/.workbuddy/plugins/cache/<marketplace>/<plugin>/<version>/`, and enabling/disabling/updating is done from the same panel. If `/xstack-mode` is still missing in a new conversation, verify that `xstack` itself is installed and enabled in **插件管理 / Plugin Management**, not just the `workbuddy-plugins` marketplace.

### Command line (automation / local development)

From the `workbuddy-plugins` repository root:

```bash
make install-local-dry-run   # validate and print the commands without changing state
make install-local           # register marketplace + install/enable xstack
```

This runs `codebuddy plugin marketplace add <repo>` followed by `codebuddy plugin install xstack@workbuddy-plugins --scope user`. A successful install records `xstack@workbuddy-plugins` as enabled in `settings.json` (`enabledPlugins`), so it is enabled in one pass. Verify the result, then start a new WorkBuddy session:

```bash
codebuddy plugin list        # expect: xstack@workbuddy-plugins, Status: enabled
```

If `codebuddy` is not in `PATH`, it defaults to the CLI bundled with WorkBuddy desktop at `/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/cli/bin/codebuddy`; override with `WORKBUDDY_CLI_BIN` if needed. If `plugin list` shows `Status: disabled`, enable it with `codebuddy plugin enable xstack@workbuddy-plugins --scope user` (re-run `plugin list` to confirm `Status: enabled`). The CLI keeps `~/.workbuddy` settings next to the desktop app; if enabling fails while writing settings, check `~/.workbuddy/` for a leftover `.*.workbuddy.lock` directory or retry from the desktop plugin panel, then open a new conversation.

## Quick start

1. Run [`/setup-xstack`](./skills/setup-xstack/SKILL.md) inside your `breeding-ai-workspace` checkout to inspect contracts, `uv` environment, and harness tools.
2. Start any non-trivial research or engineering task with [`/xstack-mode`](./skills/xstack-mode/SKILL.md).
3. Need help picking a playbook or skill? Run [`/xstack-help`](./skills/xstack-help/SKILL.md).

## Playbooks (12)

`/xstack-mode` matches your task to one of twelve domain playbooks under [`skills/xstack-mode/playbooks/`](./skills/xstack-mode/playbooks/literature-survey.md):

| Playbook                                                                         | Purpose                                                                     |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| [literature-survey](./skills/xstack-mode/playbooks/literature-survey.md)         | Scan arXiv + OpenAlex by direction and date window for human triage         |
| [paper-deep-dive](./skills/xstack-mode/playbooks/paper-deep-dive.md)             | Five-module breeding-context deep read in chat (no files written)           |
| [paper-wiki-ingest](./skills/xstack-mode/playbooks/paper-wiki-ingest.md)         | Karpathy LLM-Wiki paper ingest with manifest, takeaway gate, and backlinks  |
| [paper-reproduction](./skills/xstack-mode/playbooks/paper-reproduction.md)       | Track and run paper reproductions with Results Diff and blockers            |
| [innovation-mining](./skills/xstack-mode/playbooks/innovation-mining.md)         | Cross-paper synthesis for provenance-backed gaps and opportunities          |
| [gs-modeling](./skills/xstack-mode/playbooks/gs-modeling.md)                     | Genomic Selection modeling (GBLUP/ssGBLUP/BayesB/ML/DL) with leakage checks |
| [gwas-gene-mining](./skills/xstack-mode/playbooks/gwas-gene-mining.md)           | GWAS, QTL, pangenome, and multi-omics candidate gene mining                 |
| [pipeline-engineering](./skills/xstack-mode/playbooks/pipeline-engineering.md)   | Bioinformatics pipelines, workspace tools, and harness engineering          |
| [proposal-critique](./skills/xstack-mode/playbooks/proposal-critique.md)         | Four-part adversarial critique for grants, breeding plans, and drafts       |
| [experiment-hillclimb](./skills/xstack-mode/playbooks/experiment-hillclimb.md)   | Iterative metric optimization on a frozen benchmark with TSV logging        |
| [knowledge-maintenance](./skills/xstack-mode/playbooks/knowledge-maintenance.md) | Deterministic `memory-lint`/`skill-eval` plus 8-class semantic wiki lint    |
| [session-harvest](./skills/xstack-mode/playbooks/session-harvest.md)             | Checkpoint, delta manifest, and confirmed D1-D4 workspace harvest           |

## Core workflow skills (12)

| Skill                                                         | Use when                                                               |
| ------------------------------------------------------------- | ---------------------------------------------------------------------- |
| [`/xstack-mode`](./skills/xstack-mode/SKILL.md)               | Default entry router for any structured research or engineering task   |
| [`/xstack-help`](./skills/xstack-help/SKILL.md)               | Picking the right playbook, skill, or prompt template                  |
| [`/setup-xstack`](./skills/setup-xstack/SKILL.md)             | Checking `breeding-ai-workspace` readiness and WorkBuddy model config  |
| [`/paper-triage`](./skills/paper-triage/SKILL.md)             | Scanning, deep-reading, or ingesting crop breeding papers              |
| [`/wiki-reason`](./skills/wiki-reason/SKILL.md)               | Retrieval-as-Reasoning wiki queries, semantic wiki lint, and gap scans |
| [`/repro-tracker`](./skills/repro-tracker/SKILL.md)           | Tracking paper reproductions and Results Diff tables                   |
| [`/gs-benchmark-audit`](./skills/gs-benchmark-audit/SKILL.md) | Auditing GS/GWAS metrics for leakage, bias, and baseline fairness      |
| [`/critique-proposal`](./skills/critique-proposal/SKILL.md)   | Four-part adversarial critique of proposals and manuscripts            |
| [`/research-arena`](./skills/research-arena/SKILL.md)         | Parallel competing modeling or pipeline proposals with judge           |
| [`/research-swarm`](./skills/research-swarm/SKILL.md)         | Parallel fan-out across papers, crops, traits, or datasets             |
| [`/audit-diff`](./skills/audit-diff/SKILL.md)                 | Adversarial read-only audit of code, reports, or wiki updates          |
| [`/research-writing`](./skills/research-writing/SKILL.md)     | Tight, provenance-backed scientific and engineering prose              |

## Principles (14)

- **Scientific Rigor:** [`provenance-or-bust`](./skills/principle-provenance-or-bust/SKILL.md), [`prevent-data-leakage`](./skills/principle-prevent-data-leakage/SKILL.md), [`explain-the-metric`](./skills/principle-explain-the-metric/SKILL.md), [`biology-before-architecture`](./skills/principle-biology-before-architecture/SKILL.md), [`reproducibility-by-default`](./skills/principle-reproducibility-by-default/SKILL.md).
- **Workspace & Knowledge Discipline:** [`wiki-first-reasoning`](./skills/principle-wiki-first-reasoning/SKILL.md), [`layered-memory`](./skills/principle-layered-memory/SKILL.md), [`data-contract-authority`](./skills/principle-data-contract-authority/SKILL.md), [`human-owns-judgment`](./skills/principle-human-owns-judgment/SKILL.md).
- **Execution & Engineering:** [`foundational-data-shape`](./skills/principle-foundational-data-shape/SKILL.md), [`smallest-change`](./skills/principle-smallest-change/SKILL.md), [`prove-it-works`](./skills/principle-prove-it-works/SKILL.md), [`build-the-lever`](./skills/principle-build-the-lever/SKILL.md), [`sequence-verifiable-units`](./skills/principle-sequence-verifiable-units/SKILL.md).

## Subagents (2)

- [`xstack-researcher`](./agents/xstack-researcher.md): Delegate subagent for delegated playbook execution inside WorkBuddy's `Agent` tool.
- [`provenance-auditor`](./agents/provenance-auditor.md): Read-only adversarial auditor (`disallowedTools: Write, Edit`) checking provenance, leakage, metric honesty, and workspace gates.

## Guide

See [`docs/guide.md`](./docs/guide.md) for end-to-end researcher workflows inside `breeding-ai-workspace`.

## License

[PolyForm Noncommercial License 1.0.0](./LICENSE) (`PolyForm-Noncommercial-1.0.0`). Free for noncommercial, academic, and public research use. Commercial licensing requires separate written authorization from AIBreeding (`lihuihui@caas.cn`).

`Required Notice: Copyright (c) 2026 AIBreeding (CAAS Big Data Intelligent Design Breeding Innovation Team) (https://github.com/AIBreeding/workbuddy-plugins/tree/main/xstack)`
