---
name: setup-xstack
description: Check WorkBuddy runtime readiness and bind xstack to a local breeding-ai-workspace repository (validates AGENTS.md, wiki/, rules/, tools/, uv environment, and available WorkBuddy models). Use for /setup-xstack, "setup xstack", or "check breeding workspace".
---

# Setup xstack

Verify that the current workspace and WorkBuddy runtime are ready for `/xstack-mode`.

## Steps

1. **Locate the target workspace:** Use the current working directory if it contains `AGENTS.md` or `wiki/AGENTS.md`. Otherwise ask the user for their `breeding-ai-workspace` path or use the path passed in arguments.
2. **Run the deterministic readiness script:**
   ```bash
   python3 <path-to-this-skill>/scripts/check_workspace.py --workspace <target-path>
   ```
   Pass `--json` when feeding results into another check.
3. **Inspect WorkBuddy model availability (read-only):**
   - Check whether `~/.workbuddy/models.json` exists and list configured model IDs if readable.
   - Remind the user that `xstack` delegates inherit the active WorkBuddy session model unless an explicit configured model ID from `~/.workbuddy/models.json` is chosen.
4. **Report readiness clearly:**
   - Workspace mode: `breeding-ai-workspace` (full harness + wiki + layered memory) or `standalone-research` (standard project without `breeding-ai-workspace` contracts).
   - Missing dependencies (e.g., `uv` not installed, `.venv` not synced via `uv sync --dev`, missing `wiki/index.md` or `docs/data-sources.md`).
   - Next concrete command for the user to run (such as `uv sync --dev && make presubmit` or `/xstack-mode`).
