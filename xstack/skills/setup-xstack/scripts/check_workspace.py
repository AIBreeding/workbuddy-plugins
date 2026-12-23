#!/usr/bin/env python3
"""Read-only readiness checker for binding xstack to a breeding-ai-workspace checkout."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

WORKSPACE_CONTRACTS = (
    ("agents_root", "AGENTS.md"),
    ("rules_registry", "rules/registry.yml"),
    ("skills_index", "skills/INDEX.md"),
    ("skills_registry", "skills/registry.yml"),
    ("data_sources", "docs/data-sources.md"),
    ("wiki_agents", "wiki/AGENTS.md"),
    ("wiki_index", "wiki/index.md"),
    ("wiki_log", "wiki/log.md"),
    ("makefile", "Makefile"),
)

HARNESS_TOOLS = (
    "tools/memory-lint.py",
    "tools/skill-eval.py",
    "tools/trace-analyzer.py",
    "tools/harness_guard.py",
    "tools/memory-apply-delta.py",
    "tools/checkpoint-age.py",
    "tools/paper-scan.py",
    "tools/wiki-manifest-build.py",
)


def inspect_workspace(workspace: Path) -> dict[str, Any]:
    contracts = {key: (workspace / rel).is_file() for key, rel in WORKSPACE_CONTRACTS}
    tools = {rel: (workspace / rel).is_file() for rel in HARNESS_TOOLS}

    projects_dir = workspace / "projects"
    projects: list[str] = []
    if projects_dir.is_dir():
        projects = sorted(
            p.name
            for p in projects_dir.iterdir()
            if p.is_dir() and not p.name.startswith(".")
        )

    is_breeding_workspace = contracts["agents_root"] and (
        contracts["wiki_agents"] or contracts["rules_registry"]
    )
    mode = "breeding-ai-workspace" if is_breeding_workspace else "standalone-research"

    workbuddy_models_file = Path.home() / ".workbuddy" / "models.json"
    binaries = {
        "python3": shutil.which("python3"),
        "uv": shutil.which("uv"),
        "git": shutil.which("git"),
    }

    missing_contracts = [rel for key, rel in WORKSPACE_CONTRACTS if not contracts[key]]
    missing_tools = [rel for rel, exists in tools.items() if not exists]

    return {
        "workspace": str(workspace),
        "exists": workspace.is_dir(),
        "mode": mode,
        "contracts": contracts,
        "missing_contracts": missing_contracts,
        "harness_tools_present": sum(tools.values()),
        "harness_tools_total": len(HARNESS_TOOLS),
        "missing_tools": missing_tools,
        "projects": projects,
        "venv_present": (workspace / ".venv").is_dir(),
        "binaries": binaries,
        "workbuddy_models_file_exists": workbuddy_models_file.is_file(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect breeding-ai-workspace readiness for xstack.")
    parser.add_argument(
        "--workspace",
        type=Path,
        default=Path.cwd(),
        help="Path to the target repository (defaults to cwd).",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    args = parser.parse_args(argv)

    workspace = args.workspace.expanduser().resolve()
    result = inspect_workspace(workspace)

    if args.as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Workspace: {result['workspace']}")
        print(f"Mode: {result['mode']}")
        print(f"Projects: {', '.join(result['projects']) if result['projects'] else '(none)'}")
        print(
            f"Harness tools: {result['harness_tools_present']}/{result['harness_tools_total']} present"
        )
        print(f"uv installed: {'yes' if result['binaries']['uv'] else 'no'}")
        print(f".venv present: {'yes' if result['venv_present'] else 'no'}")
        if result["missing_contracts"] and result["mode"] == "breeding-ai-workspace":
            print(f"Missing contracts: {', '.join(result['missing_contracts'])}")
        if result["missing_tools"] and result["mode"] == "breeding-ai-workspace":
            print(f"Missing tools: {', '.join(result['missing_tools'])}")

    return 0 if result["exists"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
