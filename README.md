# workbuddy-plugins

WorkBuddy plugin marketplace for crop genomic selection, gene mining, multi-omics phenotype prediction, and intelligent breeding research.

This repository packages reusable WorkBuddy plugins built for the [CAAS Big Data Intelligent Design Breeding Innovation Team](https://github.com/AIBreeding). Its marketplace layout and validation model follow the WorkBuddy Agent Plugins 1.0.0 runtime and `.codebuddy-plugin/` manifest protocol.

## Available plugins

| Plugin                | Version | Scope                                                                                                                                 | Entry point    |
| --------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| [`xstack`](./xstack/) | `0.1.0` | Crop breeding AI research workflow stack: 12 playbooks, 14 scientific and engineering principles, 26 skills, 2 specialized subagents. | `/xstack-mode` |

## Install in WorkBuddy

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

The bundled helper registers this repository as a local marketplace via the WorkBuddy CLI, installs `xstack` at user scope, and enables it:

```bash
make install-local-dry-run   # validate and print the commands without changing state
make install-local           # register marketplace + install/enable xstack
```

It runs `codebuddy plugin marketplace add <repo>` followed by `codebuddy plugin install xstack@workbuddy-plugins --scope user`. A successful install records `xstack@workbuddy-plugins` as enabled in `settings.json` (`enabledPlugins`), so it is enabled in one pass. Verify the result, then start a new WorkBuddy session:

```bash
codebuddy plugin list        # expect: xstack@workbuddy-plugins, Status: enabled
```

If `codebuddy` is not in `PATH`, it defaults to the CLI bundled with WorkBuddy desktop at `/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/cli/bin/codebuddy`; override with `WORKBUDDY_CLI_BIN` if needed. If `plugin list` shows `Status: disabled`, enable it with `codebuddy plugin enable xstack@workbuddy-plugins --scope user` (re-run `plugin list` to confirm `Status: enabled`). The CLI keeps `~/.workbuddy` settings next to the desktop app; if enabling fails while writing settings, check `~/.workbuddy/` for a leftover `.*.workbuddy.lock` directory or retry from the desktop plugin panel, then open a new conversation.

## Repository layout

```text
workbuddy-plugins/
├── .codebuddy-plugin/
│   └── marketplace.json          # WorkBuddy marketplace catalog
├── .github/workflows/
│   └── validate-plugins.yml      # CI gate for manifests, skills, agents, and links
├── docs/
│   └── architecture.md           # Protocol analysis and marketplace/xstack technical design
├── schemas/
│   ├── marketplace.schema.json   # Marketplace JSON Schema
│   ├── plugin.schema.json        # Agent Plugins 1.0.0 manifest schema
│   └── ai-workbuddy.schema.json  # WorkBuddy extension namespace v1.0.0 schema
├── scripts/
│   ├── validate-plugins.py       # Zero-dependency deterministic validator
│   ├── test_validate_plugins.py  # Validator unit tests
│   └── install-local.py          # Local WorkBuddy CLI registration helper
├── xstack/                       # Flagship breeding-AI research workflow plugin
├── Makefile
└── LICENSE
```

## Local validation

Run all unit tests and static checks:

```bash
make check
```

If WorkBuddy desktop is installed on macOS, also run the native WorkBuddy CLI manifest validator:

```bash
make validate-workbuddy
```

## Adding a new plugin

1. Create `<plugin-name>/` at the repository root using lowercase kebab-case.
2. Add `<plugin-name>/.codebuddy-plugin/plugin.json` following `schemas/plugin.schema.json` and `schemas/ai-workbuddy.schema.json`.
3. Add `<plugin-name>/ai.workbuddy/assets/icon.svg` (or `icon.png`).
4. Add components at the plugin root (`skills/<skill>/SKILL.md`, `agents/<agent>.md`, optional `mcp.json` paired with `connectors[]`, or `ai.workbuddy/cli.json`). Keep every internal reference relative and inside the plugin root.
5. Register the plugin in `.codebuddy-plugin/marketplace.json` with `"source": "./<plugin-name>"` and a matching `"version"`.
6. Run `make check` and `make validate-workbuddy` before opening a pull request.

## Architecture

See [docs/architecture.md](./docs/architecture.md) for the WorkBuddy protocol specification, design tradeoffs, and `xstack` domain model.

## License

[PolyForm Noncommercial License 1.0.0](./LICENSE) (`PolyForm-Noncommercial-1.0.0`). Free for noncommercial, academic, and public research use. Commercial licensing requires separate written authorization from AIBreeding (`lihuihui@caas.cn`).

`Required Notice: Copyright (c) 2026 AIBreeding (CAAS Big Data Intelligent Design Breeding Innovation Team) (https://github.com/AIBreeding/workbuddy-plugins)`
