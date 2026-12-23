#!/usr/bin/env python3
"""Unit tests for scripts/validate-plugins.py."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "validate-plugins.py"
SPEC = importlib.util.spec_from_file_location("validate_plugins", SCRIPT_PATH)
assert SPEC and SPEC.loader
VP = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VP
SPEC.loader.exec_module(VP)


def write_valid_marketplace(root: Path) -> Path:
    """Create a minimal valid WorkBuddy marketplace with one plugin."""
    (root / ".codebuddy-plugin").mkdir(parents=True)
    (root / ".codebuddy-plugin" / "marketplace.json").write_text(
        json.dumps(
            {
                "name": "test-market",
                "description": "Test marketplace",
                "plugins": [
                    {
                        "name": "demo",
                        "source": "./demo",
                        "version": "0.1.0",
                        "description": "Demo plugin",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    plugin_dir = root / "demo"
    (plugin_dir / ".codebuddy-plugin").mkdir(parents=True)
    (plugin_dir / ".codebuddy-plugin" / "plugin.json").write_text(
        json.dumps(
            {
                "$schema": VP.AGENT_PLUGIN_SCHEMA,
                "name": "demo",
                "version": "0.1.0",
                "description": "Demo plugin",
                "extensions": {
                    "ai.workbuddy": {
                        "schemaVersion": "1.0.0",
                        "display": {
                            "displayName": {"zh": "演示插件", "en": "Demo"},
                            "description": {"zh": "演示说明", "en": "Demo description"},
                        },
                    }
                },
            }
        ),
        encoding="utf-8",
    )
    (plugin_dir / "ai.workbuddy" / "assets").mkdir(parents=True)
    (plugin_dir / "ai.workbuddy" / "assets" / "icon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/></svg>',
        encoding="utf-8",
    )
    (plugin_dir / "skills" / "hello").mkdir(parents=True)
    (plugin_dir / "skills" / "hello" / "SKILL.md").write_text(
        "---\nname: hello\ndescription: Say hello\n---\n\n# Hello\n\nBody.\n",
        encoding="utf-8",
    )
    (plugin_dir / "agents").mkdir(parents=True)
    (plugin_dir / "agents" / "reviewer.md").write_text(
        "---\nname: reviewer\ndescription: Review work\ndisallowedTools: Write, Edit\n---\n\n# Reviewer\n",
        encoding="utf-8",
    )
    return plugin_dir


class ValidatePluginsTests(unittest.TestCase):
    def test_valid_marketplace_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_marketplace(root)
            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertTrue(report.ok, report.errors)
            self.assertEqual(report.plugins_checked, ["demo"])
            self.assertEqual(report.skills_checked, 1)
            self.assertEqual(report.agents_checked, 1)

    def test_rejects_extra_top_level_key_in_plugin_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin_dir = write_valid_marketplace(root)
            manifest_path = plugin_dir / ".codebuddy-plugin" / "plugin.json"
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
            data["displayName"] = "Illegal Top-Level Key"
            manifest_path.write_text(json.dumps(data), encoding="utf-8")

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("unexpected keys displayName" in err for err in report.errors))

    def test_rejects_version_mismatch_between_marketplace_and_plugin(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_marketplace(root)
            mp_path = root / ".codebuddy-plugin" / "marketplace.json"
            data = json.loads(mp_path.read_text(encoding="utf-8"))
            data["plugins"][0]["version"] = "9.9.9"
            mp_path.write_text(json.dumps(data), encoding="utf-8")

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("marketplace version" in err for err in report.errors))

    def test_rejects_license_mismatch_between_marketplace_and_plugin(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin_dir = write_valid_marketplace(root)
            mp_path = root / ".codebuddy-plugin" / "marketplace.json"
            mp = json.loads(mp_path.read_text(encoding="utf-8"))
            mp["plugins"][0]["license"] = "PolyForm-Noncommercial-1.0.0"
            mp_path.write_text(json.dumps(mp), encoding="utf-8")

            manifest_path = plugin_dir / ".codebuddy-plugin" / "plugin.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["license"] = "MIT"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("marketplace license" in err for err in report.errors))

    def test_rejects_broken_relative_markdown_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin_dir = write_valid_marketplace(root)
            skill_md = plugin_dir / "skills" / "hello" / "SKILL.md"
            skill_md.write_text(
                "---\nname: hello\ndescription: Say hello\n---\n\nSee [missing](./does-not-exist.md).\n",
                encoding="utf-8",
            )

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("broken relative link" in err for err in report.errors))

    def test_rejects_forbidden_agent_frontmatter_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin_dir = write_valid_marketplace(root)
            agent_md = plugin_dir / "agents" / "reviewer.md"
            agent_md.write_text(
                "---\nname: reviewer\ndescription: Review work\npermissionMode: bypassPermissions\n---\n\n# Reviewer\n",
                encoding="utf-8",
            )

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("forbidden plugin agent frontmatter field" in err for err in report.errors))

    def test_rejects_escaping_markdown_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugin_dir = write_valid_marketplace(root)
            skill_md = plugin_dir / "skills" / "hello" / "SKILL.md"
            skill_md.write_text(
                "---\nname: hello\ndescription: Say hello\n---\n\nSee [escape](../../../.codebuddy-plugin/marketplace.json).\n",
                encoding="utf-8",
            )

            report = VP.ValidationReport()
            VP.validate_marketplace(root, report)
            self.assertFalse(report.ok)
            self.assertTrue(any("escapes plugin root" in err for err in report.errors))


if __name__ == "__main__":
    unittest.main()
