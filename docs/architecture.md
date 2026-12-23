# Architecture and Technical Design

This document records the technical design of `workbuddy-plugins` and its flagship plugin `xstack`, grounded in the live WorkBuddy / CodeBuddy plugin runtime and the research workflows of `breeding-ai-workspace`.

## 1. WorkBuddy Plugin Protocol

WorkBuddy is Tencent's AI agent desktop and CLI runtime built on the CodeBuddy Code engine. Its plugin system implements the Agent Plugins 1.0.0 specification plus a closed WorkBuddy extension namespace (`extensions["ai.workbuddy"]`).

### 1.1 Marketplace layer

- **Manifest location:** `.codebuddy-plugin/marketplace.json` at the repository root. WorkBuddy inspects `.codebuddy-plugin/marketplace.json` ahead of `.claude-plugin/marketplace.json`.
- **Distribution sources:** GitHub repositories (`owner/repo`), Git URLs (with optional `#ref`), ZIP archives, HTTP catalog URLs, and local directories.
- **Marketplace registration is not installation:** Adding a marketplace only catalogs the plugins it lists; the plugin itself must be installed from that marketplace (desktop **插件管理 / Plugin Management → 安装 / Install**, or CLI `plugin install <plugin>@<marketplace>`). A repository that has been added as a marketplace does not register any slash skills.
- **Install, enable, and session load:** Installation writes `installed_plugins.json` and copies the snapshot into the cache; the CLI also records the plugin as enabled in `settings.json` (`enabledPlugins["<plugin>@<marketplace>"] = true`), so a CLI install needs no separate enable step. If an entry is disabled, enable it from the plugin panel or with `plugin enable <plugin>@<marketplace>`. Skills, agents, and hooks are loaded when a conversation session starts, so a session opened before installation or enabling keeps its previous skill list; open a new conversation (or restart WorkBuddy) to see new slash skills such as `/xstack-mode`.
- **Versioned cache isolation:** Installing a plugin from any marketplace (including a local directory marketplace) materializes an immutable snapshot under `~/.workbuddy/plugins/cache/<marketplace>/<plugin>/<version>/` and commits it to `installed_plugins.json`. Runtime sessions read only the cached snapshot.
- **Version-bump rule:** `plugin update` checks the declared `version` (or Git commit SHA). Identical version strings are treated as up to date without rewriting cache contents. Every functional plugin change must bump `version`.
- **Path containment:** Files inside a plugin cannot traverse outside the plugin root (`../` escaping the plugin directory breaks after cache copy).

### 1.2 Plugin layer

Each plugin directory contains:

```text
<plugin-name>/
├── .codebuddy-plugin/
│   └── plugin.json               # Required manifest (Agent Plugins 1.0.0 + ai.workbuddy)
├── ai.workbuddy/
│   ├── assets/icon.svg           # Marketplace UI icon (no scripts, no external refs)
│   ├── cli.json                  # Optional managed CLI declaration (auto-discovered)
│   └── token-schema.json         # Optional form schema for token-auth MCP connectors
├── skills/<skill-name>/SKILL.md  # Auto-discovered slash skills
├── agents/<agent-name>.md        # Auto-discovered subagents
├── hooks/hooks.json              # Optional lifecycle hooks
├── mcp.json                      # Optional MCP servers (must pair with connectors[])
└── README.md
```

Strict protocol constraints enforced by WorkBuddy:

1. Only `plugin.json` belongs inside `.codebuddy-plugin/`. All component directories live at the plugin root.
2. `plugin.json` top-level keys are closed: `$schema`, `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, `keywords`, `extensions`. Putting `displayName` or `skills` at the top level fails strict WorkBuddy validation.
3. `extensions["ai.workbuddy"]` is closed at every nested object level (`additionalProperties: false`) and requires `schemaVersion: "1.0.0"` and `display.displayName` (`zh` and `en`).
4. Plugin agent frontmatter supports `name`, `description`, `model`, `effort`, `maxTurns`, `tools`, `disallowedTools`, `skills`, `memory`, `background`, and `isolation` (`"worktree"` only). It forbids `hooks`, `mcpServers`, and `permissionMode` for security.
5. WorkBuddy 5.0+ runtime tool names are `Agent` (not `Task`), `subagent_type: "general-purpose"` (not `generalPurpose`), `AskUserQuestion` (not `AskQuestion`), `Read`, `Write`, `Edit`, `Bash`, `Grep`, `Glob`, `WebSearch`, `WebFetch`, `Skill`, and `TodoWrite`.
6. WorkBuddy subagents inherit the active session model by default; explicit `model` overrides must use real IDs from `~/.workbuddy/models.json`.

## 2. Marketplace Design (`workbuddy-plugins`)

`workbuddy-plugins` separates marketplace governance from individual plugin payloads:

- **Single catalog of truth:** `.codebuddy-plugin/marketplace.json` registers every plugin with `"source": "./<plugin-name>"` and a synchronized `version`.
- **Formal JSON Schemas:** `schemas/marketplace.schema.json`, `schemas/plugin.schema.json`, and `schemas/ai-workbuddy.schema.json` define the contract for contributors and editors.
- **Zero-dependency deterministic validator:** `scripts/validate-plugins.py` (Python 3 stdlib only, tested by `scripts/test_validate_plugins.py`) validates:
  - Marketplace schema, duplicate names, and version parity with each `plugin.json`.
  - Closed-key compliance for Agent Plugins 1.0.0 and `extensions["ai.workbuddy"]`.
  - Skill YAML frontmatter, directory-to-name parity, non-empty bodies, and internal relative markdown link integrity (rejecting broken links and root escapes).
  - Agent frontmatter compliance and forbidden security fields.
  - Optional MCP/connector cross-checks and secret/placeholder scanning.
  - Optional delegation to the real local WorkBuddy binary (`codebuddy plugin validate`) via `--with-workbuddy-cli`.
- **CI gate:** `.github/workflows/validate-plugins.yml` runs unit tests and full validation on every push and pull request.

## 3. Flagship Plugin Design (`xstack`)

`xstack` translates the architectural pattern (mode router, playbooks, leaf principles, workflow skills, specialized subagents) into the research domain of `breeding-ai-workspace` (CAAS Big Data Intelligent Design Breeding Innovation Team).

### 3.1 Target research domains

All skills, playbooks, and principles align directly with the three core research directions in `breeding-ai-workspace`:

1. **`gene-mining`:** GWAS (MLM, FarmCPU, BLINK, GLMM), QTL mapping, pangenome graph analysis, Mendelian randomization, and functional candidate gene prioritization.
2. **`phenotype-prediction`:** Genomic Selection (GS), EBV/GEBV estimation, GBLUP, ssGBLUP, RR-BLUP, BayesB, multi-omics integration, G×E interaction modeling, and deep-learning phenotype predictors.
3. **`breeding-platform`:** Breeding data contracts, reproducible bioinformatics pipelines, selection index optimization, decision-support systems, and workspace harness engineering.

### 3.2 Layered plugin architecture of `xstack`

| Layer                 | Components                                                                                                                                                                              | Responsibility                                                                                       |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Entry router          | `/xstack-mode`                                                                                                                                                                          | Routes research and engineering tasks to domain playbooks and enforces core workflow invariants      |
| Delegate constitution | `xstack-mode/worker.md`                                                                                                                                                                 | Non-negotiable operating rules inherited by every delegated subagent                                 |
| Playbooks             | 12 breeding-AI research playbooks (`literature-survey`, `paper-deep-dive`, `paper-wiki-ingest`, `paper-reproduction`, `innovation-mining`, `gs-modeling`, `gwas-gene-mining`, `pipeline-engineering`, `proposal-critique`, `experiment-hillclimb`, `knowledge-maintenance`, `session-harvest`) | Step-by-step execution recipes with explicit verification gates and output formats                   |
| Leaf principles       | 14 scientific, knowledge, and engineering principles (`principle-*`)                                                                                                                    | Modular decision rules read on demand and cited whenever they shape a design or audit choice         |
| Core workflow skills  | `paper-triage`, `wiki-reason`, `repro-tracker`, `gs-benchmark-audit`, `critique-proposal`, `research-arena`, `research-swarm`, `audit-diff`, `research-writing`, `setup-xstack`, `xstack-help` | Standalone slash skills callable directly or invoked automatically by playbooks                      |
| Subagents             | `xstack-researcher`, `provenance-auditor`                                                                                                                                               | Dedicated research delegate and read-only adversarial provenance, leakage, and gate auditor          |

### 3.3 Integration with `breeding-ai-workspace`

`xstack` operates cleanly whether opened inside `breeding-ai-workspace` or in a standalone breeding codebase:

- Detects workspace contracts via `setup-xstack/scripts/check_workspace.py` (`AGENTS.md`, `wiki/AGENTS.md`, `rules/registry.yml`, `docs/data-sources.md`, `projects/`, `tools/`).
- Enforces the workspace's four-tier memory architecture (`rules.yml` for hard rules, bounded `memory.md` edited only through `memory-apply-delta.py`, curated `knowledge/`, and append-only `memory-log/YYYY-MM.md`).
- Follows the Karpathy LLM-Wiki Retrieval-as-Reasoning cascade (`wiki/index.md` → synthesis → `related:` links) before touching raw PDFs or web search.
- Enforces human ownership of subjective judgments: agents never write `Team Commentary`, never auto-ingest scan candidates without user triage, and never auto-fix semantic wiki lint issues.
- Enforces governed output sidecars (`.run.yml`, `.events.ndjson`, `.session-checkpoint.yml`, `.harvest-delta-*.yml`) and runs `make memory-lint`, `make skill-eval`, and `make presubmit` when inside the workspace.

## 4. Planned Marketplace Roadmap

Future plugins in `workbuddy-plugins` can compose cleanly alongside `xstack`:

1. **`breeding-mcp`:** MCP connectors wrapping NCBI/Ensembl/OpenAlex/arXiv literature search and local breeding database read-only queries with `token-schema.json`.
2. **`gs-eval-kit`:** Standardized cross-validation scripts and diagnostic plots for GBLUP/ssGBLUP/ML genomic prediction benchmarks.
3. **`wiki-ops`:** Automation hooks and CLI helpers for `wiki/raw/manifest.yml` maintenance and scheduled literature triage.
