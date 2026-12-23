#!/usr/bin/env python3
"""Deterministic validator for the workbuddy-plugins marketplace and its plugins.

Zero external dependencies (Python 3 stdlib only). Validates:
1. .codebuddy-plugin/marketplace.json structure, plugin sources, and version alignment.
2. Each plugin's .codebuddy-plugin/plugin.json against Agent Plugins 1.0.0 + ai.workbuddy v1.0.0.
3. Optional mcp.json, ai.workbuddy/cli.json, ai.workbuddy/token-schema.json, and icon assets.
4. Every skill under skills/<name>/SKILL.md (frontmatter, name parity, relative links, no TODOs).
5. Every subagent under agents/<name>.md (frontmatter, disallowed security fields, valid isolation).
6. Static security hygiene (no path traversal outside plugin root, no hardcoded secret tokens).
7. Optional invocation of local WorkBuddy bundled CLI (`codebuddy plugin validate`) via --with-workbuddy-cli.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

AGENT_PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
AGENT_PLUGIN_MCP_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
EXTENSION_KEY = "ai.workbuddy"
SCHEMA_VERSION = "1.0.0"

MARKETPLACE_KEYS = {
    "name",
    "description",
    "owner",
    "metadata",
    "allowCrossMarketplaceDependenciesOn",
    "plugins",
}
MARKETPLACE_PLUGIN_KEYS = {
    "name",
    "source",
    "version",
    "description",
    "description_en",
    "category",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "tags",
    "dependencies",
}
MANIFEST_KEYS = {
    "$schema",
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "extensions",
}
AUTHOR_KEYS = {"name", "email", "url"}
EXTENSION_KEYS = {"schemaVersion", "display", "auth", "setup", "policy", "connectors"}
DISPLAY_KEYS = {"displayName", "description"}
LOCALIZED_KEYS = {"zh", "en"}
CONNECTOR_KEYS = {
    "id",
    "name",
    "displayName",
    "description",
    "provider",
    "auth",
    "minWorkbuddyVersion",
    "maxWorkbuddyVersion",
}
SETUP_KEYS = {"mcpServers"}
SETUP_SERVER_KEYS = {"preAuth", "auth", "needsInjectPOI"}
POLICY_KEYS = {"minWorkbuddyVersion", "maxWorkbuddyVersion", "visible_in"}
VISIBLE_IN_EDITIONS = {"internal", "iOA", "cloudhosted", "selfhosted"}
STDIO_KEYS = {"type", "command", "args", "env", "cwd"}
REMOTE_KEYS = {"type", "url", "headers"}
RESERVED_ENV = {"PLUGIN_ROOT", "PLUGIN_DATA"}
SECRET_HEADERS = {"authorization", "proxy-authorization", "x-api-key", "api-key", "cookie"}
AGENT_ALLOWED_FIELDS = {
    "name",
    "description",
    "model",
    "effort",
    "maxTurns",
    "tools",
    "disallowedTools",
    "skills",
    "memory",
    "background",
    "isolation",
}
AGENT_FORBIDDEN_FIELDS = {"hooks", "mcpServers", "permissionMode"}

PLUGIN_NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
NO_EDGE_WS_RE = re.compile(r"^\S(?:.*\S)?$")
VISIBLE_IN_PLAN_RE = re.compile(r"^plan:[A-Za-z0-9_-]+$")
CWD_RE = re.compile(r"^(?:\./|\$\{PLUGIN_ROOT\}(?:/|$)|\$\{PLUGIN_DATA\}(?:/|$))")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", re.DOTALL)
SECRET_VALUE_RE = re.compile(
    r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)"
)
TODO_MARKER = "[TODO"

DEFAULT_WORKBUDDY_CLI = Path(
    "/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/cli/bin/codebuddy"
)


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    plugins_checked: list[str] = field(default_factory=list)
    skills_checked: int = 0
    agents_checked: int = 0

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    @property
    def ok(self) -> bool:
        return not self.errors


def _read_json(path: Path, report: ValidationReport) -> Any | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        report.error(f"{path}: invalid JSON ({exc})")
        return None


def _check_closed_keys(label: str, obj: Any, allowed: set[str], report: ValidationReport) -> bool:
    if not isinstance(obj, dict):
        report.error(f"{label}: expected JSON object")
        return False
    extra = sorted(set(obj) - allowed)
    if extra:
        report.error(f"{label}: unexpected keys {', '.join(extra)}")
    return True


def _resolve_inside(root: Path, rel: str) -> Path | None:
    if not isinstance(rel, str) or not rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
        return None
    resolved = (root / rel).resolve()
    root_resolved = root.resolve()
    if resolved != root_resolved and root_resolved not in resolved.parents:
        return None
    return resolved


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    raw_fm = match.group(1)
    body = text[match.end() :]
    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in raw_fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^[A-Za-z0-9_-]+:\s*", line):
            key, val = line.split(":", 1)
            current_key = key.strip()
            fields[current_key] = val.strip()
        elif current_key is not None and (line.startswith(" ") or line.startswith("\t")):
            fields[current_key] = (fields[current_key] + " " + line.strip()).strip()
    return fields, body


def _check_markdown_links(md_path: Path, plugin_dir: Path, report: ValidationReport) -> None:
    text = md_path.read_text(encoding="utf-8-sig")
    # Strip fenced code blocks before scanning links.
    stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for raw_target in MARKDOWN_LINK_RE.findall(stripped):
        target = raw_target.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        path_part = target.split("#", 1)[0]
        if not path_part:
            continue
        if path_part.startswith("/"):
            report.error(f"{md_path.relative_to(plugin_dir)}: absolute markdown link '{target}' is not portable")
            continue
        resolved = (md_path.parent / path_part).resolve()
        plugin_root = plugin_dir.resolve()
        if resolved != plugin_root and plugin_root not in resolved.parents:
            report.error(
                f"{md_path.relative_to(plugin_dir)}: link '{target}' escapes plugin root"
            )
            continue
        if not resolved.exists():
            report.error(
                f"{md_path.relative_to(plugin_dir)}: broken relative link '{target}'"
            )


def _scan_secrets_and_todos(path: Path, plugin_dir: Path, report: ValidationReport) -> None:
    if path.suffix.lower() not in {".md", ".json", ".yml", ".yaml", ".py", ".sh", ".svg"}:
        return
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return
    rel = path.relative_to(plugin_dir)
    if TODO_MARKER in text:
        report.error(f"{rel}: contains unresolved {TODO_MARKER} placeholder")
    if SECRET_VALUE_RE.search(text):
        report.error(f"{rel}: appears to contain an embedded secret or private key")


def _check_localized(label: str, value: Any, report: ValidationReport) -> bool:
    if not _check_closed_keys(label, value, LOCALIZED_KEYS, report):
        return False
    for key in LOCALIZED_KEYS:
        if key in value and not isinstance(value[key], str):
            report.error(f"{label}.{key}: must be a string")
    return any(isinstance(value.get(k), str) and value[k].strip() for k in LOCALIZED_KEYS)


def _check_plugin_manifest(plugin_dir: Path, manifest: dict[str, Any], report: ValidationReport) -> None:
    label = f"{plugin_dir.name}/.codebuddy-plugin/plugin.json"
    _check_closed_keys(label, manifest, MANIFEST_KEYS, report)

    if manifest.get("$schema") != AGENT_PLUGIN_SCHEMA:
        report.error(f'{label}: "$schema" must equal "{AGENT_PLUGIN_SCHEMA}"')

    name = manifest.get("name")
    if (
        not isinstance(name, str)
        or not PLUGIN_NAME_RE.match(name)
        or ".." in name
        or "--" in name
    ):
        report.error(f'{label}: invalid "name" ({name!r})')
    elif name != plugin_dir.name:
        report.error(f'{label}: "name" ({name}) must equal directory name ({plugin_dir.name})')

    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        report.error(f'{label}: "version" must be valid semver ({version!r})')

    description = manifest.get("description")
    if not isinstance(description, str) or not description.strip():
        report.error(f'{label}: "description" must be a non-empty string')

    author = manifest.get("author")
    if author is not None:
        if _check_closed_keys(f"{label}.author", author, AUTHOR_KEYS, report):
            if not isinstance(author.get("name"), str) or not author["name"].strip():
                report.error(f"{label}.author.name: required non-empty string")
            for k, v in author.items():
                if not isinstance(v, str):
                    report.error(f"{label}.author.{k}: must be a string")

    for field_name in ("homepage", "repository", "license"):
        if field_name in manifest and not isinstance(manifest[field_name], str):
            report.error(f"{label}.{field_name}: must be a string")

    if "keywords" in manifest:
        kws = manifest["keywords"]
        if not isinstance(kws, list) or not all(isinstance(k, str) and k.strip() for k in kws):
            report.error(f"{label}.keywords: must be an array of non-empty strings")

    extensions = manifest.get("extensions")
    if not _check_closed_keys(f"{label}.extensions", extensions, {EXTENSION_KEY}, report):
        return
    wb = extensions.get(EXTENSION_KEY)
    wb_label = f'{label}.extensions["{EXTENSION_KEY}"]'
    if not _check_closed_keys(wb_label, wb, EXTENSION_KEYS, report):
        return

    if wb.get("schemaVersion") != SCHEMA_VERSION:
        report.error(f'{wb_label}.schemaVersion: must equal "{SCHEMA_VERSION}"')

    display = wb.get("display")
    if _check_closed_keys(f"{wb_label}.display", display, DISPLAY_KEYS, report):
        has_name = "displayName" in display and _check_localized(
            f"{wb_label}.display.displayName", display["displayName"], report
        )
        if not has_name:
            report.error(f"{wb_label}.display.displayName: must provide non-empty zh or en")
        if "description" in display:
            _check_localized(f"{wb_label}.display.description", display["description"], report)

    if "policy" in wb:
        policy = wb["policy"]
        if _check_closed_keys(f"{wb_label}.policy", policy, POLICY_KEYS, report):
            for k in ("minWorkbuddyVersion", "maxWorkbuddyVersion"):
                if k in policy and (not isinstance(policy[k], str) or not SEMVER_RE.match(policy[k])):
                    report.error(f"{wb_label}.policy.{k}: must be valid semver")
            if "visible_in" in policy:
                vis = policy["visible_in"]
                if not isinstance(vis, list) or len(set(map(str, vis))) != len(vis):
                    report.error(f"{wb_label}.policy.visible_in: must be unique string array")
                else:
                    for item in vis:
                        if not isinstance(item, str) or (
                            item not in VISIBLE_IN_EDITIONS and not VISIBLE_IN_PLAN_RE.match(item)
                        ):
                            report.error(f"{wb_label}.policy.visible_in: invalid value {item!r}")


def _check_mcp_and_connectors(
    plugin_dir: Path, manifest: dict[str, Any], report: ValidationReport
) -> int:
    if (plugin_dir / ".mcp.json").is_file() and not (plugin_dir / "mcp.json").is_file():
        report.error(f"{plugin_dir.name}: rename .mcp.json to mcp.json")
        return 0

    mcp_path = plugin_dir / "mcp.json"
    servers: dict[str, Any] = {}
    if mcp_path.is_file():
        mcp = _read_json(mcp_path, report)
        if isinstance(mcp, dict):
            _check_closed_keys(f"{plugin_dir.name}/mcp.json", mcp, {"$schema", "mcpServers"}, report)
            if mcp.get("$schema") != AGENT_PLUGIN_MCP_SCHEMA:
                report.error(
                    f'{plugin_dir.name}/mcp.json: "$schema" must equal "{AGENT_PLUGIN_MCP_SCHEMA}"'
                )
            raw_servers = mcp.get("mcpServers")
            if isinstance(raw_servers, dict):
                servers = raw_servers
                for name, cfg in servers.items():
                    s_label = f'{plugin_dir.name}/mcp.json "{name}"'
                    if not SLUG_RE.match(name):
                        report.error(f"{s_label}: server name must be lowercase kebab-case")
                    if not isinstance(cfg, dict):
                        report.error(f"{s_label}: expected object")
                        continue
                    s_type = cfg.get("type")
                    if s_type == "stdio":
                        _check_closed_keys(s_label, cfg, STDIO_KEYS, report)
                        cmd = cfg.get("command")
                        if not isinstance(cmd, str) or not cmd:
                            report.error(f"{s_label}: command is required")
                        elif cmd.startswith("./"):
                            if _resolve_inside(plugin_dir, cmd) is None:
                                report.error(f"{s_label}: command escapes plugin root")
                        elif re.search(r"[\s/\\]", cmd):
                            report.error(f"{s_label}: command must be single executable or ./ path")
                        env = cfg.get("env")
                        if env is not None:
                            if not isinstance(env, dict) or not all(isinstance(v, str) for v in env.values()):
                                report.error(f"{s_label}: env must map string to string")
                            else:
                                for ek in env:
                                    if ek in RESERVED_ENV:
                                        report.error(f"{s_label}: env key {ek} is reserved")
                        cwd = cfg.get("cwd")
                        if cwd is not None and (not isinstance(cwd, str) or not CWD_RE.match(cwd)):
                            report.error(f"{s_label}: invalid cwd {cwd!r}")
                    elif s_type in {"streamable-http", "sse"}:
                        _check_closed_keys(s_label, cfg, REMOTE_KEYS, report)
                        url = cfg.get("url")
                        parsed = urlparse(url) if isinstance(url, str) else None
                        if not parsed or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                            report.error(f"{s_label}: valid http(s) url required")
                        elif parsed.scheme == "http" and parsed.hostname not in {"localhost", "::1"} and not (
                            parsed.hostname or ""
                        ).startswith("127."):
                            report.error(f"{s_label}: remote url must use HTTPS")
                        headers = cfg.get("headers") or {}
                        if isinstance(headers, dict):
                            for hk, hv in headers.items():
                                if hk.lower() in SECRET_HEADERS and str(hv).strip():
                                    report.error(f"{s_label}: header {hk} must not embed secrets")
                    else:
                        report.error(f"{s_label}: type must be stdio, streamable-http, or sse")

    wb = (manifest.get("extensions") or {}).get(EXTENSION_KEY) or {}
    connectors = wb.get("connectors")
    if connectors is None:
        for s_name in servers:
            report.error(
                f'{plugin_dir.name}: mcp.json server "{s_name}" missing from extensions["{EXTENSION_KEY}"].connectors'
            )
        return 0
    if not isinstance(connectors, list):
        report.error(f"{plugin_dir.name}: connectors must be an array")
        return 0

    seen_ids: set[str] = set()
    seen_names: set[str] = set()
    for idx, conn in enumerate(connectors):
        c_label = f"{plugin_dir.name}: connectors[{idx}]"
        if not _check_closed_keys(c_label, conn, CONNECTOR_KEYS, report):
            continue
        cid, cname = conn.get("id"), conn.get("name")
        if not isinstance(cid, str) or not NO_EDGE_WS_RE.match(cid):
            report.error(f"{c_label}: valid id required")
        elif cid in seen_ids:
            report.error(f"{c_label}: duplicate id {cid!r}")
        else:
            seen_ids.add(cid)
        if not isinstance(cname, str) or not NO_EDGE_WS_RE.match(cname):
            report.error(f"{c_label}: valid name required")
            continue
        if cname in seen_names:
            report.error(f"{c_label}: duplicate name {cname!r}")
        seen_names.add(cname)
        if cname not in servers:
            report.error(f"{c_label}: no matching server {cname!r} in mcp.json")

    for s_name in servers:
        if s_name not in seen_names:
            report.error(f'{plugin_dir.name}: mcp.json server "{s_name}" not declared in connectors[]')
    return len(seen_names)


def _check_skills(plugin_dir: Path, report: ValidationReport) -> int:
    skills_dir = plugin_dir / "skills"
    if not skills_dir.is_dir():
        return 0
    count = 0
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        count += 1
        report.skills_checked += 1
        skill_md = entry / "SKILL.md"
        label = f"{plugin_dir.name}/skills/{entry.name}"
        if not SLUG_RE.match(entry.name):
            report.error(f"{label}: skill directory name must be lowercase kebab-case")
        if not skill_md.is_file():
            report.error(f"{label}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8-sig")
        parsed = _parse_frontmatter(text)
        if parsed is None:
            report.error(f"{label}/SKILL.md: missing YAML frontmatter between --- delimiters")
            continue
        fm, body = parsed
        name = fm.get("name", "").strip("\"'")
        desc = fm.get("description", "").strip("\"'")
        if not name:
            report.error(f"{label}/SKILL.md: frontmatter requires name")
        elif name != entry.name:
            report.error(f"{label}/SKILL.md: frontmatter name '{name}' must match directory '{entry.name}'")
        if not desc:
            report.error(f"{label}/SKILL.md: frontmatter requires non-empty description")
        if not body.strip():
            report.error(f"{label}/SKILL.md: skill body must not be empty")
        for md_file in sorted(entry.rglob("*.md")):
            _check_markdown_links(md_file, plugin_dir, report)
    return count


def _check_agents(plugin_dir: Path, report: ValidationReport) -> int:
    agents_dir = plugin_dir / "agents"
    if not agents_dir.is_dir():
        return 0
    count = 0
    for md_file in sorted(agents_dir.glob("*.md")):
        count += 1
        report.agents_checked += 1
        label = f"{plugin_dir.name}/agents/{md_file.name}"
        parsed = _parse_frontmatter(md_file.read_text(encoding="utf-8-sig"))
        if parsed is None:
            report.error(f"{label}: missing YAML frontmatter between --- delimiters")
            continue
        fm, body = parsed
        for forbidden in sorted(AGENT_FORBIDDEN_FIELDS & set(fm)):
            report.error(f"{label}: forbidden plugin agent frontmatter field '{forbidden}'")
        unknown = sorted(set(fm) - AGENT_ALLOWED_FIELDS - AGENT_FORBIDDEN_FIELDS)
        if unknown:
            report.error(f"{label}: unsupported agent frontmatter field(s): {', '.join(unknown)}")
        name = fm.get("name", "").strip("\"'")
        desc = fm.get("description", "").strip("\"'")
        if not name:
            report.error(f"{label}: frontmatter requires name")
        elif name != md_file.stem:
            report.error(f"{label}: frontmatter name '{name}' must match filename stem '{md_file.stem}'")
        if not desc:
            report.error(f"{label}: frontmatter requires non-empty description")
        if "isolation" in fm and fm["isolation"].strip("\"'") != "worktree":
            report.error(f"{label}: isolation may only be 'worktree'")
        if not body.strip():
            report.error(f"{label}: agent prompt body must not be empty")
        _check_markdown_links(md_file, plugin_dir, report)
    return count


def _check_icon(plugin_dir: Path, report: ValidationReport) -> None:
    assets_dir = plugin_dir / "ai.workbuddy" / "assets"
    icon_svg = assets_dir / "icon.svg"
    icon_png = assets_dir / "icon.png"
    if not icon_svg.is_file() and not icon_png.is_file():
        report.warn(f"{plugin_dir.name}: missing ai.workbuddy/assets/icon.svg or icon.png")
        return
    if icon_svg.is_file():
        svg = icon_svg.read_text(encoding="utf-8-sig")
        if "<script" in svg.lower():
            report.error(f"{plugin_dir.name}/ai.workbuddy/assets/icon.svg: SVG must not contain <script>")


def validate_plugin_dir(plugin_dir: Path, report: ValidationReport) -> dict[str, Any] | None:
    manifest_path = plugin_dir / ".codebuddy-plugin" / "plugin.json"
    if not manifest_path.is_file():
        report.error(f"{plugin_dir.name}: missing .codebuddy-plugin/plugin.json")
        return None
    manifest = _read_json(manifest_path, report)
    if not isinstance(manifest, dict):
        return None

    _check_plugin_manifest(plugin_dir, manifest, report)
    _check_icon(plugin_dir, report)
    skill_count = _check_skills(plugin_dir, report)
    agent_count = _check_agents(plugin_dir, report)
    connector_count = _check_mcp_and_connectors(plugin_dir, manifest, report)
    cli_count = 1 if (plugin_dir / "ai.workbuddy" / "cli.json").is_file() else 0

    if skill_count + connector_count + cli_count == 0:
        report.error(
            f"{plugin_dir.name}: plugin must contain at least one skill, connector, or CLI"
        )

    for path in sorted(plugin_dir.rglob("*")):
        if path.is_file():
            _scan_secrets_and_todos(path, plugin_dir, report)

    # Check all remaining markdown files (e.g., README.md, docs/*.md) inside the plugin.
    for md_file in sorted(plugin_dir.rglob("*.md")):
        if not (
            (plugin_dir / "skills") in md_file.parents
            or (plugin_dir / "agents") in md_file.parents
        ):
            _check_markdown_links(md_file, plugin_dir, report)

    report.plugins_checked.append(plugin_dir.name)
    return manifest


def validate_marketplace(root: Path, report: ValidationReport) -> None:
    mp_path = root / ".codebuddy-plugin" / "marketplace.json"
    if not mp_path.is_file():
        report.error("missing .codebuddy-plugin/marketplace.json")
        return
    marketplace = _read_json(mp_path, report)
    if not isinstance(marketplace, dict):
        return

    _check_closed_keys("marketplace.json", marketplace, MARKETPLACE_KEYS, report)
    mp_name = marketplace.get("name")
    if not isinstance(mp_name, str) or not PLUGIN_NAME_RE.match(mp_name):
        report.error(f"marketplace.json: invalid name {mp_name!r}")

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        report.error("marketplace.json: plugins must be a non-empty array")
        return

    seen_names: set[str] = set()
    for idx, entry in enumerate(plugins):
        e_label = f"marketplace.json plugins[{idx}]"
        if not _check_closed_keys(e_label, entry, MARKETPLACE_PLUGIN_KEYS, report):
            continue
        p_name = entry.get("name")
        p_source = entry.get("source")
        p_desc = entry.get("description")
        if not isinstance(p_name, str) or not PLUGIN_NAME_RE.match(p_name):
            report.error(f"{e_label}: invalid name {p_name!r}")
            continue
        if p_name in seen_names:
            report.error(f"{e_label}: duplicate plugin name {p_name!r}")
            continue
        seen_names.add(p_name)

        if not isinstance(p_desc, str) or not p_desc.strip():
            report.error(f"{e_label}: non-empty description required")

        if not isinstance(p_source, str) or not p_source.startswith("./"):
            report.error(f'{e_label}: source must be a relative "./<dir>" path ({p_source!r})')
            continue

        plugin_dir = _resolve_inside(root, p_source)
        if plugin_dir is None or not plugin_dir.is_dir():
            report.error(f"{e_label}: source directory does not exist ({p_source})")
            continue

        manifest = validate_plugin_dir(plugin_dir, report)
        if manifest is None:
            continue
        if manifest.get("name") != p_name:
            report.error(
                f"{e_label}: marketplace name '{p_name}' differs from plugin.json name '{manifest.get('name')}'"
            )
        if "version" in entry and entry["version"] != manifest.get("version"):
            report.error(
                f"{e_label}: marketplace version '{entry['version']}' differs from plugin.json version '{manifest.get('version')}'"
            )
        if "license" in entry and "license" in manifest and entry["license"] != manifest["license"]:
            report.error(
                f"{e_label}: marketplace license '{entry['license']}' differs from plugin.json license '{manifest['license']}'"
            )


def run_workbuddy_cli_validate(root: Path, plugin_dirs: list[Path], report: ValidationReport) -> None:
    cli_path = Path(os.environ.get("WORKBUDDY_CLI_BIN", str(DEFAULT_WORKBUDDY_CLI)))
    if not cli_path.is_file():
        report.warn(f"WorkBuddy CLI not found at {cli_path}; skipped runtime CLI check")
        return

    env = os.environ.copy()
    env.setdefault("CODEBUDDY_FORCE_LITE_WB_BUNDLE", "1")
    env.setdefault("CODEBUDDY_CONFIG_DIR", str(Path.home() / ".workbuddy"))

    targets = [root, *plugin_dirs]
    for target in targets:
        proc = subprocess.run(
            [str(cli_path), "plugin", "validate", str(target)],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            report.error(
                f"WorkBuddy CLI validation failed for {target}: {(proc.stdout + proc.stderr).strip()}"
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate workbuddy-plugins marketplace and plugins.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to marketplace root directory.",
    )
    parser.add_argument(
        "--with-workbuddy-cli",
        action="store_true",
        help="Also invoke local WorkBuddy bundled CLI `codebuddy plugin validate`.",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON report.")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    report = ValidationReport()
    validate_marketplace(root, report)

    if args.with_workbuddy_cli and report.ok:
        plugin_dirs = [root / name for name in report.plugins_checked if (root / name).is_dir()]
        run_workbuddy_cli_validate(root, plugin_dirs, report)

    if args.as_json:
        print(
            json.dumps(
                {
                    "ok": report.ok,
                    "plugins_checked": report.plugins_checked,
                    "skills_checked": report.skills_checked,
                    "agents_checked": report.agents_checked,
                    "errors": report.errors,
                    "warnings": report.warnings,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        for warn in report.warnings:
            print(f"WARN: {warn}", file=sys.stderr)
        for err in report.errors:
            print(f"ERROR: {err}", file=sys.stderr)
        if report.ok:
            print(
                f"OK: validated {len(report.plugins_checked)} plugin(s), "
                f"{report.skills_checked} skill(s), {report.agents_checked} agent(s)."
            )
        else:
            print(f"FAILED: {len(report.errors)} error(s).", file=sys.stderr)

    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
